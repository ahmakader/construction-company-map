#!/usr/bin/env python3
"""Runs the company agents on CSV files.

  python run.py                     demo company (folder data/)
  python run.py --init my-data      create empty templates for your company
  python run.py --data my-data      run on your company (results in my-data/out/)
  python run.py --check --data my-data   only check your files
  python app.py                     page to type or paste your data, then run
  python run.py --add workers worker=محمود day_rate_egp=450 --data my-data
  python run.py --set installments unit=A-101 -- paid=yes --data my-data
  add --open to open the dashboard, --today to use today's date, or an agent name.

Python 3.9+, no packages, no API keys. Nothing is ever sent: drafts are saved as files."""
import json,math,sys,webbrowser,datetime as dt
from pathlib import Path
import graph,loader,store
ROOT=Path(__file__).resolve().parent
for stream in (sys.stdout,sys.stderr):
    try: stream.reconfigure(encoding='utf-8',errors='replace')
    except AttributeError: pass

ARGS=sys.argv[1:]
def option(name):
    if name not in ARGS: return None
    i=ARGS.index(name)
    if i+1>=len(ARGS) or ARGS[i+1].startswith('--'): sys.exit(f'{name} needs a folder name, e.g. {name} my-data')
    v=ARGS[i+1];del ARGS[i:i+2];return v
INIT=option('--init')
if INIT:
    n=loader.init(Path(INIT),ROOT/'data')
    sys.exit(print(f'{n} files created in {INIT}/. Fill them (Excel is fine, save as CSV UTF-8), then run:\n  python run.py --data {INIT} --open\nالملفات اتعملت. املاها ببياناتك وبعدين شغل الامر اللي فوق.'))
DATA=Path(option('--data') or ROOT/'data').resolve()
for flag,fn,done in (('--add',store.add,'added | اتضاف'),('--set',store.change,'changed | اتعدل')):
    if flag in ARGS:
        i=ARGS.index(flag);rest=ARGS[i+1:]
        if DATA==ROOT/'data': sys.exit(f'{flag} works on your own folder only: add --data my-data')
        if not rest or not (DATA/'company.json').exists(): sys.exit(f'use: {flag} SHEET column=value ... --data my-data (run --init first)')
        try: row=fn(DATA,rest[0],rest[1:])
        except store.Refused as e: sys.exit(f'Not saved | متحفظش:\n{e}')
        sys.exit(print(f'{rest[0]}.csv {done}: '+', '.join(f'{k}={v}' for k,v in row.items() if v)))
DEMO=DATA==ROOT/'data'
if not (DATA/'company.json').exists(): sys.exit(f'No company.json in {DATA}. Start with: python run.py --init my-data')
try: CO=json.loads((DATA/'company.json').read_text(encoding='utf-8-sig'))
except ValueError: sys.exit('company.json is not valid JSON. Check the quotes and commas. | ملف company.json فيه غلطة')
CO={'name':'My company','currency':'جنيه','gps_radius_m':200,**CO}
TABLES,PROBLEMS=loader.load(DATA)
def rows(n): return TABLES[n]
TODAY=dt.date.today() if '--today' in ARGS or not CO.get('today') else dt.date.fromisoformat(CO['today'])
DAY=lambda s:dt.date.fromisoformat(s)
money=lambda v:f"{v:,.0f} {CO['currency']}"
AGENTS={};DONE={}
MODULES=[('sales','العملاء والمبيعات'),('site','المواقع'),('accounts','الحسابات'),('control','المتابعة')]
def agent(name,module,title,icon):
    def deco(fn):
        AGENTS[name]=dict(module=module,title=title,icon=icon,fn=fn,doc=fn.__doc__);return fn
    return deco
def res(value,label,items,alerts=(),drafts=()):
    return dict(value=value,label=label,items=list(items),alerts=list(alerts),drafts=[dict(to=a,text=b) for a,b in drafts])
def score(l):
    s=0;b=float(l['budget_egp'] or 0);d=int(l['start_within_days'] or 999)
    s+=40 if b>=1_000_000 else 30 if b>=300_000 else 0
    s+=30 if d<=30 else 15 if d<=60 else 0
    s+=15 if float(l['area_m2'] or 0)>0 else 0
    s+=15 if any(k in l['message'] for k in ('معاينة','احجز','تشطيب')) else 0
    return s

