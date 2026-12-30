"""VE 0.4.1 自动取证。先构造可独立核对的观测，再执行判定。"""
from __future__ import annotations
import csv, html, io, json, re, operator
from dataclasses import dataclass, asdict
from concurrent.futures import ThreadPoolExecutor,as_completed
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from urllib.parse import urlencode,urljoin
from language import Query, parse, Unsupported, CROPS, AREAS
from sources import Library, Source, stamp, CST, Unavailable

from determination import VERSION as VER, RULES, Target, Record, decide, lineage, PENDING
INDEX='https://scs.moa.gov.cn/jcyj/index.htm'
OPS={'>':operator.gt,'<':operator.lt,'=':operator.eq,'≥':operator.ge,'≤':operator.le}
ISO2=dict(zip('中国 美国 日本 印度 巴西 法国 德国 英国 加拿大 澳大利亚 韩国 泰国 俄罗斯 意大利 西班牙 新西兰 南非 印度尼西亚 越南 智利 埃及'.split(),
              'CN US JP IN BR FR DE GB CA AU KR TH RU IT ES NZ ZA ID VN CL EG'.split()))

@dataclass(frozen=True)
class Observation:
    item:str
    area:str
    start:date
    end:date
    method:str
    source_name:str
    url:str
    fact:str
    locator:str
    trace:list
    quantity:Decimal|None=None
    note:str=''
    origin:str|None=None

def evaluate(q, observations):
    """核验各路径中断言所要求的事实。没有查到，不构成全域排除。"""
    proofs=[]; hints=[]; ignored=[]
    target=Target(q.item,q.summary(),q.area,q.start,q.end)
    for o in observations:
        if o.item!=q.item or (q.area!='地球' and o.area!=q.area) or (q.op and o.area!=q.area):
            ignored.append('对象或地点不一致，不能迁移结论。');continue
        if not q.allows(o.start,o.end):
            ignored.append('记录超出目标时段。');continue
        if not o.trace or not o.locator or not o.url or not o.fact.strip() or not o.source_name.strip():
            ignored.append('材料缺少可复核出处。');continue
        path=dict(source=o.source_name,url=o.url,fact=o.fact,locator=o.locator,trace=o.trace,
                  start=o.start.isoformat(),end=o.end.isoformat(),note=o.note,method=o.method)
        if o.method=='市场监测':
            hints.append(path);continue
        if o.method=='实际产量':
            v=o.quantity
            if v is None or not v.is_finite() or v<0:continue
            if q.op:
                if (o.start,o.end)!=(q.start,q.end) or not q.start.year==q.end.year:
                    ignored.append('年度指标未完整覆盖目标年度。');continue
                ok=OPS[q.op](v,Decimal(q.threshold))
                why=f'同一地区、同一年度、单位统一为吨，实测数值'+('满足' if ok else '不满足')+'比较条件。'
            elif v>0:
                ok=not q.negative
                why=f'记录的{q.item}实际产量大于零，支持该时段至少有一个实物实例。'
            else:
                ignored.append('零产量不能排除进口、库存或未纳入统计的个体。');continue
        elif o.method=='果品产销' and not q.op:
            if o.quantity is None or not o.quantity.is_finite() or o.quantity<=0:continue
            ok=not q.negative
            why='已发生的收销数量大于零。陕西宝鸡在'+('中国境内' if q.area=='中国' else '地球上')+'，一处实例就足以确认该类实物存在。'
        elif o.method=='物种观察' and not q.op:
            ok=not q.negative
            why='物种编号、学名、地点与日期相符，记录了一次实际观察。'
        else:continue
        if q.negative and not q.op:why+='一个实例即可排除“不存在”。'
        # A measured counterexample can exclude an existential requirement of
        # the *claim*. It never implies the observed item itself is absent.
        trace=tuple(t.get("url","") for t in o.trace if isinstance(t,dict))
        if len(trace)!=len(o.trace) or not all(trace):
            ignored.append("材料的上游路径不完整。");continue
        review=Record(target,o.url,o.locator,o.method,why,
                      o.note or "仅限本条材料的对象、时段和记录口径。",trace,
                      observed=stamp(),origin=o.origin,
                      coverage=why if not ok else "",sufficient=True if not ok else None)
        decision=decide(target,anchored=True,existence=ok,record=review,witnessed=True if ok else None)
        if decision["verdict"] is None:
            ignored.append(decision["state"]);continue
        path.update(decision=decision,origin=o.origin,reason_code=decision["reason_code"],
                    t_observe=review.observed, observed_event_start=path["start"],
                    observed_event_end=path["end"], observation_kind="核阅公开材料")
        path.update(verdict=decision['verdict'],reason=why)
        proofs.append(path)
    values={p['verdict'] for p in proofs}
    if len(values)>1:return None,'分列',proofs,hints,ignored
    if not values:return None,PENDING,proofs,hints,ignored
    return next(iter(values)),'已判定',proofs,hints,ignored

