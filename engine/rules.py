# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 P. Wang
"""VE 候选执行规则。没有网络调用，不将未知条件默认为否。"""
from datetime import datetime, timezone
from graph import inspect_graph

VERSION = '0.1.0-VE-20261215'
UNKNOWN = '不可判定'
REALMS = ('实体界', '象征界', '观测界')
TRUE, FALSE, FAILED = '真', '假', '锚定失败型不可判定'
OUT, SUSPEND = '未进入判定通道', '悬置型不可判定'
WAIT, INVALID, PRIVATE = '待复核', '逻辑无效', '不可判定（无权判定）'
OPTIONS = {
    'realm': REALMS, 'kind': ('物理实体', '理论实体', '关系', '象征实体', '体验实体'),
    'anchor': ('待检查', '已锚定', '初步锚定通过', '未检索到', '已过期', '建立失败'),
    'exists': ('待检查', '存在', '不存在', '无法检验'),
    'observed': ('待检查', '已完成', '未完成'),
    'chain': ('待检查', '有', '无'),
    'precheck': ('待检查', '已核对依赖图'),
    'owner': ('未确认', '亲历者本人', '非亲历者'),
}
FIELDS = ('claim', 'atom', 'actor', 'target', 'definition', 'source', 'method', 'evidence',
          't_exist', 't_observe', 'proof', 'edges', 'supports', 'until', 'note', 'cause', 'phenomena', 'origin', 'raw_evidence', 'summary', 'parent', 'scope')
def now():
    return datetime.now(timezone.utc).isoformat(timespec='microseconds')

def clean(raw):
    if not isinstance(raw, dict):
        raise ValueError('每条输入应为 JSON 对象')
    extra = set(raw) - set(OPTIONS) - set(FIELDS)
    if extra:
        raise ValueError('不支持的字段：' + ', '.join(sorted(extra)))
    if any(not isinstance(v, str) for v in raw.values()):
        raise ValueError('输入字段必须为文本')
    a = {k: raw.get(k, '').strip() for k in FIELDS}
    for k, values in OPTIONS.items():
        a[k] = raw.get(k, values[0])
        if a[k] not in values:
            raise ValueError(f'{k} 必须选择 ' + ' / '.join(values))
    if not a['claim'] or not a['atom']:
        raise ValueError('请填写原始命题和一条原子断言')
    if a['until']:
        from datetime import date
        if date.fromisoformat(a['until']).isoformat() != a['until']:
            raise ValueError('有效期格式为 YYYY-MM-DD')
    return a

def parse_edges(s):
    pairs = []
    for line in s.splitlines():
        if not line.strip():
            continue
        path = [p.strip() for p in line.replace('->', '→').split('→')]
        if len(path) < 2 or not all(path):
            raise ValueError('依赖关系每行一条路径，例如 A→B→A')
        pairs.extend(zip(path, path[1:]))
    return pairs

