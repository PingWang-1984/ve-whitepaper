# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 P. Wang
"""程序测试夹具。所有案例均为虚构条件，不构成事实证据。"""
from rules import TRUE, FALSE, FAILED, OUT, SUSPEND, UNKNOWN, PRIVATE, INVALID
BASE = dict(claim='样本盒 A 中有一枚蓝色圆片。', atom='蓝色圆片 B 位于样本盒 A 内。',
            actor='演示员', realm='实体界', kind='关系', target='包含(A,B)',
            definition='容器为 A，物件为 B。边界以 A 的内壁为准。',
            t_exist='演示时刻 T1', t_observe='演示时刻 T1', until='2099-12-31',
            precheck='已核对依赖图', anchor='已锚定', exists='存在', observed='已完成',
            method='核对盒号、圆片编号，检查盒内全部空间。', source='虚构的检查记录 DEMO-01',
            evidence='假设检查员看到了位于 A 内的 B。', note='合成测试，禁止用作真实证据')
def ex(**kw):
    return dict(BASE, **kw)
def unobserved(**kw):
    return ex(observed='未完成', t_observe='', evidence='设定存在条件成立，但目标观测尚未完成。', **kw)
CASES = [
    ('01 直接观测', TRUE, BASE),
    ('02 排除关系', FALSE, ex(exists='不存在', observed='待检查', evidence='假设已穷尽盒内空间并确认 B 在盒外。')),
    ('03 无法锚定', FAILED, ex(anchor='建立失败',exists='待检查',observed='待检查', t_observe='',
                                evidence='编号模糊，尝试重新识别后仍无法指认 A。')),
    ('04 无推导链', OUT, unobserved(chain='无')),
    ('05 有推导链', SUSPEND, unobserved(chain='有',proof='假设封盒前 B 已在 A 中，封口持续完好且无其他开口。')),
    ('06 存在未明', UNKNOWN, ex(exists='无法检验',observed='待检查',t_observe='',evidence='未能打开盒子，无法检查内部。')),
    ('07 封闭循环', INVALID, ex(edges='A→B→A')),
    ('08 非亲历者', PRIVATE, ex(claim='甲此刻感到疼痛。',atom='甲此刻感到疼痛。',kind='体验实体',
       realm='观测界',owner='非亲历者',target='甲的体验',definition='甲自述的感受',method='第三人转述',
       source='演示',evidence='转述无法替代亲历者确认。')),
]
