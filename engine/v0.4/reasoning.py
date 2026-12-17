"""先固定指称、关系和范围，再按读法逐项检验。"""
from __future__ import annotations
from datetime import date,datetime
import html, json, re, unicodedata
from urllib.parse import quote, urljoin, urlsplit
from concurrent.futures import ThreadPoolExecutor
from sources import Library,Unavailable,stamp,CST
from lexicon import terms,classification,entry
from language import parse,Unsupported

E,S,O='实体界','象征界','观测界'
Y,N,U='真','假','不可判定'
from determination import VERSION, RULES, PENDING, Target, decide, predicate_on_holder
PRESS='https://www.mfa.gov.cn/web/fyrbt_673021/jzhsl_673025/'

class Case:
    def __init__(self,text,lib,refresh,now,model):
        self.text=text
        self.lib=lib
        self.refresh=refresh
        self.now=now
        self.today=now.date()
        self.usemodel=model
        self.r=dict(version=VERSION,claim=text,started=stamp(),verdict=None,state='待分析',reading='',
                    terms=[],atoms=[],frame=[],proofs=[],hints=[],sources=[],notes=[],private=False,
                    window='',period='',summary='',parser='可复核规则')
    def get(self,url,hours):
        s=self.lib.get(url,hours,refresh=self.refresh)
        self.r['sources'].append(s.trace())
        return s
    def roles(self,**kw):
        self.r['frame']+=[dict(role=k,text=v) for k,v in kw.items() if v]
    def atom(self,domain,label,claim,result,reason,yes='',no='',requires=(),status='',evidence=(),scope=''):
        code='A'+str(len(self.r['atoms'])+1)
        self.r['atoms'].append(dict(id=code,domain=domain,label=label,claim=claim,verdict=result,
            reason=reason,support=yes,refute=no,requires=list(requires),status=status or result or '待检验',
            evidence=list(evidence),scope=scope))
        return code
    def ends(self,state,reading,summary,value=None):
        self.r.update(state=state,reading=reading,summary=summary,verdict=value)
    def finish(self):
        r=self.r
        r['domains']=[]
        for t in r['terms']:
            # 指称问题与有真值的词义检验分开。定义限定不能给原句判真。
            t['domain']=S
            t['definition']=('在当前辞典的第一个义项中，「'+t['term']+'」指'+t['senses'][0].split('。')[0]+'。') if t['senses'] else ''
            t['verdict']=Y if t['definition'] else None
        for domain in (E,S,O):
            ids=[a['id'] for a in r['terms']+r['atoms'] if a['domain']==domain]
            note={E:'没有独立提出可公共核验的现实事件。',S:'未单独断言某个作品、定义或规则。',O:'没有提出亲历者的感受。'}[domain]
            if not r['atoms']:note='尚未完成拆分。'
            r['domains'].append(dict(domain=domain,ids=ids,note='' if ids else note))
        r['rules']=RULES
        r['judged']=stamp()
        r['t_judge']=r['judged']
        r.setdefault('reason_code', {
            '待复核':'REVIEW_REQUIRED', '待消歧':'AMBIGUOUS',
            '拆分未完成':'PARSE_INCOMPLETE', '目标时段未到':'FUTURE_WINDOW',
            '目标时段未结束':'OPEN_WINDOW', '分时核验':'SPLIT_TIME',
            '证据不足':'INSUFFICIENT_EVIDENCE'}.get(r['state'], 'SCOPED_READING'))
        for a in r['atoms']:
            if a['status']=='无权判定':a['verdict']=None
            a.setdefault('reason_code', {
                '无权判定':'EXPERIENCER_ONLY', '待复核':'REVIEW_REQUIRED',
                '目标时段未到':'FUTURE_WINDOW', '目标时段未结束':'OPEN_WINDOW'
            }.get(a['status'],r['reason_code']))
            a.setdefault('t_exist',r.get('t_exist') or a['scope'] or r['window'] or None)
            a.setdefault('t_observe',None)
            a.update(t_judge=r['judged'],version=VERSION)
        if r['atoms'] and all(a['status']=='无权判定' for a in r['atoms']):
            r.update(reason_code='EXPERIENCER_ONLY',state='无权判定',verdict=None)
        r['sources']=sorted({s['url']:s for s in r['sources']}.values(),key=lambda x:x['url'])
        return r

def define(c,pair,roles=('主项','谓项')):
    a,b=terms(*pair,c.get,roles)
    for t in (a,b):
        t['id']='D'+str(len(c.r['terms'])+1)
        c.r['terms'].append(t)
    return a,b

