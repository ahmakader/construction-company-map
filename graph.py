"""Builds the company knowledge graph from the CSVs and the agent results.
Writes dashboard/graph.json and dashboard/graph.cypher (import into Neo4j)."""
import json,math,random

def build(co,modules,agents,done,rows,today):
    N={};E=[]
    def node(i,type,label,module=''):
        N.setdefault(i,dict(id=i,type=type,label=label,module=module));return i
    def edge(a,b,rel): E.append(dict(source=a,target=b,rel=rel))
    node('company','company',co['name'])
    for m,t in modules: node('m:'+m,'module',t,m);edge('company','m:'+m,'HAS_DEPARTMENT')
    for n,a in agents.items(): node('a:'+n,'agent',a['title'],a['module']);edge('m:'+a['module'],'a:'+n,'RUNS')
    reads=lambda ag,x,rel='READS':edge('a:'+ag,x,rel)

    for s in rows('sites'): node('site:'+s['site'],'site',s['site'],'site');edge('company','site:'+s['site'],'OPERATES');reads('progress-logger','site:'+s['site'])
    for w in rows('workers'):
        i=node('w:'+w['worker'],'worker',w['worker'],'site');reads('payroll-prep',i);reads('gps-attendance',i,'CHECKS')
    for k,a in enumerate(rows('attendance')):
        i=node(f'att:{k}','record',f"{a['worker']} {a['date'][8:]}/{a['date'][5:7]}",'site');edge('w:'+a['worker'],i,'CLOCKED_IN');edge(i,'site:'+a['site'],'AT')
    for p in rows('progress'):
        i=node('log:'+p['site'],'record',p['note'],'site');edge(i,'site:'+p['site'],'LOG_OF')
    for t in rows('trucks'):
        i=node('t:'+t['truck'],'truck',t['truck'],'site');reads('truck-checker',i,'CHECKS');reads('fuel-watcher',i)
    for k,f in enumerate(rows('fuel')):
        i=node(f'fuel:{k}','record',f"{f['liters']} لتر",'control');edge('t:'+f['truck'],i,'USED')
    for l in rows('leads'):
        i=node('l:'+l['name'],'client',l['name'],'sales');reads('lead-scorer',i,'SCORES')
        if l['replied']!='yes': reads('reply-drafter',i,'DRAFTS_FOR');reads('visit-booker',i)
        if l['quote_sent']=='yes': reads('followup-writer',i,'FOLLOWS_UP')
        if l['unit']: edge(i,node('u:'+l['unit'],'unit',l['unit'],'sales'),'ASKED_FOR')
    for x in rows('installments'):
        c=node('c:'+x['client'],'client',x['client'],'accounts');u=node('u:'+x['unit'],'unit',x['unit'],'accounts')
        edge(c,u,'BUYS');reads('installment-reminder',c,'REMINDS')
    for b in rows('boq'):
        p=node('p:'+b['project'],'project',b['project'],'accounts');i=node('b:'+b['item'],'item',b['item'],'control')
        edge(i,p,'PART_OF');reads('mustakhlas-builder',i);reads('budget-watcher',i,'WATCHES')
    for m in rows('materials'): reads('stock-watcher',node('s:'+m['material'],'material',m['material'],'control'),'WATCHES')
    for n in agents:
        if n!='morning-brief': edge('a:'+n,'a:morning-brief','REPORTS_TO')
    alerts=[x for n,r in done.items() if n!='morning-brief' for x in r['alerts']]
    for v in N.values():
        v['alert']=v['type'] not in('agent','module','company','record','unit') and any(v['label'] in a for a in alerts)
    layout(N,E,[m for m,_ in modules])
    return dict(nodes=list(N.values()),edges=E)

def layout(N,E,mods):
    """Small 3D force layout; departments pull their own cluster to a corner."""
    R=random.Random(7)
    anchor={'sales':(1,.55,.3),'site':(-1,.55,-.3),'accounts':(.85,-.7,-.5),'control':(-.85,-.7,.5)}
    P={i:[(anchor.get(v['module'],(0,0,0))[k])*150+R.uniform(-60,60) for k in range(3)] for i,v in N.items()}
    ids=list(N);n=len(ids)
    links=[(e['source'],e['target'],.004 if e['rel']=='REPORTS_TO' else .03) for e in E]
    for it in range(350):
        F={i:[0,0,0] for i in ids};temp=12*(1-it/350)+.5
        for a in range(n):
            pa=P[ids[a]]
            for b in range(a+1,n):
                pb=P[ids[b]];d=[pa[k]-pb[k] for k in range(3)];q=d[0]*d[0]+d[1]*d[1]+d[2]*d[2]+1
                f=(9000 if N[ids[a]]["type"] in("agent","module") and N[ids[b]]["type"] in("agent","module") else 2600)/(q*math.sqrt(q))
                for k in range(3): F[ids[a]][k]+=d[k]*f;F[ids[b]][k]-=d[k]*f
        for a,b,s in links:
            for k in range(3):
                d=P[b][k]-P[a][k];F[a][k]+=d*s;F[b][k]-=d*s
        for i in ids:
            v=N[i];t=anchor.get(v['module'])
            for k in range(3):
                if t: F[i][k]+=(t[k]*(230 if v['type'] in('module','agent') else 260)-P[i][k])*(.05 if v['type']=='module' else .012)
                else: F[i][k]-=P[i][k]*.05
            L=math.sqrt(sum(x*x for x in F[i])) or 1
            for k in range(3): P[i][k]+=F[i][k]/L*min(L,temp)
    for i in ids:
        if i=='company': P[i]=[0,0,0]
        N[i]['pos']=[round(x,1) for x in P[i]]

def cypher(g):
    q=lambda s:json.dumps(s,ensure_ascii=False)
    out=['// Neo4j import. Run in Neo4j Browser.','CREATE CONSTRAINT node_id IF NOT EXISTS FOR (n:Node) REQUIRE n.id IS UNIQUE;']
    for v in g['nodes']:
        out.append(f"MERGE (n:Node {{id:{q(v['id'])}}}) SET n:{v['type'].capitalize()}, n.label={q(v['label'])}, n.alert={'true' if v['alert'] else 'false'};")
    for e in g['edges']:
        out.append(f"MATCH (a:Node {{id:{q(e['source'])}}}),(b:Node {{id:{q(e['target'])}}}) MERGE (a)-[:{e['rel']}]->(b);")
    return '\n'.join(out)+'\n'