def annual(q, get):
    slug,col,*_=CROPS[q.item]
    if not slug:return [],(['没有接入这个品种的年产量指标。'] if q.op else [])
    base='https://ourworldindata.org/grapher/'+slug+'-production'
    source=get(base+'.csv',168)
    table=csv.reader(io.StringIO(source.text))
    header=next(table,[])
    if header!=['Entity','Code','Year',col+' - Production (tonnes)']:
        raise Unavailable('统计指标名称、类型或单位不吻合，已停用这一来源。')
    rows=[];years=[]
    for i,row in enumerate(table,2):
        if len(row)!=4 or row[1]!=AREAS[q.area] or not re.fullmatch(r'\d{4}',row[2]):continue
        y=int(row[2]);years.append(y)
        a=date(y,1,1);b=date(y,12,31)
        if not q.allows(a,b):continue
        try:v=Decimal(row[3])
        except InvalidOperation:continue
        if not v.is_finite() or v<0 or (not q.op and not v):continue
        rows.append(Observation(q.item,q.area,a,b,'实际产量','联合国粮农组织 · Our World in Data',base,
            f'{y} 年，{("全球" if q.area=="地球" else q.area)}{q.item}产量为 {v:,f} 吨。',
            f'CSV 第 {i} 行 · '+', '.join(row)+' · '+header[-1],[source.trace()],v,
            '按年统计。可以核对这个年度的产量，不能据此定位此刻的个体。',origin=f'FAO:{q.item}:{q.area}:{y}'))
    if not rows:
        span=f'{min(years)}—{max(years)} 年' if years else '无该地区序列'
        return [],['未取得目标时段内可用的年度产量记录。数据范围为'+span+'。']
    # 对普通存在句取最近成立的一个实例。相同年份若有多条记录则各自保留。
    newest=max(x.start for x in rows)
    return [x for x in rows if x.start==newest],[]

def harvest(q,get):
    if q.op or q.area not in ('地球','中国') or q.item not in ('苹果','猕猴桃'):return [],[]
    index=get('https://nyncj.baoji.gov.cn/col4165/col8957/index.html',24)
    links=re.findall(r'href="(\./\d{6}/t\d{8}_\d+\.html)"[^>]*title="(\d{4})年(\d{1,2})月全市果品产销信息"',index.text)
    for rel,year,month in sorted(links,reverse=True)[:6]:
        y,m=int(year),int(month)
        start=date(y,1,1)
        if m<7 or not q.allows(start):continue
        src=get(urljoin(index.url,rel),24*7)
        body=re.sub(r'\s','',html.unescape(re.sub(r'<[^>]+>','',src.text)))
        title=f'{y}年{m}月全市果品产销信息'
        if title not in body or f'{y}年果季' not in body:continue
        from calendar import monthrange
        end=date(y,m,monthrange(y,m)[1])
        if not q.allows(start,end):continue
        row=re.search(r'[。；]'+re.escape(q.item)+r'现收现销(\d+(?:\.\d+)?)万吨[，,][^。]{0,50}?[。；，,]入库(\d+(?:\.\d+)?)万吨',body)
        if not row:continue
        sold,stored=map(Decimal,row.groups())
        if sold<=0 or stored<=0:continue
        return [Observation(q.item,'中国',start,end,'果品产销','宝鸡市农业农村局 · '+title,src.url,
            f'{y} 年果季，截至 {m} 月，陕西宝鸡已现收现销{q.item} {sold} 万吨，入库 {stored} 万吨。',
            f'果品产销情况 · {q.item} · 现收现销 {sold} 万吨 · 入库 {stored} 万吨',
            [index.trace(),src.trace()],sold*10000,'按当季累计记录核验。未使用预计产量，未将入库量当作当前库存。')],[]
    return [],[]