def polarity(v,neg):
    if not neg or v not in (Y,N):return v
    return N if v==Y else Y

def song(c,name,*,neg=False,explicit=False):
    """曲目目录只能证明名称与曲目存在关系，不能证明词义间的类别关系。"""
    hits=[]; unavailable=False
    if re.fullmatch('[一-龥]{1,8}',name) and not c.r['private']:
        try:
            src=c.get('https://itunes.apple.com/search?term='+quote(name)+'&country=TW&entity=song&limit=40',72)
            rows=json.loads(src.text)['results']
            for x in rows:
                link=x.get('trackViewUrl','')
                if x.get('trackName')!=name or x.get('kind')!='song' or not x.get('artistName') or not x.get('trackId'):continue
                if urlsplit(link).netloc not in ('music.apple.com','itunes.apple.com') or not link.startswith('https://'):continue
                hits.append(dict(source='Apple Music 曲目目录',url=link,fact=x['artistName']+' · 《'+name+'》',
                  method='作品名称',locator='trackId '+str(x['trackId'])+' · kind=song',trace=[src.trace()],
                  note='仅确认目录中的曲目名和分类。没有认定原句特指这条记录。',verdict=polarity(Y,neg)))
                if len(hits)==2:break
        except (Unavailable,ValueError,KeyError,TypeError):unavailable=True
    c.r['proofs']+=hits
    why='命中同名曲目，名称相同不能把名称所说的事情等同于歌曲。' if hits else (
        '目录未能读取，不能断言同名作品不存在。' if unavailable else '检索范围内未找到完全同名且类型符合的曲目。有限的目录不能排除未收录作品。')
    v=polarity(Y,neg) if hits else U
    c.atom(S,'作品名读法',f'曲目目录中{"不存在" if neg else "存在"}一首题名为《{name}》的歌曲。',v,why,
           '核对题名、作者或演唱者、曲目编号和作品类型。','若限定到具体作品，可用该作品的正式分类排除。仅仅搜不到不够。',
           evidence=[h['url'] for h in hits],scope='只把左项当作题名')
    if explicit:c.ends('作品核对',f'《{name}》的作品类型',why,v)

def copula(c,subject,verb,obj):
    neg=verb in ('不是','并不是','并非','不属于','不等于')
    title=subject.startswith('《') and subject.endswith('》')
    left=subject[1:-1] if title else subject
    b=re.sub(r'^(?:一种|一首|一支|一部|一项|一个|一件|一条|一场|一面|一段)','',obj)
    if b=='歌' and obj in ('一首歌','一支歌'):b='歌曲'
    c.roles(主项=subject,关系=verb,谓项=obj)
    if title:
        if b in ('歌','歌曲'):return song(c,left,neg=neg,explicit=True)
        c.atom(S,'同名作品',f'{subject}{verb}{obj}。',U,'书名号指定了作品读法。缺少能够定位这一版本和类型的作品记录。',
               '核对题名、创作者、版本及作品类型。','同一版本的权威记录排除该类型。')
        c.ends('作品核对',c.text,'不把作品名称解释为通常词义。',U);return
    a,t=define(c,(left,b))
    if not b or not left:return
    refs=[a['id'],t['id']]
    defined=bool(a['senses'] and t['senses'])
    if verb in ('像','好比','如同','仿佛','犹如'):
        mapping(c,left,b,refs,True);c.ends('比喻读法',c.text,'比较两者的某种特征，不要求它们属于同一类。');return
    value,reason=classification(a,t)
    exact=verb in ('等于','就是','不等于')
    if exact and value==Y and left!=b:
        value=None;reason='单向归类不能推出两者同一，还要检验反方向。'
    val=polarity(value,neg)
    if neg and value in (Y,N):reason+='原句否定这项关系，因此反转归类结论。'
    criterion=(t['senses'][0].split('。')[0][:64] if t['senses'] else f'满足「{b}」的定义')
    hypo=f'若把「{left}」按本义理解，它是否必然满足「{b}」的识别条件？'
    holds=f'固定这两个义项后，每个符合「{left}」的实例都要满足“{criterion}”。'
    fails=f'存在一个符合「{left}」的实例，却不满足「{b}」的必要条件。'
    if exact:holds+='还需反过来也成立。';fails='任一方向有反例，即可排除同一关系。'
    c.atom(S,'字面同一' if exact else '字面归类',f'按所列义项，「{left}」{verb}「{b}」。',
           val or (U if defined else None),reason,fails if neg else holds,holds if neg else fails,refs,
           status='' if defined else '缺少词义',scope='只检验普通词义下的定义关系')
    if verb not in ('属于','不属于'):
        if b in ('歌','歌曲','音乐','小说','诗','电影'):
            if b in ('歌','歌曲'):song(c,left,neg=neg)
            else:c.atom(S,'作品名读法',f'有题名为《{left}》的{b}。',U,'这是另一个可能的指称。原句没有固定具体作品。',
                '定位到同名作品、作者和类型。','指定作品的正式分类可排除错误归类。')
        if not neg and value!=Y and t['type'] in ('作品','时间尺度','自然地理对象','器具','感受'):
            mapping(c,left,b,refs,False)
    if len(c.r['atoms'])>1:
        labels='、'.join(i['label'] for i in c.r['atoms'])
        c.ends('读法分列',hypo,'分开检验'+labels+'。只有固定左项的指称和关系，结论才有明确含义。')
    else:c.ends('定义检验' if defined else '待消歧',c.text,reason,val or (U if defined else None))

