"""受约束的中文语义分析。词表只指向指标或名称，不带真值。"""
from __future__ import annotations
import re, unicodedata
from dataclasses import dataclass
from datetime import date,timedelta
from decimal import Decimal

# 统计图表地址前缀、表头、消歧类型、同义名称、可作为该类实例的市场品名。
CROPS={
 '苹果':('apple','Apples','水果',('蘋果',),('富士苹果','红富士苹果')),
 '香蕉':('banana','Bananas','水果',(),()),
 '猕猴桃':('','','水果',('奇异果',),()),
 '橙子':('orange','Oranges','水果',('橙','甜橙'),('脐橙',)),
 '番茄':('tomato','Tomatoes','蔬菜',('西红柿',),('西红柿',)),
 '土豆':('potato','Potatoes','蔬菜',('马铃薯',),('马铃薯',)),
 '玉米':('maize','Maize (corn)','粮食',(),()),
 '小麦':('wheat','Wheat','粮食',(),()),
 '稻谷':('rice','Rice','粮食',('水稻',),()),
 '大豆':('soybean','Soybeans','粮食',('黄豆',),()),
 '甘蔗':('sugar-cane','Sugar cane','农作物',(),()),
 '可可豆':('cocoa-bean','Cocoa beans','农作物',(),()),
}
LEX={alias:name for name,(_,_,_,aliases,_) in CROPS.items() for alias in (name,*aliases)}
AREAS={'地球':'OWID_WRL','中国':'CHN','美国':'USA','日本':'JPN','印度':'IND','巴西':'BRA','法国':'FRA','德国':'DEU','英国':'GBR','加拿大':'CAN','澳大利亚':'AUS','韩国':'KOR','泰国':'THA','俄罗斯':'RUS','意大利':'ITA','西班牙':'ESP','新西兰':'NZL','南非':'ZAF','印度尼西亚':'IDN','越南':'VNM','智利':'CHL','埃及':'EGY'}
GEO='|'.join(sorted([*AREAS,'全世界','世界','全球','火星','月球','金星','木星','太阳'],key=len,reverse=True))
AREA='(?:'+GEO+')'
def normalize_area(s):
    return '地球' if s in (None,'','世界','全世界','全球') else s

@dataclass(frozen=True)
class Query:
    item: str
    area: str
    kind: str
    start: date
    end: date
    period: str
    negative: bool=False
    op: str=''
    threshold: str=''

    def summary(self):
        if self.op:
            return f'{self.start.year} 年{self.area}「{self.item}」的年产量 {self.op} {Decimal(self.threshold):,f} 吨'
        return f'{self.area}范围内'+('不存在' if self.negative else '存在')+f'「{self.item}」'+('（'+self.kind+'）' if self.kind else '')

    def allows(self,a,b=None):
        return self.start<=a<=(b or a)<=self.end

class Unsupported(ValueError):
    pass