def market_record(q,source,d,idx):
    text=re.sub(r'\s+','',html.unescape(re.sub(r'<[^>]+>','',source.text)))
    if d.isoformat() not in text or '据农业农村部监测' not in text:return None
    names={q.item,*CROPS[q.item][4]}
    for direction,goods,changes in re.findall(r'价格(升|降)幅前五名的是([^，。]+)，幅度分别为([^。；]+)',text):
        goods=re.split('[、和]',goods)
        rates=re.split('[、和]',changes)
        if len(goods)!=len(rates):continue
        for item,change in zip(goods,rates):
            if item not in names or not re.fullmatch(r'[0-9]+(?:\.[0-9]+)?%',change):continue
            return Observation(q.item,'中国',d,d,'市场监测','农业农村部 · 全国批发市场监测',source.url,
                f'{d.isoformat()}，{item}列入当日监测，价格'+('上升' if direction=='升' else '下降')+change+'。',
                f'价格{direction}幅榜 · {item} · {change}',[idx.trace(),source.trace()],
                note='近期市场活动的旁证。价格变动本身不证明产量、销量或当前库存。')

def market(q,get):
    if q.area not in ('地球','中国') or q.op or (not CROPS[q.item][4] and q.item not in ('香蕉','土豆','番茄')):return [],[]
    idx=get(INDEX,6)
    links=re.findall(r'href="(\./\d{6}/t(\d{8})_\d+\.htm)"[^>]*?农产品批发价格200指数',idx.text)
    selected=[]
    for rel,day in dict.fromkeys(links):
        d=datetime.strptime(day,'%Y%m%d').date()
        if q.allows(d):selected.append((d,urljoin(INDEX,rel)))
    if not selected:return [],[]
    found=[];failed=0
    def fetch(pair):
        d,url=pair
        return market_record(q,get(url,24*10),d,idx)
    with ThreadPoolExecutor(3) as workers:
        for i in (0,3):
            fs=[workers.submit(fetch,t) for t in sorted(selected,reverse=True)[i:i+3]]
            for f in as_completed(fs):
                try:
                    hit=f.result()
                    if hit:found.append(hit)
                except Unavailable:failed+=1
            if found:break
    return sorted(found,key=lambda o:o.start,reverse=True)[:1],(['部分市场日报暂不可用。'] if failed else [])

def object_field(value,label):
    if not isinstance(value,dict):
        raise Unavailable(label+'字段不是对象，不能核验。')
    return value

def array_field(value,label):
    if not isinstance(value,list):
        raise Unavailable(label+'字段不是数组，不能核验。')
    return value

def properties(entity,prop):
    out=[]
    claims=object_field(object_field(entity,'物种条目').get('claims',{}),'物种声明')
    for claim in array_field(claims.get(prop,[]),prop):
        claim=object_field(claim,prop+'声明')
        if claim.get('rank')=='deprecated':continue
        snak=object_field(claim.get('mainsnak',{}),prop+'键值')
        if 'datavalue' not in snak:continue
        v=object_field(snak['datavalue'],prop+'数据值').get('value')
        if isinstance(v,dict):v=v.get('id')
        if isinstance(v,str) and v not in out:out.append(v)
    return out

def valid_taxon(e,term):
    if 'Q16521' not in properties(e,'P31') or 'Q7432' not in properties(e,'P105'):return None
    names=set()
    labels=object_field(e.get('labels',{}),'物种名称')
    aliases=object_field(e.get('aliases',{}),'物种别名')
    for k,v in labels.items():
        if k.startswith('zh'):
            name=object_field(v,'中文名称').get('value')
            if not isinstance(name,str):raise Unavailable('中文名称不是字符串，不能核验。')
            names.add(name)
    for k,v in aliases.items():
        if k.startswith('zh'):
            for a in array_field(v,'中文别名'):
                name=object_field(a,'中文别名').get('value')
                if not isinstance(name,str):raise Unavailable('中文别名不是字符串，不能核验。')
                names.add(name)
    if term not in names:return None
    ids,scientific=properties(e,'P846'),properties(e,'P225')
    if len(ids)!=1 or not ids[0].isdigit() or len(scientific)!=1:return None
    return (ids[0],scientific[0])

