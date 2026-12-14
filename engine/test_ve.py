# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 P. Wang
import unittest, tempfile, json, sqlite3
from pathlib import Path
from rules import *
from cases import BASE, CASES, ex
from analyze import analyze, KING, DEMO, RECORD
from graph import inspect_graph
from store import Store

class Fake:
    def __init__(self,quote,verdict='支持'):
        self.quote=quote
        self.verdict=verdict
    def run(self,p,e):
        return [{'对象':'甲箱的球','类型':'物理实体','片段':p,'依据原句':self.quote,
                 '证据判断':self.verdict,'理由':'仅供测试'}]

class VE(unittest.TestCase):
    def setUp(self):
        self.db=Store(':memory:')
    def tearDown(self):self.db.close()
    def test_outputs(self):
        for name,want,a in CASES:
            with self.subTest(name=name):self.assertEqual(decide(a)['status'],want)
    def test_missing_anchor(self):
        for state in ('未检索到','已过期','待检查'):
            self.assertEqual(decide(ex(anchor=state))['status'],WAIT)
    def test_no_phenomena(self):
        self.assertEqual(decide(ex(kind='理论实体'))['status'],UNKNOWN)
    def test_phenomena(self):
        self.assertEqual(decide(ex(kind='理论实体',phenomena='测试链条'))['status'],TRUE)
    def test_unknown(self):
        r=decide(ex(exists='无法检验',cause='遮挡'))
        self.assertEqual(r['outcome'],UNKNOWN)
        self.assertIn('遮挡',r['reason'])
    def test_unchecked(self):
        self.assertEqual(decide(ex(observed='待检查'))['status'],WAIT)
        self.assertEqual(decide(ex(precheck='待检查'))['status'],WAIT)
    def test_cycle_external(self):
        edges=parse_edges('A→B→A\nB→C→X')
        self.assertFalse(inspect_graph(edges,['X'])['blocked'])
        self.assertTrue(inspect_graph(edges+[('X','A')],['X'])['blocked'])
        self.assertTrue(inspect_graph(edges+[('D','D')],['X'])['blocked'])
    def test_deep_cycle(self):
        edges=[(str(i),str(i+1)) for i in range(3000)]
        self.assertFalse(inspect_graph(edges)['blocked'])
        self.assertTrue(inspect_graph(edges+[('3000','1')])['blocked'])
    def test_support_validity(self):
        a=ex(edges='A→A\nA→X',supports='X')
        h=dict(realm='实体界',until='2099-01-01',status=TRUE,t_exist=a['t_exist'])
        self.assertEqual(decide(a,{'X':h})['status'],TRUE)
        for change in (dict(realm='观测界'),dict(until='2000-01-01'),dict(t_exist='T2'),dict(status=FALSE)):
            self.assertNotEqual(decide(a,{'X':dict(h,**change)})['status'],TRUE)
    def test_king(self):
        b=analyze(KING,'2026')
        self.assertEqual([(x['data']['realm'],x['result']['status']) for x in b['items']],
                         [('实体界',FALSE),('实体界','不适用'),('象征界',TRUE)])
        self.assertRaises(ValueError,self.db.save_run,b)
        self.assertFalse(analyze(KING,'1720')['calibration'])
    def test_symbol(self):
        b=analyze('哈姆雷特是丹麦王子。','2026')
        self.assertEqual([x['result']['status'] for x in b['items']],[FALSE,TRUE])
    def test_privacy(self):
        for p in ('甲箱存在，并且我很疼。','我感到高兴。'):
            b=analyze(p,'2026')
            self.assertTrue(b['private'])
            self.assertRaises(ValueError,self.db.save_run,b)
        self.assertFalse(list(self.db.history()))
    def test_no_quotation(self):
        b=analyze(DEMO,'2026','测试','2026',RECORD,Fake('模型补充的不存在引文'))
        self.assertEqual(b['items'][0]['result']['status'],UNKNOWN)
    def test_not_found(self):
        for e in ['2026年未发现红球','2025年红球不在箱中','2026年可能有红球']:
            b=analyze('红球在箱中','2026','测试','2026',e,Fake(e,'反驳'))
            self.assertEqual(b['items'][0]['result']['status'],UNKNOWN)
    def test_wrong_object(self):
        e='2026年乙箱内有一个蓝色球。'
        b=analyze(DEMO,'2026','测试','2026',e,Fake(e))
        self.assertEqual(b['items'][0]['result']['status'],UNKNOWN)
    def test_versioning(self):
        db=self.db
        first=ex(note='测试',scope='A')
        rid,_=db.add(first)
        self.assertEqual(db.approve(rid,'人一','核对','K')['version'],1)
        self.assertRaises(ValueError,db.approve,rid,'人一','核对','K')
        newer,_=db.add(dict(first,exists='不存在'))
        self.assertEqual(db.approve(newer,'人二','核对','K')['version'],2)
        self.assertEqual(db.anchors()['K']['status'],FALSE)
        self.assertEqual(db.get(rid)['result']['status'],TRUE)
        self.assertRaises(sqlite3.IntegrityError,db.db.execute,'DELETE FROM anchors')
        with tempfile.TemporaryDirectory() as temp:
            dest=Path(temp)/'out'
            db.export(dest)
            self.assertEqual(len(list(dest.glob('*.jsonl'))),6)
            for name,expected in [('atoms',1),('claims',1),('reports',2),('anchors',2),('reviews',2),('runs',2)]:
                self.assertEqual(len([json.loads(x) for x in (dest/(name+'.jsonl')).read_text(encoding='utf8').splitlines()]),expected)
    def test_no_auto_promotion(self):
        b=analyze('电子存在。','2026')
        rid=self.db.save_run(b)[0]
        self.assertRaises(ValueError,self.db.approve,rid,'人一','核对','E')
        self.assertFalse(self.db.anchors())
    def test_repeat(self):
        p='乙箱内有一个蓝色球。'
        e='2026年乙箱内有一个蓝色球。'
        b=analyze(p,'2026','观测表','2026',e,Fake(e),confirmed=True)
        b['items'][0]['data']['until']='2099-12-31'
        rid=self.db.save_run(b)[0]
        self.db.approve(rid,'复核员','已查原件','B1')
        self.assertEqual(analyze(p,'2026',db=self.db)['items'][0]['result']['status'],TRUE)
        self.assertEqual(analyze(p,'2027',db=self.db)['items'][0]['result']['status'],UNKNOWN)
    def test_transaction(self):
        b=analyze('甲存在并且乙存在','2026')
        b['items'][1]['data']['actor']=''
        self.assertRaises(ValueError,self.db.save_run,b)
        self.assertFalse(list(self.db.history()))
if __name__=='__main__':unittest.main()
