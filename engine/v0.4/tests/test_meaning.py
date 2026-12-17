import unittest,json
from datetime import datetime
from urllib.parse import unquote
from unittest.mock import patch
from sources import Source,Unavailable,CST
from engine import judge
from reasoning import E,S,O,EXT

WORDS={'死亡':'喪失生命。','歌曲':'結合詩歌和樂曲，供人歌唱的作品。','人類':'人的總稱。',
       '滅絕':'消滅乾淨、毀滅斷絕。','太陽':'恆星之一。','恆星':'本身能發出光和熱的星體。',
       '時間':'泛指時刻的長短。','河流':'河水的流道。'}
TIME=datetime(2026,12,17,9,0,tzinfo=CST)

class Fixture:
    """合成资料，不写入正式原件目录。"""
    def __init__(self):
        self.urls=[]
        self.rows=[{'trackName':'死亡','kind':'song','artistName':'测试歌手','trackId':1,'trackViewUrl':'https://music.apple.com/tw/album/example'}]
        self.date='2026-12-16'
        self.press=True
        self.words=WORDS.copy()
    def get(self,url,hours,refresh=False):
        self.urls.append(url)
        if 'moedict.tw' in url:
            k=unquote(url.rsplit('/',1)[1])
            if k not in self.words:raise Unavailable()
            s=json.dumps({'title':k,'heteronyms':[{'definitions':[{'def':self.words[k]}]}]})
        elif 'itunes.apple.com' in url:s=json.dumps({'results':self.rows})
        elif 'mfa.gov.cn' in url and self.press:
            t='2026年12月16日外交部发言人甲主持例行记者会'
            s=(f'<a href="./202612/t20261216_17.shtml">{t}</a>' if not url.endswith('shtml') else
               f'<h1>{t}</h1><p class="time"><span>{self.date} 18:12</span></p>记者：请问实际情况？甲：公开活动。')
        else:raise Unavailable()
        return Source(url,s,'2026-12-17T08:00:00+08:00','fixture','fixture')

