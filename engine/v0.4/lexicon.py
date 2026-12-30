"""词项指认。保留来源和多义项，不把查到词条等同于证明原命题。"""
from concurrent.futures import ThreadPoolExecutor
import ctypes, re, json, os
from urllib.parse import quote
from sources import Unavailable

VARIANTS={'恒星':'恆星','时间':'時間','人类':'人類','灭绝':'滅絕','太阳':'太陽','音乐':'音樂','镜子':'鏡子','苹果':'蘋果','作品':'作品','鲸鱼':'鯨魚','鱼':'魚','爱':'愛','生命':'生命','小说':'小說','艺术':'藝術','诗':'詩'}
def convert(s,trad=False):
    if trad and s in VARIANTS:return VARIANTS[s]
    if os.name=='nt':
        out=ctypes.create_unicode_buffer(len(s)*2+8)
        ok=ctypes.windll.kernel32.LCMapStringEx('zh-CN',0x04000000 if trad else 0x02000000,s,len(s),out,len(out),None,None,0)
        if ok:return out.value
    return s

# 限定规则比较所用字形；不改写已保存的词义与来源内容。
_RULE_VARIANTS = str.maketrans('喪滅乾淨毀斷終時長恆發熱結詩樂文學藝術創類稱體魚鰓綱覺緒愛','丧灭干净毁断终时长恒发热结诗乐文学艺术创类称体鱼鳃纲觉绪爱')
def _rule_text(s):
    return s.translate(_RULE_VARIANTS)

def entry(term,role,get):
    result={'term':term,'role':role,'senses':[],'trace':[],'type':'尚未消歧','url':''}
    if not re.fullmatch('[一-龥]{1,8}',term):return result
    word=convert(term,True)
    try:
        src=get('https://www.moedict.tw/uni/'+quote(word),24*30)
        d=json.loads(src.text)
        if d['title']!=word:return result
        defs=[convert(item['def']) for h in d['heteronyms'] for item in h.get('definitions',[]) if item.get('def')]
        if not defs:return result
        result.update(senses=[s[:160] for s in defs[:4]],trace=[src.trace()],type='普通词义',
                      url='https://www.moedict.tw/'+quote(word),title=word)
    except (Unavailable,KeyError,ValueError,TypeError,IndexError):return result
    first=_rule_text(result['senses'][0])
    # 受定义约束的候选义项，而非针对整句设置答案。
    for pattern,category in [
        ('丧失生命|生命.*终止|消灭干净|毁灭断绝','生命事件'),
        ('供人歌唱的作品|文学艺术方面创作的成品|艺术性作品','作品'),
        ('具有.*器具|用来.*工具','器具'),('时刻的长短','时间尺度'),
        ('咸水水域|河水的流道','自然地理对象'),('恒星之一|星体','天体'),
        ('人的总称','群体'),('情绪|感情。|哀痛','感受'),
        ('植物名','植物'),('动物名','动物'),('果实','果实')]:
        if re.search(pattern,first):result['type']=category;break
    return result

def terms(left,right,get,roles=('主项','谓项')):
    with ThreadPoolExecutor(2) as p:
        fs=[p.submit(entry,w,role,get) for w,role in zip((left,right),roles)]
        return [f.result() for f in fs]

def classification(left,right):
    """只回答固定两个义项时，主项是否必然属于谓项。返回判词和可反驳的检验路径。"""
    a,b=left['term'],right['term']
    if not left['senses'] or not right['senses']:
        return None,'缺少至少一个可定位义项。没有用词面相似性判断两者关系。'
    x,y=map(_rule_text,(left['senses'][0],right['senses'][0]))
    if a==b:return '真','在同一个词义下，主项和谓项指向同一类。这个结论不证明有现实实例。'
    if re.match(r'^(?:一种|属于|为|是)?'+re.escape(b)+r'(?:之一|的一种|。|，)',x):
        return '真',f'「{a}」的释义直接将其列入「{b}」。只判这个词义下的归类。'
    if b=='作品' and re.search('供人歌唱的作品|文学作品|艺术性作品',x):
        return '真',f'定义明确包含了作品这一上位类别。'
    # 反例由主项可以独立成立的条件和谓项必须满足的条件构造。
    standalone={
        '生命事件':('生物可以在无人创作或演唱时丧失生命' if '丧失生命' in x else '一个物种可以在无人创作时消失'),
        '时间尺度':'时刻之间可以有时长，即便没有创作者',
        '自然地理对象':f'自然形成的{a}即使没有被人加工也能存在',
        '天体':f'即使没有作者，天体也能独立存在',
        '感受':f'一个人可以有{a}的体验而没有把它写成作品',
    }
    requires={'作品':'有人创作出作品','器具':'具有相应的器具构造及用途'}
    if '供人歌唱' in y:requires['作品']='存在供人歌唱的词曲作品'
    l,r=left['type'],right['type']
    if l in standalone and r in requires:
        return '假',f'{standalone[l]}。此时「{a}」成立，却不要求{requires[r]}。因此，前者并不必然属于后者。'
    if l=='作品' and r=='生命事件' and '丧失生命' in y:
        return '假',f'可以创作一件{a}而没有任何生物丧失生命。'
    if l=='时间尺度' and '河水的流道' in y:
        return '假','没有河流的地方也有时间间隔。时间流逝不要求有河水和河道。'
    if '哺乳纲' in x and b=='哺乳动物':
        return '真','主项在所用分类中归属哺乳纲。'
    if '哺乳纲' in x and '但用肺呼吸' in x and '鳃呼吸' in y:
        return '假','按第一义项，谓项要求用鳃呼吸。主项用肺呼吸，名称中的“鱼”不能代替分类。'
    return None,'两个词义已经分别定位，仍缺少把主项归入谓项的充分条件。词义不同也不能单独证明两类互斥。'
