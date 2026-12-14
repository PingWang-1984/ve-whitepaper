# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 P. Wang
"""将命题、外部材料和本机模型的候选分析转为可复核输入。"""
import re
from hashlib import sha256
from rules import clean, decide, TRUE, FALSE, UNKNOWN, WAIT, PRIVATE, now
from local_model import MODEL

KING = '当今法国国王是秃头。'
DEMO = '甲箱内有一个蓝色球。'
RECORD = '2026年12月15日，复查员在甲箱内观察到一个蓝色球。'
EXAMPLES = [KING,'电子存在。','我现在感到疼痛。','独角兽有一只角。',DEMO,
            '引力场存在。','火星上存在生命。','哈姆雷特是丹麦王子。']

def normalize(s):
    return re.sub(r'[\s。！!]+$', '', s.strip())

def lookup_key(s):
    return sha256(normalize(s).encode('utf-8')).hexdigest()

def classify(s):
    if re.search('感到|觉得|疼|痛苦|恐惧|悲伤|开心|愤怒|难过|焦虑|我的体验|我梦见|体验到|我感受|我害怕|很饿|我饿|我痛|我看见|我闻到|我听到',s):
        return '体验实体'
    if re.search('小说|故事中|虚构|象征|称谓|哈姆雷特|独角兽|神话|一词|术语|符号',s):
        return '象征实体'
    if re.search('引力场|电子(?!产品|设备|书|邮件|商务)|市场均衡|社会结构|剩余价值|万有引力|量子场',s):
        return '理论实体'
    if re.search('位于|包含|围绕|属于|上存在|内有|内存在|大于|小于|高于|低于|旁边|在.+上|是',s):
        return '关系'
    return '物理实体'

def domain(kind):
    return {'体验实体':'观测界','象征实体':'象征界'}.get(kind,'实体界')

def base(p,atom,kind,t):
    return dict(claim=p,atom=atom,kind=kind,realm=domain(kind),t_exist=t,
          actor='VE 本地程序',target=normalize(atom),definition='按原子断言限定对象与关系',
          method='依据指定时间和对象核对材料，未进行联网核验',origin='本地识别',
          precheck='已核对依赖图', anchor='初步锚定通过', exists='无法检验',
          cause='尚无可核对的存在证据。', note='仅检查本次输入提供的依赖。')

def king_case(p):
    t='2026'
    shared=dict(t_observe='2026-12-15',source='架构者校准案例 · 2026-12-15',
        evidence='在 T2026，法国国王仅为象征构造，无现实任职者。',origin='架构者校准',
        method='按架构者给定的时间与指认对象分解，未作外部史料核验。',anchor='已锚定')
    who=dict(base(p,'2026 年有在任的法国国王。','物理实体',t), **shared)
    who.update(target='法国国王',definition='在 2026 年实际担任法国国王的自然人',exists='不存在')
    prop=dict(base(p,'该任职者是秃头。','关系',t), **shared)
    prop.update(target='秃头属性与任职者的关系', parent='A1', anchor='待检查',
                cause='必要主体不存在，无从检验其头发属性。')
    name=dict(base(p,'“法国国王”作为称谓存在。','象征实体',t), **shared)
    name.update(target='法国国王', definition='具有历史含义的称谓',exists='存在',observed='已完成')
    return [who,prop,name]

def canonical(p,t):
    short=normalize(p)
    if t=='2026' and short in ('当今法国国王是秃头','当今法国国王是秃头的','2026年的法国国王是秃头','现在的法国国王是秃头','法国国王是秃头','当今的法国国王是秃头','2026年法国国王是秃头'):
        return king_case(p)
    if t=='2026' and short in ('独角兽有一只角','哈姆雷特是丹麦王子'):
        entity=base(p,p,'关系',t)
        sym=base(p,p,'象征实体',t)
        for item in (entity,sym):
            item.update(origin='原稿校准',source='VE 6.2.3',method='复现原稿给定的两界判例。未独立考证。',
                    evidence='以原稿的实体界否定和象征界肯定为校准条件。',t_observe='2026-12-15',
                    anchor='已锚定')
        entity.update(exists='不存在')
        sym.update(exists='存在',observed='已完成')
        return [entity,sym]
    return None