class Meaning(unittest.TestCase):
    def setUp(self):self.lib=Fixture()
    def check(self,s):return judge(s,library=self.lib,now=TIME)
    def test_subject_relation_object(self):
        r=self.check('死亡是歌曲')
        self.assertEqual([x['text'] for x in r['frame']],['死亡','是','歌曲'])
        self.assertEqual([t['type'] for t in r['terms']],['生命事件','作品'])
        self.assertEqual([a['verdict'] for a in r['atoms']],['假','真',None])
        self.assertIsNone(r['verdict'])
        self.assertEqual(r['atoms'][0]['requires'],['D1','D2'])
        self.assertTrue(all(a['support'] and a['refute'] for a in r['atoms']))
    def test_no_song_result(self):
        self.lib.rows[0]['trackName']='死亡之舞'
        r=self.check('死亡是歌曲')
        self.assertEqual([a['verdict'] for a in r['atoms']],['假','不可判定',None])
    def test_empty_dictionary(self):
        self.lib.words.clear()
        r=self.check('死亡是歌曲')
        self.assertIsNone(r['atoms'][0]['verdict'])
        self.assertEqual(r['atoms'][1]['verdict'],'真')
    def test_replace_definition(self):
        self.lib.words['死亡']='歌曲之一。'
        self.assertEqual(self.check('死亡是歌曲')['atoms'][0]['verdict'],'真')
    def test_inverted(self):
        self.assertEqual(self.check('歌曲是死亡')['atoms'][0]['verdict'],'假')
        self.assertFalse(any('itunes' in u for u in self.lib.urls))
    def test_negation(self):
        self.assertEqual([a['verdict'] for a in self.check('死亡不是歌曲')['atoms']],['真','假'])
    def test_title_not_concept(self):
        r=self.check('《死亡》是一首歌')
        self.assertEqual(r['verdict'],'真');self.assertEqual(len(r['atoms']),1)
        self.assertFalse(any('moedict' in u for u in self.lib.urls))
    def test_question_forms(self):
        for text in ['死亡如何是歌曲？','死亡是歌曲如何成立，如何不成立？','死亡怎么会是一首歌']:
            self.assertEqual([t['term'] for t in self.check(text)['terms']],['死亡','歌曲'])
        self.assertEqual(len(self.check('死亡是什么，歌曲又是什么？')['terms']),2)
        self.assertEqual(self.check('什么是死亡')['terms'][0]['term'],'死亡')
    def test_generalization(self):
        self.assertEqual(self.check('时间是一条河流')['atoms'][0]['verdict'],'假')
        self.assertEqual(self.check('太阳是恒星')['atoms'][0]['verdict'],'真')
        self.assertIsNone(self.check('死亡像一首歌')['atoms'][0]['verdict'])
    def test_disjoint_time(self):
        r=self.check('人类在2026年灭绝了')
        self.assertEqual([x['verdict'] for x in r['atoms']],['真','假','不可判定'])
        self.assertEqual(r['state'],'分时核验');self.assertIsNone(r['verdict'])
        self.assertEqual(self.check('2025年人类灭绝了')['verdict'],'假')
    def test_tense(self):
        self.assertEqual(self.check('人类会在2026年灭绝')['state'],'目标时段未结束')
        self.assertEqual(self.check('人类在2028年灭绝了')['state'],'目标时段未到')
    def test_withdraw_activity(self):
        self.lib.press=False
        self.assertEqual(self.check('人类在2026年灭绝了')['state'],'证据不足')
    def test_future_publication(self):
        self.lib.date='2026-12-18'
        self.assertFalse(self.check('人类在2026年灭绝了')['proofs'])
    def test_observer(self):
        for s in ['我梦见人类在2026年灭绝了','我感到疼痛','我觉得死亡是歌曲']:
            r=self.check(s)
            self.assertTrue(r['private']);self.assertEqual(r['atoms'][0]['domain'],O)
            self.assertEqual(r['atoms'][0]['status'],'无权判定')
        self.assertFalse(self.lib.urls)
    def test_nested(self):
        r=self.check('小说里人类在2026年灭绝了')
        self.assertEqual([a['domain'] for a in r['atoms']],[S])
        self.assertEqual([a['domain'] for a in self.check('甲说“我很痛”')['atoms']],[E,O])
        self.assertFalse(self.lib.urls)
    def test_multiple_domains(self):
        r=self.check('我很生气，所以他侮辱了我')
        self.assertEqual([x['domain'] for x in r['atoms']],[O,E,S])
        self.assertFalse(self.lib.urls)
    def test_unrecognized_is_not_undecidable(self):
        r=self.check('苍穹之下 随风而起')
        self.assertIsNone(r['verdict']);self.assertEqual(r['state'],'拆分未完成')
    def test_model_cannot_adjudicate(self):
        with patch('semantics.reader.analyze',return_value=[dict(原片段='云会移动',主体='云',关系='移动',客体='',界域=E)]):
            r=judge('云会移动',library=self.lib,model=True)
        self.assertEqual(r['state'],'待复核');self.assertIsNone(r['verdict'])
        self.assertIsNone(r['atoms'][0]['verdict'])
    def test_symbolic(self):
        self.assertEqual(self.check('2+2=4')['verdict'],'真')
        self.assertEqual(self.check('1/3=1/2')['verdict'],'假')
        self.assertIsNone(self.check('2/0=3')['verdict'])
        self.assertEqual(self.check('设定甲是乙，那么甲不是乙')['verdict'],'假')
    def test_definition_scope(self):
        self.assertEqual(self.check('设定甲是乙，那么甲是乙')['verdict'],'真')
        self.assertEqual(self.check('设定圆点是记号，那么圆点不是记号')['verdict'],'假')
        self.assertEqual(self.check('设定甲是乙，那么甲不是丙')['verdict'],'不可判定')
        self.assertFalse(self.lib.urls)