@agent('lead-scorer','sales','تقييم العملاء','user-check')
def _():
    """Scores every lead 0-100 from budget, start date, area and intent."""
    L=sorted(rows('leads'),key=score,reverse=True);hot=[l for l in L if score(l)>=70]
    return res(len(hot),'عملاء جادين',[f"{l['name']}: {score(l)} من 100" for l in L])
@agent('reply-drafter','sales','تجهيز الردود','message-circle')
def _():
    """Drafts a first reply for every unanswered message. You review and send."""
    new=[l for l in rows('leads') if l['replied']!='yes']
    d=[(l['name'],f"اهلا {l['name']}، وصلتنا رسالتك. "+("تحب المعاينة امتى؟" if score(l)>=70 else "ممكن تقولنا المساحة والميزانية التقريبية؟")) for l in new]
    return res(len(d),'رد جاهز',[f"{a}: {b}" for a,b in d],drafts=d)
@agent('visit-booker','sales','المعاينات والحجز','calendar-check')
def _():
    """Proposes visit slots for serious leads and flags unit requests."""
    hot=[l for l in rows('leads') if score(l)>=70 and l['replied']!='yes']
    items=[];day=TODAY
    for i,l in enumerate(hot):
        day+=dt.timedelta(1)
        if day.weekday()==4: day+=dt.timedelta(1)
        items.append(f"{l['name']}: "+(f"طلب حجز وحدة {l['unit']}" if l['unit'] else f"معاينة {day:%d/%m} الساعة 11:00"))
    return res(len(items),'معاد مقترح',items)
@agent('followup-writer','sales','متابعة العروض','send')
def _():
    """Finds quotes with no contact for 4+ days and drafts the follow-up."""
    old=[l for l in rows('leads') if l['quote_sent']=='yes' and l['last_contact'] and (TODAY-DAY(l['last_contact'])).days>=4]
    d=[(l['name'],f"ازيك {l['name']}، حابين نطمن لو عندك اي سؤال في العرض. تحب نراجعه سوا يوم الاحد؟") for l in old]
    return res(len(d),'متابعة جاهزة',[f"{l['name']}: اخر تواصل من {(TODAY-DAY(l['last_contact'])).days} ايام" for l in old],drafts=d)

def metres(a,b,c,d):
    p=math.radians
    x=math.sin((p(c)-p(a))/2)**2+math.cos(p(a))*math.cos(p(c))*math.sin((p(d)-p(b))/2)**2
    return 12742000*math.asin(math.sqrt(x))
@agent('gps-attendance','site','حضور الـ GPS','map-pin')
def _():
    """Checks each clock-in location against its site (radius in company.json)."""
    S={s['site']:(float(s['lat']),float(s['lon'])) for s in rows('sites')}
    A=[a for a in rows('attendance') if DAY(a['date'])==TODAY]
    bad=[];ok=[]
    nogps=[a['worker'] for a in A if not (a['lat'] and a['lon'])]
    for a in A:
        if a['worker'] in nogps: continue
        m=metres(float(a['lat']),float(a['lon']),*S[a['site']])
        (ok if m<=CO['gps_radius_m'] else bad).append((a,m))
    items=[f"{s}: {sum(1 for a,_ in ok if a['site']==s)} عامل" for s in S]
    al=[f"{a['worker']} سجل من بعد {m/1000:.1f} كم عن {a['site']}" for a,m in bad]+[f"{w}: حضور من غير GPS، اتأكد منه" for w in nogps]
    return res(len(ok),'حاضر في الموقع',items,al)
@agent('truck-checker','site','فحص العربيات','truck')
def _():
    """Reads pre-trip checks and license dates."""
    al=[]
    for t in rows('trucks'):
        if t['brakes']!='ok': al.append(f"{t['truck']}: الفرامل محتاجة ميكانيكي")
        for k,n in (('lights','الانوار'),('tires','الكاوتش')):
            if t[k]!='ok': al.append(f"{t['truck']}: {n} محتاجة كشف")
        left=(DAY(t['license_expiry'])-TODAY).days
        if left<=30: al.append(f"{t['truck']}: الرخصة بتخلص بعد {left} يوم")
    return res(len(al),'تنبيه',[f"{len(rows('trucks'))} عربيات اتفحصت"],al)