def mapping(c,a,b,refs,explicit):
    if b in ('歌','歌曲','音乐'):
        note=f'例如，可把「{a}」的过程比作一段旋律，把终止比作最后一个音。这只是可检验的解释，原句并未指定这种对应。'
    else:note=f'需要上下文指出「{a}」的哪种特征与「{b}」的哪种特征对应。'
    c.atom(S,'明确比喻' if explicit else '隐喻候选',f'说话者用「{b}」来呈现「{a}」的某个特征。',None,note,
      '语境给出具体对应，例如反复用同一组意象描写过程。','原文明确只在介绍同名作品，或给出的比喻关系与这项解释冲突。',refs,status='待语境确认')

def witness(c):
    """使用标题、发布时点、署名问答一起验证一次人类活动。"""
    idx=c.get(PRESS,8)
    lines=re.findall(r'href="(\./\d{6}/t\d{8}_\d+\.shtml)"[^>]*>(\d{4})年(\d+)月(\d+)日外交部发言人([^<>]{1,9})主持例行记者会',idx.text)
    for rel,y,m,d,who in lines[:4]:
        day=date(int(y),int(m),int(d))
        if day>c.today:continue
        try:doc=c.get(urljoin(PRESS,rel),48)
        except Unavailable:continue
        title=f'{y}年{m}月{d}日外交部发言人{who}主持例行记者会'
        content=re.sub(r'\s+','',html.unescape(re.sub('<[^>]+>','',doc.text)))
        pub=re.search(r'class="time"[^>]*>\s*<span>(\d{4}-\d\d-\d\d \d\d:\d\d)',doc.text)
        if not pub or not day<=date.fromisoformat(pub[1][:10])<=c.today:continue
        if pub[1]>c.now.strftime('%Y-%m-%d %H:%M'):continue
        if title not in content or not re.search(r'记者：.{3,800}?'+re.escape(who)+'：',content):continue
        c.r['proofs'].append(dict(source='外交部 · 例行记者会实录',url=doc.url,method='有日期的公开活动',fact=title,
            locator='发言人及记者问答 · 页面标示发布于 '+pub[1],trace=[idx.trace(),doc.trace()],
            note='采用具名问答是实际人类活动记录这一前提。仅靠网站在线、模型输出或一次键盘输入都不能证明有活人。',verdict=Y))
        return day
    return None