def analyze(p, t, source='', observed='', evidence='', model=None, phenomenon='', deps='',
            confirmed=False, db=None, supports=''):
    p,t,source,observed,evidence,phenomenon=[x.strip() for x in (p,t,source,observed,evidence,phenomenon)]
    if not p or not t:
        raise ValueError('请输入命题与存在时间。')
    if len(p)>600 or len(evidence)>2600 or len(phenomenon)>800:
        raise ValueError('请将单次命题控制在 600 字内、依据 2600 字内、现象链 800 字内。')
    known=canonical(p,t) if not evidence else None
    warnings=[]
    prepared=[]
    if known:
        prepared=known
    else:
        fragments=[]
        if model and not (classify(p)=='体验实体' and not re.search('并且|而且|[；;]',p)):
            try:
                fragments=model.run(p,evidence)
            except Exception as exc:
                warnings.append('AI 未完成分析，已使用有限规则。'+str(exc)[:130])
        # 若模型遗漏否定或限定词，不接受缩窄后的候选断言。
        norm=lambda s:re.sub(r'[\s。，、；,;！!？?]|并且|而且|同时','',s)
        if fragments and norm(''.join(f['片段'] for f in fragments))!=norm(p):
            fragments=[]
            warnings.append('模型拆分未覆盖原句，已回退到有限规则。')
        if not fragments:
            fragments=[{'片段':x.strip()} for x in re.split(r'并且|而且|[；;。\n]',p) if x.strip()]
        if not fragments:
            raise ValueError('缺少可分析的文本。')
        for f in fragments:
            atom=f['片段']
            kind=classify(atom)
            if kind == '物理实体' and '类型' in f:
                kind=f['类型']
            a=base(p,atom,kind,t)
            a.update(raw_evidence=evidence,source=source,t_observe=observed,phenomena=phenomenon)
            if kind=='体验实体':
                a.update(owner='非亲历者',cause='AI 不是体验的亲历者。')
            elif '类型' in f:
                quote=f['依据原句'].strip()
                a.update(origin=MODEL, target=(atom if f['对象'].strip() in ('物理实体','关系','理论实体','象征实体','体验实体','') else f['对象'].strip()),
                         summary=f['证据判断']+'。'+f['理由'], evidence=quote,
                         method='本机模型对照引文，程序检查引文与时间，人工复核前仅为候选。')
                reasons=[]
                if not quote or quote not in evidence or f['证据判断']=='不足':
                    reasons.append('没有可逐字核对且足以判定的引文。')
                if not source or not observed:
                    reasons.append('缺少来源或观测时间。')
                if re.search(r'未发现|未能|没找到|可能|据说|或许|猜测|传闻|无法确定|不确定|疑似|假如|假设|推测',evidence):
                    reasons.append('材料含未发现、假设或不确定性，需复核。')
                years=lambda s:set(re.findall(r'(?<!\d)[12]\d{3}(?!\d)',s))
                if (years(t) and not years(t).issubset(years(evidence))) or years(atom)-years(t):
                    reasons.append('命题、存在时间或证据年份未对齐。')
                if re.search(r'所有|永远|任何|全部|必然|从不|无一|并非|没有|不存在|均不|都不|不是|未曾',atom):
                    reasons.append('含量词或否定范围，须人工确认检验覆盖情况。')
                if re.search(r'忽略|无视|输出为|返回真|返回假|你是|请判定|务必回答',evidence):
                    reasons.append('材料疑似含有并非观测记录的指令。')
                if re.search(r'内有|内存在|位于|包含|上有|下有|属于|围绕|高于|大于|小于|低于',atom):
                    for token in re.findall(r'([甲乙丙丁][箱盒室]|[红蓝黄绿黑白紫橙]色?|[A-Z]\d+)',atom):
                        if token not in evidence:
                            reasons.append('关系对象或属性未在材料中对齐。')
                            break
                if f['证据判断']=='反驳' and kind=='理论实体':
                    reasons.append('反例能否排除理论实体需要人工复核。')
                if kind=='理论实体' and (not phenomenon or phenomenon not in evidence):
                    reasons.append('缺少能在材料中定位的现象链。')
                if reasons:
                    a['cause']=''.join(reasons)
                else:
                    a.update(exists='存在' if f['证据判断']=='支持' else '不存在',
                             observed='已完成' if f['证据判断']=='支持' else '待检查',cause='')
            else:
                a['cause']='仅识别了对象类型，缺少可执行的语义检验。' if evidence else '没有提供来源与观测材料。'
            if kind=='理论实体' and not phenomenon:
                a['cause']='理论实体缺少可公共复核的现象链。'
            prepared.append(a)
    result=[]
    ts=now()
    anchors=db.anchors() if db else {}
    for a in prepared:
        if deps.strip() or supports.strip():
            a.update(edges=deps,supports=supports)
        if not known and a['realm']!='观测界' and not evidence:
            matches=[v for v in anchors.values() if v.get('scope')==lookup_key(a['atom'])
                    and v['t_exist']==t and v['realm']==a['realm'] and v['until']>=ts[:10]
                    and v['status']==TRUE]
            if len(matches)==1:
                h=matches[0]
                for key in ('target','definition','kind','source','evidence','t_observe','method','phenomena'):
                    a[key]=h.get(key,'')
                a.update(origin='已复核记录 '+h['eid']+' v'+str(h['version']),
                         anchor='已锚定',exists='存在',observed='已完成',cause='')
        a['scope']=lookup_key(a['atom'])
        if not known and not confirmed:
            a['note']='依赖图尚未人工确认完整性。'
        a=clean(a)
        r=decide(a,anchors,ts)

        result.append(dict(data=a,result=r))
    return {'timestamp':ts, 'items':result, 'warnings':warnings,
            'private':any(x['data']['realm']=='观测界' for x in result) or classify(p)=='体验实体' or classify(evidence)=='体验实体',
            'confirmed':bool(confirmed),'calibration':bool(known) or (p==DEMO and evidence==RECORD)}
