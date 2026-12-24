"""Reads and cleans the CSV files. Bad rows are skipped and reported, never crash the run."""
import re,csv,datetime as dt

# file: (columns, date columns, number columns)
SPEC={
 'sites':('site,lat,lon,stage,stages_total,stage_name','','lat,lon'),
 'workers':('worker,day_rate_egp','','day_rate_egp'),
 'trucks':('truck,lights,tires,brakes,license_expiry','license_expiry',''),
 'leads':('name,message,budget_egp,area_m2,start_within_days,unit,replied,quote_sent,last_contact','last_contact','budget_egp,area_m2,start_within_days'),
 'attendance':('date,worker,site,lat,lon,hours','date','lat,lon,hours'),
 'progress':('date,site,note,photos','date','photos'),
 'fuel':('truck,week,km,liters','','km,liters'),
 'boq':('project,item,qty_boq,qty_used,qty_done_approved,unit,unit_price_egp','','qty_boq,qty_used,qty_done_approved,unit_price_egp'),
 'previous_payments':('project,certificate_no,paid_egp,retention_pct','','certificate_no,paid_egp,retention_pct'),
 'installments':('client,unit,due_date,amount_egp,paid','due_date','amount_egp'),
 'materials':('material,on_hand,daily_use,lead_days,unit','','on_hand,daily_use,lead_days'),
}
MAY_BE_EMPTY={'budget_egp','area_m2','start_within_days','last_contact'}
DIGITS=str.maketrans('٠١٢٣٤٥٦٧٨٩٫','0123456789.')
WORDS={'نعم':'yes','ايوه':'yes','أيوه':'yes','لا':'no','y':'yes','n':'no','true':'yes','false':'no','سليم':'ok','تمام':'ok'}

def date(v):
    for f in ('%Y-%m-%d','%d/%m/%Y','%d-%m-%Y','%Y/%m/%d','%m/%d/%Y'):
        try: return dt.datetime.strptime(v,f).date().isoformat()
        except ValueError: pass
    raise ValueError(v)

def number(v):
    v=re.sub(r'[,٬\s]','',v.translate(DIGITS)); float(v); return v

PAIR=r'(-?\d{1,3}\.\d+)\s*(?:,|،|%2C)\s*\+?(-?\d{1,3}\.\d+)'
PLACES=[r'!3d(-?\d+\.\d+)!4d(-?\d+\.\d+)',r'[?&](?:q|query|ll|destination)=(?:loc:)?'+PAIR,r'/(?:search|place|dir)/'+PAIR,r'@'+PAIR,r'^\D{0,3}?'+PAIR+r'\D{0,3}$']

def location(text):
    """(lat, lon) from two numbers or a full Google Maps link, else None. Short links hold no numbers."""
    text=text.translate(str.maketrans('٠١٢٣٤٥٦٧٨٩٫','0123456789.')).strip()
    for p in PLACES:
        m=re.search(p,text)
        if m and abs(float(m[1]))<=90 and abs(float(m[2]))<=180: return m[1],m[2]

def load(folder):
    T={};problems=[]
    for name,(cols,dates,nums) in SPEC.items():
        T[name]=[];path=folder/f'{name}.csv'
        if not path.exists(): problems.append(f'{name}.csv: not found (skipped) | الملف مش موجود');continue
        try: text=path.read_text(encoding='utf-8-sig')
        except UnicodeDecodeError:
            problems.append(f'{name}.csv: save it as "CSV UTF-8" | احفظه بصيغة CSV UTF-8');continue
        reader=csv.DictReader(text.splitlines())
        missing=[c for c in cols.split(',') if c not in [(h or '').strip() for h in reader.fieldnames or []]]
        if missing: problems.append(f'{name}.csv: missing columns {", ".join(missing)} | اعمدة ناقصة');continue
        for n,raw in enumerate(reader,2):
            r={(k or '').strip():(v or '').strip() for k,v in raw.items() if k}
            if not any(r.values()): continue
            found=location(r.get('lat','')) if 'lat' in r else None
            if found: r['lat'],r['lon']=found
            try:
                for c in cols.split(','):
                    col=c
                    v=r[c]
                    if c in dates.split(',') or c in nums.split(','):
                        if v or not (c in MAY_BE_EMPTY or (name=='attendance' and c in('lat','lon'))): r[c]=date(v.translate(DIGITS)) if c in dates.split(',') else number(v)
                    elif c in ('replied','quote_sent','paid','lights','tires','brakes','week'):
                        r[c]=WORDS.get(v.lower(),v.lower())
            except ValueError: problems.append(f'{name}.csv row {n}: bad value in "{col}" (skipped) | قيمة غلط');continue
            T[name].append(r)
    def keep(name,test,why):
        good=[r for r in T[name] if test(r)]
        if len(good)<len(T[name]): problems.append(f'{name}.csv: {len(T[name])-len(good)} rows skipped, {why}')
        T[name]=good
    sites={r['site'] for r in T['sites']};workers={r['worker'] for r in T['workers']};trucks={r['truck'] for r in T['trucks']}
    keep('attendance',lambda r:r['site'] in sites and r['worker'] in workers,'site or worker not listed in sites.csv / workers.csv | موقع او عامل مش متسجل')
    keep('progress',lambda r:r['site'] in sites,'site not listed in sites.csv | موقع مش متسجل')
    keep('fuel',lambda r:r['truck'] in trucks and float(r['km'])>0 and r['week'] in('prev','this'),'unknown truck, km is 0, or week is not prev/this | عربية او اسبوع غلط')
    keep('materials',lambda r:float(r['daily_use'])>0,'daily_use must be above 0 | الاستهلاك لازم اكبر من صفر')
    keep('boq',lambda r:float(r['qty_boq'])>0,'qty_boq must be above 0 | كمية المقايسة لازم اكبر من صفر')
    return T,problems

def init(folder,example):
    """Creates empty templates with the right column names. Never overwrites."""
    folder.mkdir(parents=True,exist_ok=True);made=0
    files={f'{n}.csv':v[0]+'\n' for n,v in SPEC.items()}
    files['company.json']='{\n "name": "اسم شركتك",\n "currency": "جنيه",\n "gps_radius_m": 200\n}\n'
    for f,t in files.items():
        if not (folder/f).exists():
            (folder/f).write_text(t,encoding='utf-8-sig' if f.endswith('.csv') else 'utf-8');made+=1
    return made