TIME=r'(?:[12]\d{3}年|今年|去年|明年)'
EXT=re.compile(r'(?P<pre>'+TIME+r')?[,，]?(?P<who>[一-龥]{1,9}?)(?P<m1>将会|将|会|已经|已|可能|预计|并未|没有|尚未|不会)?(?:于|在)?(?P<post>'+TIME+r')?(?P<m2>将会|将|会|已经|已|可能|预计|并未|没有|尚未|不会)?(?:彻底|全部)?(?P<what>灭绝|绝种|灭亡)(?:了|了吗|吗)?')
def extinction(c,m):
    who=m['who'];when=m['pre'] or m['post'] or ''
    if m['pre'] and m['post']:return False
    if re.search('梦|书|有人|据说|小说|认为|如果|不会|觉得|不是|没有|假如|可能|在|害怕|担心|宣称|说|并未|相信|希望',who):return False
    mod=(m['m1'] or '')+(m['m2'] or '')
    if m['m1'] and m['m2']:return False
    current=c.today.year
    y=int(when[:-1]) if when and when[0].isdigit() else current+{'今年':0,'去年':-1,'明年':1,'':0}[when]
    future=mod in ('将会','将','会','可能','预计','不会') or y>current
    neg=mod in ('并未','没有','尚未','不会')
    a,b=define(c,(who,'灭绝'),('对象','事件条件'))
    c.roles(对象=who,时间=when or '截至本次判断',事件=m['what'],时态='预测' if future else '已发生',极性='否定' if neg else '肯定')
    c.r['window']=str(y)+' 年' if when else '截至判定时'
    c.r['period']='预测' if future else '完成事件'
    human=who in ('人类','全人类','人类物种','智人','人类这个物种')
    group='人类' if human else who
    scope=f'在 {y} 年内' if when else '截至判定时'
    wording=group+scope+('不会' if neg and future else '没有' if neg else '会' if future else '已经')+'灭绝'
    c.r['condition']=f'若要确认灭绝，须先有存活的{group}个体，再有一个时点使最后一个个体消失，此后不再有存活者。这里假定物种灭绝不可逆。'
    if y>current:
        c.atom(E,'目标时段',wording,None,'所述年份尚未到来。预测无法作为已发生事件的观测。','目标时段届满后核对发生时间。','目标期结束后仍有个体存活即可排除灭绝。',['D1','D2'],status='目标时段未到')
        c.ends('目标时段未到',wording,'尚未进入目标时段。');return True
    observed=None
    if human:
        try:observed=witness(c)
        except (Unavailable,ValueError,KeyError):c.r['notes'].append('未取得可用的近期公开活动实录。')
    else:
        from engine import species
        from language import Query
        try:
            obs,notes=species(Query(who,'地球','物种',date(min(y,current-2),1,1),c.today,'观测期'),c.get)
            c.r['notes']+=notes
            if obs:
                ob=max(obs,key=lambda x:x.start);observed=ob.start
                c.r['proofs'].append(dict(source=ob.source_name,url=ob.url,method=ob.method,fact=ob.fact,locator=ob.locator,trace=ob.trace,note=ob.note,verdict=Y))
        except (Unavailable,ValueError,KeyError):c.r['notes'].append('未取得可采用的物种记录。')
    date_label=observed.isoformat() if observed else '目标观察时点'
    h=c.atom(E,'存活实例',f'{date_label} 有至少一个活着的{group}个体。',Y if observed else U,
      c.r['proofs'][0]['fact']+'。' if observed else '缺少可复核的实际活动或活体观测。未见个体不等于全部消失。',
      '一条日期相符的活体记录即可支持。','需要足以排除所有存活个体的证据。',['D1'],
      evidence=[p['url'] for p in c.r['proofs']])
    if not observed:
        c.atom(E,'时间与全称范围',wording,None,'没有找到反例也不能直接证明灭绝。','核对最后个体消失的时间和全球排除依据。','在主张的截止点以后发现存活个体。',[h,'D2'])
        c.ends('证据不足',wording,'人类输入、服务器运行或搜索结果都不自动成为活体证据。' if human else '缺少全球范围的检验。');return True
    if observed.year<y and when:
        c.atom(E,'时间错位',wording,U,'最后一次可用记录早于目标年份。它不能排除后来发生的灭绝事件。','定位灭绝发生时点和最后个体。','在目标年末之后找到存活个体。',[h,'D2'])
        c.ends('证据不足',wording,'现有活体证据早于待检时段。',U);return True
    boundary=min(date(y,12,31),observed)
    disproof=c.atom(E,'排除灭绝',f'{group}在 {boundary.isoformat()} 的核验界限前已经灭绝。',N,
       '若此前已灭绝，之后就不应再有活体。上述存活实例与这个必要条件矛盾。',
       '最后一个存活个体已经消失，并能排除仍有幸存者。','一个可靠的存活实例即可推翻此前已灭绝的说法。',[h,'D2'],scope='只到这次观测为止')
    if y<observed.year:
        v=Y if neg else N
        c.ends('已核验',wording,'有晚于整个目标年份的存活记录。',v);return True
    if future:
        c.atom(E,'尚未结束的预测',wording,None,'此前仍有存活个体，不能排除其后发生变化。','需要在目标时段内核实最后个体的消失。','年末过后仍有存活个体。',[disproof],status='目标时段未结束')
        c.ends('目标时段未结束',wording,'已覆盖的时段与尚未发生的时段分开。');return True
    c.atom(E,'记录之后',f'{date_label} 这次观测之后，直至判定时仍有{group}存活。',U,
      '最新的公开证据不能覆盖其后的每一刻。'+('如果现在确有一名活着的人在读这句话，此人就是直接反例。程序无法仅凭收到文本确认读者身份。' if human else ''),
      '获得目标时点的独立活体证据，或给出可靠的持续存在依据。','核实在间隔内最后一个个体消失且不再有幸存者。',[h])
    c.ends('分时核验',wording,f'截至 {date_label} 的观测，已灭绝的说法为假。'+
        ('原句为否定式，该范围内成立。' if neg else '')+'记录之后单独保留，不能外推到全年。')
    return True

