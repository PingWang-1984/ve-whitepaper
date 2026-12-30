import tempfile
from pathlib import Path
from datetime import date
from decimal import Decimal
from unittest import TestCase
from unittest.mock import patch
from language import parse, Unsupported
from engine import judge, evaluate, Observation, harvest, annual, matches_record
from sources import Library, Source, Unavailable, stamp, digest

DAY=date(2026,12,17)
BASE='苹果这种水果在地球存在。'
ROW='Entity,Code,Year,Apples - Production (tonnes)\n'
INDEX='<a href="./202612/t20261201_200.html" title="2026年11月全市果品产销信息">'
SALES='2026年11月全市果品产销信息。2026年果季，预计产量100万吨。苹果现收现销1.35万吨，占总产量的56%。入库1.12万吨。'

class Fake:
    """仿真数据不写入原件库。"""
    def __init__(self,table=ROW,body=SALES):
        self.table=table
        self.body=body
    def get(self,url,hours,refresh=False):
        if 'nyncj' in url: text=INDEX if url.endswith('index.html') else self.body
        elif url.endswith('.csv'):text=self.table
        else:raise Unavailable('离线')
        return Source(url,text,stamp(),digest(text.encode()),'仿真材料')

class Auto(TestCase):
    def test_sentence(self):
        for s in [BASE,'在地球上存在苹果这种水果吗？','苹果存在于地球上','苹果这种水果在地球存在吗','地球上有没有苹果？']:
            q=parse(s,DAY)
            self.assertEqual((q.item,q.area,q.negative),('苹果','地球',False))
    def test_paraphrases(self):
        for s in ['苹果这种水果在地球上是存在的。','2026年的地球上有苹果吗','苹果是地球上存在的一种水果','苹果这种水果在地球上真实存在吗','地球上有苹果这种水果吗？']:
            q=parse(s,DAY)
            self.assertEqual((q.item,q.area,q.negative),('苹果','地球',False),s)
    def test_negative(self):
        for s in ['地球上没有苹果','地球上不存在苹果这种水果','苹果这种水果并不存在于地球上']:
            self.assertTrue(parse(s,DAY).negative)
    def test_historical_negative_paraphrases(self):
        for claim in ('日本从未有苹果这种水果','日本从未有过苹果这种水果','日本从未存在苹果这种水果'):
            with self.subTest(claim=claim):
                q=parse(claim,DAY)
                self.assertEqual((q.item,q.area,q.start,q.end,q.negative),
                                 ('苹果','日本',date.min,DAY,True))
                logs,_=annual(q,Fake(ROW+'Japan,JPN,2023,1234\n').get)
                self.assertEqual(evaluate(q,logs)[0],'假')
        for claim in ('日本曾经有苹果这种水果','日本有史以来有苹果这种水果'):
            with self.subTest(claim=claim):
                q=parse(claim,DAY)
                self.assertEqual((q.start,q.end,q.negative),(date.min,DAY,False))
    def test_historical_nested_negation_unsupported(self):
        for claim in ('日本从未没有苹果','日本从未不存在苹果','日本从未没有过苹果'):
            with self.subTest(claim=claim):
                with self.assertRaises(Unsupported):
                    parse(claim,DAY)
    def test_year_window(self):
        q=parse(BASE,DAY)
        self.assertEqual((q.start,q.end),(date(2024,1,1),DAY))
        q=parse('去年中国有苹果吗',DAY)
        self.assertEqual((q.start,q.end),(date(2025,1,1),date(2025,12,31)))
        self.assertEqual(parse('今天中国有苹果吗',DAY).start,DAY)
    def test_no_scope_leak(self):
        for claim in ['此刻地球上有苹果','苹果在火星存在','我家里有苹果','苹果这种动物存在','苹果公司在地球存在','明年此刻有苹果吗','2028年地球有苹果','2026年2月30日中国有苹果']:
            with self.assertRaises(Unsupported,msg=claim):parse(claim,DAY)
    def test_zero_inventory_not_false(self):
        q=parse(BASE,DAY)
        logs,_=annual(q,Fake(ROW+'World,OWID_WRL,2024,0\n').get)
        self.assertEqual(evaluate(q,logs)[:2],(None,'存在检验未完成'))
    def test_missing_and_wrong_time(self):
        q=parse(BASE,DAY)
        for rows in ['', 'World,OWID_WRL,1980,99\n','World,OWID_WRL,2024,-50\n','World,OWID_WRL,2024,NaN\n']:
            self.assertFalse(annual(q,Fake(ROW+rows).get)[0])
    def test_no_global_to_country(self):
        q=parse('美国有苹果吗',DAY)
        self.assertFalse(annual(q,Fake(ROW+'World,OWID_WRL,2024,80\n').get)[0])
        self.assertFalse(harvest(q,Fake().get)[0])
    def test_no_country_to_other_country(self):
        o=harvest(parse(BASE,DAY),Fake().get)[0]
        self.assertEqual(evaluate(parse('印度有苹果吗',DAY),o)[0],None)
    def test_reject_prediction(self):
        q=parse(BASE,DAY)
        self.assertFalse(harvest(q,Fake(body=SALES.replace('苹果现收现销','苹果预计现收现销')).get)[0])
        self.assertFalse(harvest(q,Fake(body=SALES.replace('1.35','0')).get)[0])
    def test_positive_actual_sales(self):
        paths=harvest(parse(BASE,DAY),Fake().get)[0]
        self.assertEqual(evaluate(parse(BASE,DAY),paths)[0],'真')
        self.assertEqual(evaluate(parse('地球上没有苹果',DAY),paths)[0],'假')
        self.assertEqual(evaluate(parse('今天有苹果吗',DAY),paths)[0],None)
    def test_withdrawal_without_old_verdict(self):
        lib=Fake()
        before=judge('2026年地球上有苹果吗',library=lib)
        lib.body=''
        after=judge('2026年地球上有苹果吗',library=lib)
        if date.today()>=date(2026,11,30):
            self.assertEqual(before['verdict'],'真')
        self.assertIsNone(after['verdict'])
        self.assertEqual(after['state'], '存在检验未完成')
    def test_header_unit(self):
        with self.assertRaises(Unavailable):
            annual(parse(BASE,DAY),Fake(ROW.replace('tonnes','kg')).get)
    def test_threshold_conflict(self):
        q=parse('2024年中国苹果产量超过5000万吨',DAY)
        rows,_=annual(q,Fake(ROW+'China,CHN,2024,50000001\nChina,CHN,2024,50000000\n').get)
        v,state,proofs,*_=evaluate(q,rows)
        self.assertIsNone(v);self.assertEqual(state,'分列')
        self.assertEqual([p['verdict'] for p in proofs],['真','假'])
    def test_offline_empty(self):
        with tempfile.TemporaryDirectory() as folder:
            report=judge(BASE,library=Library(folder,offline=True))
            self.assertIsNone(report['verdict'])
            self.assertEqual(report['reason_code'], 'EXISTENCE_OPEN')
    def test_digest_mismatch(self):
        with tempfile.TemporaryDirectory() as folder:
            lib=Library(folder)
            with patch('sources.retrieve',return_value=(ROW+'World,OWID_WRL,2024,44\n').encode()):
                key='https://ourworldindata.org/grapher/apple-production.csv'
                lib.get(key)
            path=next(Path(folder).glob('*.gz'));path.write_bytes(b'bad source')
            with self.assertRaises(Unavailable):Library(folder,offline=True).get(key)
    def test_price_only(self):
        q=parse(BASE,DAY)
        price=Observation(q.item,'中国',DAY,DAY,'市场监测','test','url','test','line',[{}])
        v,_,proofs,hints,_=evaluate(q,[price])
        self.assertIsNone(v);self.assertFalse(proofs);self.assertTrue(hints)
    def test_exact_species(self):
        q=parse('中国有大熊猫吗',DAY)
        r=dict(occurrenceStatus='DETECTED',basisOfRecord='HUMAN_OBSERVATION',species='Ailuropoda melanoleuca',
               speciesKey=111,countryCode='CN',kingdom='Animalia',key=555)
        ok=lambda x:matches_record(x,q,'111','Ailuropoda melanoleuca')
        self.assertTrue(ok(r))
        for change in [dict(occurrenceStatus='ABSENT'),dict(speciesKey=333),dict(countryCode='CA'),dict(issues=['TAXON_MATCH_HIGHERRANK']),dict(basisOfRecord='FOSSIL_SPECIMEN'),dict(individualCount=0)]:
            self.assertFalse(ok(dict(r,**change)))