def matches_record(row,q,key,name):
    if not isinstance(row,dict):return False
    issues=row.get('issues',[])
    if not isinstance(issues,list) or not all(isinstance(x,str) for x in issues):return False
    if row.get('occurrenceStatus') not in ('PRESENT','DETECTED'):return False
    if row.get('basisOfRecord')!='HUMAN_OBSERVATION':return False
    if row.get('species')!=name or str(row.get('speciesKey'))!=key:return False
    if row.get('kingdom') not in ('Animalia','Plantae'):return False
    if 'individualCount' in row and (type(row['individualCount']) is not int or row['individualCount']<=0):return False
    if not isinstance(row.get('countryCode'),str) or not row['countryCode']:return False
    if not str(row.get('key','')).isdigit():return False
    if q.area!='地球' and row.get('countryCode')!=ISO2[q.area]:return False
    if q.kind=='植物' and row.get('kingdom')!='Plantae':return False
    if q.kind in ('动物','鸟类','鱼类','哺乳动物','昆虫') and row.get('kingdom')!='Animalia':return False
    classes={'哺乳动物':('Mammalia',),'昆虫':('Insecta',),'鸟类':('Aves',),'鱼类':('Actinopterygii','Chondrichthyes','Sarcopterygii')}
    if q.kind in classes and row.get('class') not in classes[q.kind]:return False
    if any(x.startswith(('TAXON_MATCH_','TAXON_ID_NOT_FOUND','COUNTRY_COORDINATE_MISMATCH','ZERO_COORDINATE','RECORDED_DATE_INVALID','COORDINATE_INVALID')) for x in issues):return False
    return True

def species(q,get):
    # 只向名称服务发送候选名称。匹配的条目和编号不能单独判真。
    url='https://www.wikidata.org/w/api.php?'+urlencode(dict(action='wbsearchentities',search=q.item,language='zh',format='json'))
    search=get(url,168)
    hits=array_field(object_field(json.loads(search.text),'名称检索').get('search'),'名称检索结果')
    candidates=[]
    for x in hits:
        x=object_field(x,'名称检索条目')
        match=object_field(x.get('match',{}),'名称匹配')
        ident=x.get('id','')
        aliases=array_field(x.get('aliases',[]),'名称检索别名')
        desc=x.get('description','')
        if not isinstance(ident,str) or not all(isinstance(a,str) for a in aliases) or not isinstance(desc,str):
            raise Unavailable('名称检索字段类型不符，不能核验。')
        if not re.fullmatch('Q[0-9]+',ident):continue
        if match.get('text')!=q.item and q.item not in aliases:continue
        if re.search(r'\b(novel|film|album|disambiguation|fictional|article published|song|fiction|series|book|sports venue)\b',desc,re.I):continue
        if x['id'] not in candidates:candidates.append(x['id'])
    resolved={}
    for ident in candidates[:2]:
        src=get('https://www.wikidata.org/wiki/Special:EntityData/'+ident+'.json',168)
        entities=object_field(object_field(json.loads(src.text),'物种条目响应').get('entities'),'物种条目集')
        taxon=valid_taxon(object_field(entities.get(ident),'物种条目'),q.item)
        if taxon:resolved[taxon]=(ident,src)
    if len(resolved)!=1:
        return [],['未能把该名称唯一核对到一个可查的动植物物种。同名条目、传说或作品不能代替实体观察。']
    (key,name),(ident,entry)=next(iter(resolved.items()))
    url=f'https://api.gbif.org/v1/occurrence/search?taxonKey={key}&limit=20&occurrenceStatus=PRESENT&basisOfRecord=HUMAN_OBSERVATION'
    if q.start!=date.min:url+=f'&year={q.start.year},{q.end.year}'
    if q.area!='地球':url+='&country='+ISO2[q.area]
    if q.start==q.end:url+='&eventDate='+q.start.isoformat()
    src=get(url,24)
    paths=[]
    for r in array_field(object_field(json.loads(src.text),'物种观察响应').get('results'),'物种观察结果'):
        if not matches_record(r,q,key,name):continue
        try:day=date.fromisoformat(str(r.get('eventDate','')).split('T')[0])
        except ValueError:continue
        if not q.allows(day):continue
        country=next((k for k,v in ISO2.items() if v==r['countryCode']),r['countryCode'])
        paths.append(Observation(q.item,country,day,day,'物种观察','全球生物多样性信息网络 · GBIF',
            'https://www.gbif.org/occurrence/'+str(r['key']),
            f'{day.isoformat()}，{country}有一条{q.item}的人工观察记录。',
            f'{ident} → {name} → GBIF 物种 {key} → 记录 {r["key"]}',
            [search.trace(),entry.trace(),src.trace()],
            origin='GBIF:'+str(r['key']),note='只支持观测时有该物种实例。人工观察可能存在误认，不证明野生分布或数量。'))
    if not paths:return [],[f'已指认 {name}，但检索到的记录中没有同时通过物种、日期、地点和质量核对的观察。']
    return sorted(paths,key=lambda x:x.start,reverse=True)[:2],[]