def experiential(c,s):
    # 不把引语中的“我”、他人的感受或梦中事件提升为公共观测。
    said=re.fullmatch(r'(.{1,12}?)(?:说|声称|表示)[:：]?[「“"]?(.+?)[」”"]?',s)
    if said and re.search('感到|害怕|疼|痛|难过|梦见|生气|高兴|悲伤|愤怒',said[2]):
        person,content=said.groups()
        c.r['private']=True
        c.roles(说话者=person,转述内容=content)
        c.atom(E,'公开言说',f'{person}说过「{content}」。',U,'原句只给出了转述，没有能复核的发言原件。','在对应时段的原始录音中确认说话人和内容。','覆盖该时段的完整记录排除这次发言。')
        c.atom(O,'被转述的感受',f'{person}有引语所说的体验。',U,'录音即使证明说过，也不能替本人确认其内在感受。',status='无权判定')
        c.ends('分别检验','发言与体验','两个断言的确认权限不同。');return True
    m=re.fullmatch(r'(?P<p>我|他|她|你|小[一-龥]|当事人)(?P<t>此刻|现在|刚才|昨天|昨晚|曾经)?(?P<neg>没|没有|不)?(?P<v>梦见|梦到|感到|感觉到|体验到|看见|听见|觉得|很|有些|害怕|担心|相信|正在经历|疼|痛)(?P<x>.*)',s)
    if not m:return False
    p,t,neg,v,x=m.groups()
    if v in ('很','有些') and not re.search('痛|疼|怕|饿|冷|热|累|高兴|快乐|生气|愤怒|难过|悲伤|孤独|害怕|焦虑',x):return False
    c.r['private']=True
    c.roles(主体=p,时间=t or '原句时点',体验=(neg or '')+v,内容=x)
    c.atom(O,'第一人称体验',s,U,'只能由体验者本人确认。程序可以识别报告，不能替本人确认或否认。','本人在此时点确认原句所述体验。','本人明确否认原句所述体验。',status='无权判定')
    if x and v in ('梦见','梦到','看见','听见','觉得','相信','害怕','担心'):
        c.r['notes'].append('「'+x+'」是内嵌内容，原句没有单独断言它在现实中发生。')
    c.ends('权限边界',s,'本次只处理体验报告，不向公共来源发送原句。',U);return True

def fiction(c,s):
    m=re.fullmatch(r'(?:在)?(我写的小说|我的小说|这个故事|这首诗|我的诗|小说|故事|诗|童话|神话|电影|《[^》]+》)(?:中|里|的设定中)[，,：:]?(.+)',s)
    if not m:return False
    work,inner=m.groups()
    c.roles(符号系统=work,内嵌内容=inner)
    c.atom(S,'文本断言',f'{work}中写有「{inner}」。',U,'原句指定了叙事语境。当前没有可核对的具体版本和原文。','在指定版本定位到该情节或明确设定。','该版本同一处明确给出互斥设定，或完整核对后排除。')
    if re.search('感到|害怕|愤怒|疼痛|梦见',inner):
        c.atom(O,'嵌套体验',inner,U,'文本可以描述角色体验，判定者不拥有角色的第一人称位置。',status='无权判定')
    c.ends('作品内检验',f'核对{work}中的叙述','即使文本成立，也不能推出同一事件在现实中发生。',U)
    return True