def parse(text,today):
    s=re.sub(r'\s+','',unicodedata.normalize('NFKC',text)).strip('。?！!，,')
    if not s or len(s)>130: raise Unsupported('请输入一条简短的存在断言。')
    if re.search('此刻|现在|这一秒|此时|眼下|这一刻|当下|瞬间',s):
        raise Unsupported('命题限定到此刻。公开年报、市场日报或过去的观察都不足以证明这一瞬间。')
    s=re.sub(r'(吗|么|呢|是不是真的|对不对)$','',s)
    s=re.sub(r'^(请问|请判断|请判定|请问一下)', '',s)
    s=s.replace('是否真的','').replace('是否','').replace('真的','').replace('到底','')
    s=s.replace('有没有','有').replace('存不存在','存在').replace('是不是存在','存在')
    s=s.replace('并不存在','不存在').replace('并没有','没有')
    s=re.sub(r'是(不?存在)的$',r'\1',s)
    s=s.replace('真实存在','存在').replace('确实存在','存在')
    s=re.sub(r'^([\u3400-\u9fff]{1,10})是(地球上?|世界上)存在的一种(水果|动物|植物|蔬菜|农作物)$',r'\2存在\1这种\3',s)
    m=re.fullmatch(r'([12]\d{3})年('+AREA+r')(?:的)?(.{1,12}?)(?:的)?(?:年|总)?产量(大于|超过|高于|低于|少于|小于|不少于|至少为|不超过|等于|为|>=|<=|=|>|<)(\d{1,14}(?:\.\d+)?)(亿|万)?吨',s)
    if m:
        yr,place,raw,op,n,scale=m.groups()
        if raw not in LEX:raise Unsupported('还没有接入这种作物的可核验产量序列。')
        y=int(yr)
        if y>=today.year:raise Unsupported('这个统计年度尚未结束，预测值不能当作实测产量。')
        comp=next(k for k,v in {'>':('大于','超过','高于','>'),'<':('低于','少于','小于','<'),'≥':('不少于','至少为','>='),'≤':('不超过','<='),'=':('等于','为','=')}.items() if op in v)
        quantity=Decimal(n)*{None:1,'万':10000,'亿':100000000}[scale]
        return Query(LEX[raw],normalize_area(place),'年产量',date(y,1,1),date(y,12,31),'指定年度',op=comp,threshold=str(quantity))
    start,end,period=date(today.year-2,1,1),today,'一般存在 · 当年及前两个公历年'
    historical_negative=False
    dt=list(re.finditer(r'([12]\d{3})年(?:(\d{1,2})月(\d{1,2})日)?|今天|昨天|今年|去年|曾经|有史以来|从未',s))
    if len(dt)>1: raise Unsupported('检测到多个时间条件，当前不能可靠地拆开这些条件。')
    if dt:
        match=dt[0]; t=match.group()
        s=s[:match.start()]+s[match.end():]
        s=s.strip(',，')
        if match.start()==0:s=s.removeprefix('的')
        if t in ('今天','昨天'):
            start=end=today-timedelta(days=int(t=='昨天'));period='指定日期'
        elif t in ('曾经','有史以来','从未'):
            start=date.min;period='历史存在 · 截至本次判定'
            if t=='从未':historical_negative=True
        elif match.group(2):
            try: start=end=date(*map(int,match.groups()))
            except ValueError: raise Unsupported('原句中的日期无效。')
            period='指定日期'
        else:
            y=int(match.group(1)) if match.group(1) else today.year-int(t=='去年')
            start,end,period=date(y,1,1),min(today,date(y,12,31)),'指定年度'
        if start>today:raise Unsupported('目标时段尚未发生，不能把预测当作已发生的观测。')
    s=s.replace('曾存在','存在').replace('存在过','存在').replace('存在着','存在').replace('有过','有')
    # 每种模板均完整匹配，不把其他地点、嵌套否定或复句降格成全球存在。
    item=r'(?P<item>[\u3400-\u9fff·]{1,26}?)'
    area=r'(?P<area>'+AREA+r')(?:上|范围内|之中)?'
    pred=r'(?P<pred>不存在|存在|没有|有)'
    patterns=[r'(?:在)?'+area+r'[,，]?'+pred+item,item+r'[,，]?(?:在|于)'+area+pred,
              item+pred+r'(?:于|在)'+area,pred+item,item+pred]
    match=next((m for p in patterns if (m:=re.fullmatch(p,s))),None)
    if not match:
        raise Unsupported('这句话超出了已接入的检验范围。当前支持地球或部分国家的存在命题，以及指定年份的作物产量比较。')
    if historical_negative and match['pred'] in ('不存在','没有'):
        raise Unsupported('原句含嵌套否定，当前无法可靠拆分。')
    obj=match['item']
    place=normalize_area(match.groupdict().get('area'))
    if place not in AREAS:raise Unsupported('现有来源只记录地球上的实例，不能替代'+place+'的观测。')
    tag=re.fullmatch(r'(.+?)(?:这种|这类|这个|这一种|这一类)(水果|动物|哺乳动物|植物|鸟类|鱼类|昆虫|物种|蔬菜|农作物|粮食|生物|食品)',obj)
    obj,kind=tag.groups() if tag else (obj,'')
    if re.search(r'[的在有没不或和与我你他她这那你您某每都各仅无]|存在|曾经|可能|所有|任何|并且|火星|月球|地球|世界|宇宙|公司|手机|家里|房间|灭绝|想象|小说|虚构|网络|传说|至少|全部|只有|都能|真实|几个|一种|一个|一只|一颗|[省市县]',obj):
        raise Unsupported('无法把原句安全地归为单一对象的存在命题，已保留原来的限定条件。')
    name=LEX.get(obj,obj)
    if name in CROPS:
        canonical=CROPS[name][2]
        if kind and kind not in (canonical,'农作物','食品','生物'):
            raise Unsupported('原句中的类别与产量指标不同。不能把果实、植株或其他同名对象当作同一个对象。')
        kind=kind or canonical
    elif kind in ('水果','蔬菜','农作物','食品','粮食'):
        raise Unsupported('未找到该产品的可靠统计指标。即便查到同名植物，也不能直接证明其果实或产品。')
    elif len(name)>10: raise Unsupported('还不能可靠地识别这个对象。')
    return Query(name,place,kind,start,end,period,historical_negative or match['pred'] in ('不存在','没有'))