def decide(raw, anchors=None, timestamp=None):
    a = clean(raw)
    timestamp = timestamp or now()
    result = dict(rule_version=VERSION, t_judge=timestamp, trace=[], references={},
                  status=None, outcome=None, reason='', provision=None)
    def stop(value, why, provision):
        result.update(status=value, reason=why, provision=provision,
                      outcome=value if value in (TRUE,FALSE,FAILED,OUT,SUSPEND,UNKNOWN) else None)
        return result
    def wait(msg, section='7.5'):
        return stop(WAIT, msg, section)
    if a['realm']=='观测界' and a['owner']=='非亲历者':
        return stop(PRIVATE,'观测界只允许亲历者确认。','6.3 / 附录 C')
    if a['precheck'] != '已核对依赖图':
        return wait('尚未确认依赖结构。无依赖也需显式确认。', '7.1')
    pairs = parse_edges(a['edges'])
    ids = {s.strip() for s in a['supports'].splitlines() if s.strip()}
    refs = {k:v for k,v in (anchors or {}).items() if k in ids and
            v.get('realm') in REALMS[:2] and v.get('until','') >= timestamp[:10] and
            v.get('t_exist') == a['t_exist'] and v.get('t_exist') and
            v.get('status') == TRUE}
    graph = inspect_graph(pairs, refs)
    result['graph'] = graph
    result['references'] = refs
    if graph['blocked']:
        if ids - set(refs) or graph['ignored']:
            return wait('存在闭环，所填的外部支点缺失、超期、时间不符或不独立。请复核依赖图。','4.3.2')
        return stop(INVALID, '存在无独立外部锚点的闭环，预检终止。','4.3.2 / 7.1')
    result['trace'].append('闭环有外部支点' if graph['cycles'] else '未发现闭环')
    if a['parent'] and a['cause']:
        return stop('不适用',a['cause'],'7.3 / 必要前提未成立')
    if a['realm'] == '观测界':
        if a['owner'] == '非亲历者':
            return stop(PRIVATE, '观测界只允许亲历者确认。','6.3 / 附录 C')
        if a['owner'] != '亲历者本人':
            return wait('尚未确认是否为亲历者。','6.3')
    if a['realm'] == '象征界' and a['kind'] not in ('象征实体','关系'):
        return wait('请明确象征实体或象征关系。','6.2')
    if a['realm'] == '实体界' and a['kind'] not in ('物理实体','理论实体','关系'):
        return wait('请明确物理实体、理论实体或关系。','6.1')
    if a['realm'] == '观测界' and a['kind'] not in ('体验实体','关系'):
        return wait('请明确体验实体或体验关系。','6.3')
    if not a['t_exist']:
        return wait('缺少存在时间或时间窗口。','5.2')
    if a['anchor'] in ('待检查','未检索到','已过期'):
        return wait({'待检查':'请检查锚定。','未检索到':'尚需尝试建立新锚定。','已过期':'须重新锚定。'}[a['anchor']], '7.4')
    if not a['target'] or not a['method']:
        return wait('缺少指认对象或检验路径。','7.4')
    if a['anchor'] == '建立失败':
        if not a['evidence']:
            return wait('请说明尝试锚定失败的依据。','7.4')
        return stop(FAILED,'已尝试建立锚定，但未能指认对象或关系。','7.4 / A.5')
    result['trace'].append(a['anchor'])
    if not a['definition']:
        return wait('请填写实体的指认条件，关系须标明参与者和角色。','8.2')
    if a['exists'] == '待检查':
        return wait('尚未开始存在检验。','7.5')
    if a['exists'] == '无法检验':
        result['reason_code']='EXISTENCE_INCOMPLETE'
        return stop(UNKNOWN,'存在检验未完成。'+(a['cause'] or '证据不足，未确认存在或不存在。'),'7.5 / 架构者 2026-12-15')
    if a['kind']=='理论实体' and not a['phenomena']:
        result['reason_code']='PHENOMENON_CHAIN_MISSING'
        return stop(UNKNOWN,'存在检验未完成。缺少可公共复核的现象链。','6.1.3 / A.7')
    if not a['source'] or not a['evidence']:
        return wait('请记录依据和可追溯的来源。','7.5 / 8.2')
    result['trace'].append(a['exists'])
    if a['exists'] == '不存在':
        return stop(FALSE,'指定时间内存在检验为否。','4.2 / A.5')
    if a['observed'] == '待检查':
        return wait('尚未检查观测条件。','A.5')
    if a['observed'] == '已完成':
        if not a['t_observe']:
            return wait('已完成观测须给出观测时间。','5.2 / A.3')
        result['trace'].append('观测成立')
        return stop(TRUE,'锚定、存在与观测条件均已确认。','4.2 / A.3')
    result['trace'].append('观测未完成')
    if a['chain'] == '无':
        return stop(OUT,'观测未完成，未建立合法理推导链。','4.2 / A.5')
    if a['chain'] == '有' and a['proof']:
        return stop(SUSPEND,'观测未完成，已提供合法理推导链。','4.2 / 13.5 / A.5')
    return wait('请核对是否有合法理推导链，有则填写路径。','A.5')