def equations(c,s):
    import ast
    if not re.fullmatch(r'[\d+*/=()×÷－\-]+',s) or s.count('=')!=1 or len(s)>65:return False
    from fractions import Fraction
    def number(n):
        if isinstance(n,ast.Constant) and type(n.value)==int:return Fraction(n.value)
        if isinstance(n,ast.UnaryOp) and isinstance(n.op,ast.USub):return -number(n.operand)
        if not isinstance(n,ast.BinOp):raise ValueError
        a,b=number(n.left),number(n.right)
        if isinstance(n.op,ast.Add):return a+b
        if isinstance(n.op,ast.Sub):return a-b
        if isinstance(n.op,ast.Mult):return a*b
        if isinstance(n.op,ast.Div):return a/b
        raise ValueError
    left,right=s.split('=')
    c.roles(左项=left,关系='等于',右项=right)
    try:
        x,y=(number(ast.parse(t.replace('×','*').replace('÷','/'),mode='eval').body) for t in (left,right))
    except (SyntaxError,ValueError,ZeroDivisionError):
        c.ends('表达式未定义',s,'含未支持的表达式、未定义运算或语法错误。');return True
    ans=Y if x==y else N
    c.atom(S,'有理数等式',s,ans,f'左边化简为 {x}，右边化简为 {y}。','两边的值完全相同。','两边的值不同。')
    c.ends('运算完成',s,'使用精确分数运算，按有理数规则检验。',ans);return True

def separate(c,s):
    """保留转述和推论的方向，不能因为情绪真实就肯定另一事件。"""
    pair=re.fullmatch(r'(.{2,60}?)[,;]?(所以|因此|由此可见|这就证明|说明|这说明|并且|而且|同时|但是|但)(.{2,60})',s)
    if not pair or re.search('如果|要是|即使|假设|并非|并不是|“|”|「|」',s):return False
    a,op,b=pair.groups()
    if not re.search(r'^(我|他|她|你|小[一-龥])(?:此刻|昨天|现在|昨晚)?(?:很|感到|看见|害怕|梦见|觉得|听见|担心|疼|痛)',a):return False
    if not experiential(c,a):return False
    c.roles(连接=op,后件=b)
    if re.search(r'^(我|他|她|你)(?:也|都)?(?:很|感到|觉得|相信|害怕|梦见|听见|看见)',b):
        c.atom(O,'另一项体验',b,U,'应由这次体验的亲历者单独确认。',status='无权判定')
    elif '是' in b or '灭绝' in b:
        c.atom('待消歧','另一项主张',b,None,'必须独立指认后件中的对象与关系。没有从前面的感受推出真值。',status='待复核')
    else:
        c.atom(E,'被主张的外部事件',b,U,'没有能够独立核对后件的行为记录。前件即便成立，也不能单独作证。',
               '取得涵盖行为主体、对象、时点和上下文的原始记录。','检验完整记录或能直接排除该行为的反例。')
    if op in ('所以','因此','由此可见','这就证明','说明','这说明'):
        c.atom(S,'推论是否充分',f'仅凭「{a}」就必然推出「{b}」。',U,
          '前后件是两项不同的断言。还需要一条排除其他解释的推理规则。',
          '给出在指定条件下前件蕴含后件的独立规则。','构造前件成立、后件不成立的情况。',('A1','A2'))
    c.ends('逐项核验',s,'前件、后件和两者的关系必须分别审查。')
    return True

def fallback(c,s):
    # 语义模型只有提议权。未获检验的建议不自动取得真值。
    rows=[]
    if c.usemodel:
        from semantics import reader
        rows=reader.analyze(c.text)
    if not rows:
        c.ends('拆分未完成',s,'程序未能保留这句话的关系和限定条件，未赋予真值。')
        return
    c.r['parser']='本机模型候选 · 尚未核验'
    for row in rows:
        dom=row['界域']
        part=row['原片段']
        if dom==O:c.r['private']=True
        if not row['关系'] in part or len(part)<2:continue
        c.atom(dom,'候选断言',part,None,'提取出的关系为「'+row['关系']+'」。尚未验证它能否完整表达原句。',status='待复核')
        c.r['atoms'][-1]['proposal']={k:row[k] for k in ('主体','关系','客体')}
    if not c.r['atoms']:
        c.ends('拆分未完成',s,'模型提出的片段或关系与原文无法对齐。未赋予真值。');return
    c.ends('待复核',s,'只定位了候选断言。尚未核对语境、限定词和证明条件，未对原句赋值。')

