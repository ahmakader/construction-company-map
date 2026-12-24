"""Writes the sheets safely. Used by the data page (app.py) and by `run.py --add / --set`."""
import csv,datetime as dt,io,shutil,tempfile
from pathlib import Path
import loader

class Refused(Exception): pass
UNIQUE={'sites':'site','workers':'worker','trucks':'truck'}

def unique(sheet,rows):
    k=UNIQUE.get(sheet);names=[r.get(k,'') for r in rows] if k else []
    twice=sorted({n for n in names if n and names.count(n)>1})
    if twice: raise Refused(f'{sheet}: {", ".join(twice)} متسجل مرتين | listed twice (to edit use --set)')
COLS={n:v[0].split(',') for n,v in loader.SPEC.items()}

def read(folder,sheet):
    """Every row as typed, including rows the loader would skip."""
    path=folder/f'{sheet}.csv'
    if not path.exists(): return list(COLS[sheet]),[]
    try: text=path.read_text(encoding='utf-8-sig')
    except UnicodeDecodeError: raise Refused(f'احفظ {sheet}.csv بصيغة CSV UTF-8 الاول | save {sheet}.csv as CSV UTF-8 first')
    reader=csv.DictReader(io.StringIO(text))
    head=[h.strip() for h in reader.fieldnames or []]
    head+=[c for c in COLS[sheet] if c not in head]
    rows=[{(k or '').strip():(v or '').strip() for k,v in r.items() if k} for r in reader]
    return head,[r for r in rows if any(r.values())]

def write(folder,sheet,rows,head=None):
    """Keeps a backup of the old file, then replaces it."""
    path=folder/f'{sheet}.csv';head=head or read(folder,sheet)[0]
    try:
        if path.exists():
            back=folder/'backup';back.mkdir(exist_ok=True)
            shutil.copy2(path,back/f'{sheet}-{dt.datetime.now():%Y%m%d-%H%M%S-%f}.csv')
        with open(path,'w',encoding='utf-8-sig',newline='') as f:
            w=csv.DictWriter(f,head,extrasaction='ignore');w.writeheader();w.writerows(rows)
    except PermissionError: raise Refused(f'اقفل {sheet}.csv في Excel وجرب تاني | close {sheet}.csv in Excel and try again')

def split_location(values):
    """Accepts '30.013, 31.4913' copied from Google Maps in the lat field."""
    lat=values.get('lat','')
    found=loader.location(lat)   # None for a single number
    if found: values['lat'],values['lon']=found
    elif 'goo.gl' in lat: raise Refused('اللينك المختصر مفيهوش ارقام: افتحه وانسخ الرقمين | short link: open it and copy the two numbers')
    return values

def check(folder,sheet,row):
    """Raises Refused if the loader would skip this row."""
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        for ref in ('sites','workers','trucks'):
            if (folder/f'{ref}.csv').exists(): shutil.copy(folder/f'{ref}.csv',tmp)
        head,old=read(folder,sheet)
        write(tmp,sheet,(old if sheet in ('sites','workers','trucks') else [])+[row],head)
        before=len(loader.load(folder)[0][sheet]) if sheet in ('sites','workers','trucks') else 0
        tables,problems=loader.load(tmp)
        if len(tables[sheet])!=before+1:
            raise Refused('\n'.join(p for p in problems if p.startswith(sheet+'.csv')) or 'bad row')

def pairs(args,sheet):
    if sheet not in COLS: raise Refused('sheets: '+', '.join(COLS))
    out={}
    for a in args:
        k,sep,v=a.partition('=')
        if not sep or k not in COLS[sheet]: raise Refused(f'{sheet} columns: '+', '.join(COLS[sheet])+'  (write column=value)')
        out[k]=v.strip()
    return out

def add(folder,sheet,args):
    row=split_location(pairs(args,sheet))
    if not row: raise Refused('nothing to add')
    head,rows=read(folder,sheet)
    row={c:row.get(c,'') for c in head}
    if row in rows: raise Refused('this exact row is already there | الصف ده موجود بالفعل')
    unique(sheet,rows+[row]);check(folder,sheet,row);write(folder,sheet,rows+[row],head)
    return row

def change(folder,sheet,args):
    """--set SHEET column=value ... -- column=newvalue ... ; exactly one row must match."""
    if '--' not in args: raise Refused('use: --set SHEET column=value -- column=newvalue')
    i=args.index('--');find=pairs(args[:i],sheet);new=split_location(pairs(args[i+1:],sheet))
    if not find or not new: raise Refused('say which row and what changes')
    head,rows=read(folder,sheet)
    hit=[n for n,r in enumerate(rows) if all(r.get(k,'')==v for k,v in find.items())]
    if len(hit)!=1: raise Refused(f'{len(hit)} rows match, need exactly 1 | لازم صف واحد يطابق')
    row={**rows[hit[0]],**new};check(folder,sheet,row);rows[hit[0]]=row;unique(sheet,rows);write(folder,sheet,rows,head)
    return row