@agent('progress-logger','site','يومية الموقع','camera')
def _():
    """Builds the daily site log: stage, note and photo count."""
    P={p['site']:p for p in rows('progress')}
    it=[f"{s['site']}: مرحلة {s['stage']} من {s['stages_total']} ({s['stage_name']})"+(f"، {P[s['site']]['photos']} صور" if s['site'] in P else '') for s in rows('sites')]
    return res(sum(int(p['photos']) for p in P.values()),'صورة امبارح',it,[f"{s['site']}: مفيش يومية امبارح" for s in rows('sites') if s['site'] not in P])

@agent('payroll-prep','accounts','اليوميات','users')
def _():
    """Turns this week's GPS-verified hours into pay (8 hours = 1 day)."""
    S={s['site']:(float(s['lat']),float(s['lon'])) for s in rows('sites')};rate={w['worker']:float(w['day_rate_egp']) for w in rows('workers')};H={}
    for a in rows('attendance'):
        if 0<=(TODAY-DAY(a['date'])).days<7 and (not (a['lat'] and a['lon']) or metres(float(a['lat']),float(a['lon']),*S[a['site']])<=CO['gps_radius_m']):
            H[a['worker']]=H.get(a['worker'],0)+float(a['hours'])
    pay={w:h/8*rate[w] for w,h in H.items()}
    return res(round(sum(pay.values())),'اجمالي اليوميات',[f"{w}: {H[w]:.0f} ساعة = {money(pay[w])}" for w in H])
@agent('mustakhlas-builder','accounts','المستخلص','file-text')
def _():
    """Approved quantities x contract price, minus retention and past payments."""
    B=rows('boq');p=(rows('previous_payments') or [dict(certificate_no=0,paid_egp=0,retention_pct=0)])[0]
    total=sum(float(b['qty_done_approved'])*float(b['unit_price_egp']) for b in B)
    ret=total*float(p['retention_pct'])/100;due=total-ret-float(p['paid_egp'])
    it=[f"{b['item']}: {float(b['qty_done_approved']):g} {b['unit']} = {money(float(b['qty_done_approved'])*float(b['unit_price_egp']))}" for b in B]
    it+=[f"استقطاع ضمان: {money(ret)}",f"المدفوع قبل كده: {money(float(p['paid_egp']))}"]
    return res(round(due),f"مستخلص {int(p['certificate_no'])+1}",it)
@agent('installment-reminder','accounts','اقساط العملاء','bell-ring')
def _():
    """Lists overdue and soon-due installments and drafts reminders."""
    d=[];it=[];al=[]
    for i in rows('installments'):
        if i['paid']=='yes': continue
        n=(DAY(i['due_date'])-TODAY).days
        if n<=7:
            (al if n<0 else it).append(f"{i['client']} ({i['unit']}): {money(float(i['amount_egp']))} "+(f"متاخر {-n} يوم" if n<0 else f"بعد {n} ايام"))
            d.append((i['client'],f"استاذ {i['client']}، بنفكر حضرتك بقسط وحدة {i['unit']} بقيمة {money(float(i['amount_egp']))} بتاريخ {DAY(i['due_date']):%d/%m}."))
    return res(len(d),'تذكير جاهز',it,al,d)

@agent('budget-watcher','control','الفعلي والمقايسة','chart-column')
def _():
    """Compares used quantities with the BOQ."""
    it=[];al=[]
    for b in rows('boq'):
        r=float(b['qty_used'])/float(b['qty_boq'])*100;it.append(f"{b['item']}: {r:.0f}% من المقايسة")
        if r>100: al.append(f"{b['item']} عدى المقايسة بـ {r-100:.0f}%")
    return res(len(al),'بند متجاوز',it,al)
@agent('fuel-watcher','control','البنزين','fuel')
def _():
    """Flags trucks whose litres per 100 km rose more than 10% week on week."""
    F={}
    for f in rows('fuel'): F.setdefault(f['truck'],{})[f['week']]=float(f['liters'])/float(f['km'])*100
    al=[f"{t}: الاستهلاك زاد {(v['this']/v['prev']-1)*100:.0f}%" for t,v in F.items() if len(v)==2 and v['this']>v['prev']*1.1]
    return res(len(al),'عربية زيادة',[f"{t}: {v['this']:.1f} لتر لكل 100 كم" for t,v in F.items() if 'this' in v],al)