# A role can be grounded even when there is no incumbent. Never infer vacancy
# from a missing directory entry, or invert the whole sentence for “不是”.
ROLE=r'[一-龥]{1,10}?(?:国王|女王|总统|校长|董事长|院长|会长|主席|市长)'
def role_claim(c,s):
    attr=re.fullmatch(r'(?:当今|现任|如今|当前)的?('+ROLE+r')(不是|是)([一-龥]{1,10})',s)
    outer=re.fullmatch(r'(?:当今|如今|当前)不存在(?:一位|一个)?([一-龥]{1,8}?)的('+ROLE+r')',s)
    if not (attr or outer) or re.search(r'据说|认为|如果|可能|或者|曾经|所有|并且|听说|假如|不是说',s):
        return False
    if attr:
        role,verb,feature=attr.groups()
    else:
        feature,role=outer.groups()
        verb='不存在'
    target=Target(role,'有实际在位者','职务管辖范围',c.today,c.today)
    # The optional adapter supplies reviewed documents, never a precomputed verdict.
    lookup=getattr(c.lib,'office_exclusion',None)
    record=lookup(target) if lookup else None
    result=decide(target,anchored=True,existence=False if record else None,record=record)
    c.roles(角色=role,属性=feature,否定范围='整个存在断言' if outer else '属性' if verb=='不是' else '无')
    c.r.update(t_exist=result['t_exist'],prerequisite=result,reason_code=result['reason_code'])
    excluded=result['verdict']==N
    basis=(record.basis if excluded else '需要能覆盖该职位和目标时段的制度或在位记录。缺少记录不能证明空缺。')
    ref=c.atom(E,'当前实例',role+'有实际在位者',result['verdict'],basis,status=result['state'])
    c.r['atoms'][-1].update(t_observe=result['t_observe'],reason_code=result['reason_code'])
    c.atom(E,'属性检验',role+'具有「'+feature+'」属性',None,'属性需要独立依据。',requires=[ref],
           status='无当前实例' if excluded else '等待前提')
    c.r['atoms'][-1]['reason_code']='NO_HOLDER' if excluded else 'PREREQUISITE_OPEN'
    outcome=predicate_on_holder(result,outer_negative=bool(outer))
    reason=('已排除当前在位者。否定整个存在断言。' if outer else
            '已排除当前在位者。肯定或否定属性都要求当前实例。') if excluded else basis
    if not excluded:
        conditional = ("否定整个存在断言的读法成立，条件判词为真。" if outer else
                       "肯定或否定属性都要求在位者，条件判词为假。")
        c.r["notes"].append("条件分析（§7.3.2）　若有充分记录排除当前在位者，"+conditional+
                            "此处未取得足够的在位记录，未将假设当作事实。")
    c.ends('已核验' if excluded else result['state'],s,reason,outcome)
    return True