def judge(text,*,library=None,refresh=False,model=False,now=None):
    from reasoning import evaluate_text
    return evaluate_text(text,library=library,refresh=refresh,model=model,now=now)

def public_query(text,*,library=None,refresh=False,today=None):
    lib=library or Library()
    report=dict(version=VER,claim=text,started=stamp(),realm='实体界',verdict=None,
                state='已判定',reading='',window='',period='',proofs=[],hints=[],notes=[],sources=[])
    today=today or datetime.now(CST).date()
    try:q=parse(text,today)
    except Unsupported as err:
        report.update(state='未能核验',reason_code='NO_ADAPTER',notes=[str(err)],judged=stamp())
        return report
    report.update(reading=q.summary(),period=q.period,
                  window=('历史记录' if q.start==date.min else q.start.isoformat())+' — '+q.end.isoformat())
    def get(url,hours):
        result=lib.get(url,hours,refresh=refresh)
        report['sources'].append(result.trace())
        return result
    jobs=(harvest,annual,market) if q.item in CROPS else (species,)
    evidence=[]
    with ThreadPoolExecutor(max_workers=3) as p:
        futures=[p.submit(fn,q,get) for fn in jobs]
        for fn,f in zip(jobs,futures):
            try:
                obs,notes=f.result()
                evidence.extend(obs);report['notes'].extend(notes)
            except (Unavailable,KeyError,ValueError,TypeError,IndexError,csv.Error) as err:
                label={harvest:'果品产销',annual:'年度统计',market:'市场旁证',species:'物种检索'}[fn]
                report['notes'].append(label+'暂时无法完成。'+(str(err) if isinstance(err,Unavailable) else '来源字段不符合检验要求。'))
    verdict,state,proofs,hints,ignored=evaluate(q,evidence)
    report.update(verdict=verdict,state=state,proofs=proofs,hints=hints,judged=stamp(),
                  rules=RULES,reason_code=('CONFLICTING_PATHS' if state=='分列' else
                  proofs[0]['reason_code'] if proofs else 'EXISTENCE_OPEN'),
                  t_exist=[q.start.isoformat(),q.end.isoformat()],
                  lineage=lineage(p.get("origin") for p in proofs))
    report['notes'].extend(ignored)
    if not proofs:report['notes'].append('没有足够依据确认或排除。检索未命中不能判假。')
    if any(s['mode']=='上次取得的原件' for s in report['sources']):
        report['notes'].append('有来源未能刷新，已明确标出上次取得的原件。')
    return report

if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser()
    ap.add_argument('claim')
    ap.add_argument('--refresh',action='store_true')
    ap.add_argument('--offline',action='store_true')
    args=ap.parse_args()
    print(json.dumps(judge(args.claim,refresh=args.refresh,library=Library(offline=args.offline),model=True),ensure_ascii=False,indent=2))