@agent('stock-watcher','control','المخزن','package')
def _():
    """Warns when stock will run out before a new order can arrive."""
    it=[];al=[]
    for m in rows('materials'):
        d=float(m['on_hand'])/float(m['daily_use']);it.append(f"{m['material']}: يكفي {d:.0f} يوم")
        if d<=float(m['lead_days'])+1: al.append(f"اطلب {m['material']} النهارده، فاضل {d:.0f} يوم")
    return res(len(al),'طلب عاجل',it,al)
@agent('morning-brief','control','رسالة الصبح','sunrise')
def _():
    """Collects every alert from the other agents into one page."""
    al=[x for n,r in DONE.items() for x in r['alerts']]
    text=f"رسالة الصبح {TODAY:%d/%m}\n\nفي الموقع: {DONE['gps-attendance']['value']} عامل\nمستخلص مستني المراجعة: {money(DONE['mustakhlas-builder']['value'])}\n\nمحتاج قرارك:\n"+'\n'.join('- '+a for a in al)
    return res(len(al),'محتاج قرارك',[],al,drafts=[('صاحب الشركة',text)])

def main():
    want=[a for a in ARGS if not a.startswith('--')]
    if want and want[0] not in AGENTS: sys.exit('agents: '+', '.join(AGENTS))
    if PROBLEMS: print('Please check | راجع دول:\n'+'\n'.join('  - '+p for p in PROBLEMS))
    if '--check' in ARGS:
        print(', '.join(f'{n}: {len(r)}' for n,r in TABLES.items()));print('No problems found | مفيش مشاكل' if not PROBLEMS else '');return
    for n,a in AGENTS.items():
        DONE[n]=a['fn']()
    base=ROOT if DEMO else DATA/'out'
    out=base/'outbox';out.mkdir(parents=True,exist_ok=True)
    for old in AGENTS:
        if not DONE[old]['drafts'] and (out/f'{old}.md').exists(): (out/f'{old}.md').write_text('',encoding='utf-8')
    for n,r in DONE.items():
        if r['drafts']: (out/f'{n}.md').write_text('\n\n'.join(f"## {d['to']}\n{d['text']}" for d in r['drafts']),encoding='utf-8')
    for n in (want or AGENTS):
        r=DONE[n];print(f"\n[ok] {n}: {r['value']} {r['label']}")
        if want:
            for x in r['items']+['! '+y for y in r['alerts']]: print('  '+x)
    data=dict(company=CO['name'],date=f'{TODAY:%d/%m/%Y}',modules=MODULES,agents=[dict(id=n,module=a['module'],title=a['title'],icon=a['icon'],doc=a['doc'],**DONE[n]) for n,a in AGENTS.items()])
    data['files']={n:len(r) for n,r in TABLES.items()}
    data['graph']=g=graph.build(CO,MODULES,AGENTS,DONE,rows,TODAY)
    dash=ROOT/'dashboard' if DEMO else base
    (dash/'graph.json').write_text(json.dumps(g,ensure_ascii=False,indent=1),encoding='utf-8')
    (dash/'graph.cypher').write_text(graph.cypher(g),encoding='utf-8')
    icons=json.loads((ROOT/'dashboard/icons.json').read_text(encoding='utf-8'))
    html=(ROOT/'dashboard/template.html').read_text(encoding='utf-8').replace('__DATA__',json.dumps(data,ensure_ascii=False).replace('<','\\u003c')).replace('__ICONS__',json.dumps(icons)).replace('__PICS__',(ROOT/'dashboard/pics.json').read_text(encoding='utf-8'))
    page=dash/('index.html' if DEMO else 'dashboard.html');page.write_text(html,encoding='utf-8')
    (dash/'results.json').write_text(json.dumps(data,ensure_ascii=False),encoding='utf-8')
    print(f"\n{len(AGENTS)} agents ran. Dashboard: {page}\nDrafts: {out}")
    if '--open' in ARGS: webbrowser.open(page.as_uri())
if __name__=='__main__': main()