def evaluate_text(text,*,library=None,refresh=False,model=False,now=None):
    c=Case(text,library or Library(),refresh,now or datetime.now(CST),model)
    s=re.sub(r'\s+','',unicodedata.normalize('NFKC',text)).strip('。!?，,')
    if not s or len(s)>130:
        c.ends('输入未识别',text,'输入为空或超出当前长度。');return c.finish()
    # 引述、设定和体验先限定内层断言的语境，防止向外泄漏。
    if fiction(c,s) or separate(c,s) or experiential(c,s) or equations(c,s):return c.finish()
    if role_claim(c,s):return c.finish()
    ext=EXT.fullmatch(s)
    if ext and extinction(c,ext):return c.finish()
    # 显式定义只能在本地规则系统内使用，不能证明现实存在。
    declaration=re.fullmatch(r'设定[:：]?([一-龥]{1,10})(?:是|指|定义为)([一-龥]{1,12})[,;，；]那么?([一-龥]{1,10}?)(不是|是)([一-龥]{1,12})',s)
    if declaration:
        a,b,x,v,y=declaration.groups()
        c.roles(约定=f'{a}指{b}',待检关系=x+v+y)
        ref=c.atom(S,'局部定义',f'在此处约定「{a}」指「{b}」。',None,'明确给出的约定只在当前语境有效。',status='前提')
        answer=polarity(Y,v=='不是') if (a,b)==(x,y) else U
        c.atom(S,'在该约定内',x+v+y,answer,'在局部系统内代入约定，不能推广到约定以外。','代入定义后关系成立。','代入定义后与明确约定矛盾。',[ref])
        c.ends('定义内检验',x+v+y,'限本句的约定。',answer)
        return c.finish()
    dual=re.fullmatch(r'([一-龥]{1,6})是什么[,、;]([一-龥]{1,6})又?是什么',s)
    if dual and not re.search('我|你|他|她|密码|身份证|电话|地址',s):
        define(c,dual.groups(),('词项一','词项二'))
        c.ends('词义核对','分别核对两个词的指称','两个词分别有定义，不能据此推出两者的关系。')
        return c.finish()
    s=re.sub(r'[,，]?(?:如何|怎么|在什么条件下)(?:才|能|会)?(?:不)?成立(?:[,，、](?:又)?(?:如何|怎么|在什么条件下)(?:才|能|会)?不成立)?$','',s)
    definition=re.fullmatch(r'(?:什么是([一-龥]{1,8})|([一-龥]{1,8})(?:又?是什么|是什么意思|指什么|的定义是什么))',s)
    if definition and not re.search('我|你|他|她|密码|身份证|电话|地址',s):
        word=definition[1] or definition[2]
        t=entry(word,'待指认词项',c.get)
        t['id']='D1'
        c.r['terms'].append(t)
        c.roles(词项=word,问题='指什么')
        c.ends('词义核对',word+'指什么',t['senses'][0] if t['senses'] else '没有获得词义原件。')
        return c.finish()
    inquiry=re.fullmatch(r'([一-龥]{1,7}?)(?:怎么能|怎么会|如何能|如何|为什么|怎么|何以|是否)(?:才)?是([一-龥]{1,8})',s)
    if inquiry and not re.search('我|你|他|她|密码|身份证|电话|地址|是否存在',s):
        copula(c,inquiry[1],'是',inquiry[2]);return c.finish()
    # 常见存在问句含“是否”，不可截成判断句中的“是”。
    basic=s.replace('是不是存在','存在').replace('是否存在','存在').replace('是否有','有')
    match=re.fullmatch(r'(《[^》]{1,15}》|[一-龥]{1,8}?)(并不是|不属于|属于|并非|不是|就是|等于|好比|如同|仿佛|犹如|像|是)([一-龥]{1,10}?)(?:吗)?',basic)
    if match and not re.search(r'[我他她你们哪谁这那每都是否不若又或和与]|并非|所有|据说|因为|传说|如果|有人|可能|存在|某些|觉得|说过|声称|以为|相信|认为|绝对|也许|好像|难道|如何|什么|怎么|为什么|密码|电话|地址|证件',match[1]+match[3]):
        copula(c,*match.groups());return c.finish()
    if re.search(r'我|你|他|她|梦|感受|觉得|疼|痛苦|感到|据说|无论|并非|所以|因为|如果|传闻|认为|隐私|焦虑|生气|愤怒|愿望|恐惧',s):
        c.r['private']=True
        fallback(c,s);return c.finish()
    try:q=parse(text,c.today)
    except Unsupported as ex:
        reason=str(ex)
        if '当前支持地球' in reason:
            fallback(c,s);return c.finish()
        if '身份' in reason or '对象' in reason or '类别' in reason or '表示' in reason:
            c.ends('待消歧',s,reason);return c.finish()
        if '时' in reason or '观测' in reason or '记录' in reason:
            c.atom(E,'证据边界',text,U,reason,'取得与对象、地点和目标时段相符的直接观测。','取得覆盖所述时空范围的排除证据。')
            c.ends('证据不足',s,reason,U)
        else:c.ends('未接入检验方法',s,reason)
        return c.finish()
    from engine import public_query
    prior=public_query(text,library=c.lib,refresh=refresh,today=c.today)
    c.r.update({k:v for k,v in prior.items() if k not in ('version','started','realm')})
    c.roles(对象=q.item,关系=q.op or ('不存在' if q.negative else '存在'),范围=q.area,时间=q.period)
    if q.op:
        yes='该地区、年度和单位一致的实测值满足比较条件。';no='相同统计口径的实测值不满足比较条件。'
    else:
        yes='有一条符合目标时段、类别和地域的实物观测。';no='须覆盖目标时段与地点，充分排除所有实例。'
        if q.negative:yes,no=no,yes
    for proof in prior['proofs']:
        c.atom(E,proof['method'],q.summary(),proof['verdict'],proof['fact']+proof['reason'],yes,no,evidence=[proof['url']])
        c.r['atoms'][-1].update(reason_code=proof['reason_code'],t_observe=proof['t_observe'],
                                 observation_kind=proof['observation_kind'])
    if not prior['proofs']:
        c.atom(E,'公共核验',q.summary(),None,' '.join(prior['notes']),yes,no,status=PENDING)
    c.r['summary']=('相同条件下存在相反的充分路径，按来源分别报告。' if prior['state']=='分列'
                    else prior['proofs'][0]['reason'] if prior['proofs'] else prior['notes'][-1])
    return c.finish()
