"""只缓存可复核的公共资料，不缓存用户判词。"""
from __future__ import annotations
import gzip, hashlib, json, os, re, threading, time, uuid
from datetime import datetime, timezone, timedelta
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, urlopen
from dataclasses import dataclass
try:
    import requests
except ImportError:
    requests = None

CST = timezone(timedelta(hours=8))
ROOT = Path(__file__).resolve().parent
DATA = ROOT / '公开材料'
HOSTS = {'ourworldindata.org','scs.moa.gov.cn','www.wikidata.org','api.gbif.org','nyncj.baoji.gov.cn','www.mfa.gov.cn','www.moedict.tw','itunes.apple.com'}
UA = 'VE-Research/0.4 (public-record-checker)'
def stamp():
    return datetime.now(CST).isoformat(timespec='seconds')

def digest(data):
    return hashlib.sha256(data).hexdigest()

class Unavailable(Exception):
    pass

@dataclass(frozen=True)
class Source:
    url: str
    text: str
    fetched: str
    sha: str
    mode: str

    def trace(self):
        return dict(url=self.url, fetched=self.fetched, sha256=self.sha, mode=self.mode)

def retrieve(url):
    parsed=urlsplit(url)
    if parsed.scheme!='https' or parsed.netloc not in HOSTS:
        raise Unavailable('来源不在公开数据清单内')
    headers={'User-Agent':UA,'Accept':'application/json,text/csv,text/html,*/*'}
    if requests:
        with requests.get(url,headers=headers,timeout=(9,10),allow_redirects=False,stream=True) as res:
            if res.status_code!=200:
                raise Unavailable('来源返回 HTTP '+str(res.status_code))
            raw=bytearray()
            start=time.monotonic()
            for block in res.iter_content(65536):
                raw.extend(block)
                if len(raw)>9000000 or time.monotonic()-start>12:
                    raise Unavailable('暂时无法完整取得来源')
            return bytes(raw)
    with urlopen(Request(url,headers=headers),timeout=7) as res:
        if res.url!=url: raise Unavailable('来源地址发生变化')
        return res.read(9000001)

def verify(url,raw):
    if not raw or len(raw)>9000000:raise Unavailable('材料为空或超过大小限制')
    s=raw.decode('utf-8-sig')
    site=urlsplit(url).netloc
    if site=='www.mfa.gov.cn' and '主持例行记者会' not in s:
        raise Unavailable('未取得可复核的记者会记录')
    if site=='ourworldindata.org' and not s.startswith('Entity,Code,Year,'):
        raise Unavailable('未取得可核对的统计表')
    if site=='scs.moa.gov.cn' and '农产品批发价格200指数' not in s:
        raise Unavailable('未读到监测正文')
    if site=='nyncj.baoji.gov.cn' and '全市果品产销信息' not in s:
        raise Unavailable('暂未取得果品产销公报')
    if site in ('api.gbif.org','www.wikidata.org','www.moedict.tw','itunes.apple.com'):
        obj=json.loads(s)
        if not isinstance(obj,dict) or 'error' in obj:
            raise Unavailable('数据接口没有返回有效记录')
    return s

class Library:
    def __init__(self,folder=DATA,offline=False):
        self.folder=Path(folder)
        self.offline=offline
        self.locks=[threading.RLock() for _ in range(41)]

    def get(self,url,hours=24,refresh=False):
        key=digest(url.encode())
        with self.locks[int(key[:6],16)%len(self.locks)]:
            return self._read(url,key,hours,refresh)

    def _read(self,url,key,hours,refresh):
        path=self.folder/(key+'.json.gz')
        backup=None
        if path.is_file():
            try:
                with gzip.open(path,'rt',encoding='utf-8') as f: old=json.load(f)
                ago=(datetime.now(CST)-datetime.fromisoformat(old['fetched'])).total_seconds()/3600
                if old['url']==url and 0<=ago<=max(hours*6,24*7) and digest(old['text'].encode())==old['sha']:
                    backup=Source(**old,mode='上次取得的原件')
                    if ago<hours and not refresh:
                        return Source(**old,mode='本地原件')
            except (OSError,ValueError,KeyError,TypeError,EOFError):
                pass
        try:
            if self.offline: raise Unavailable('当前只读本地原件')
            text=verify(url,retrieve(url))
            obj=dict(url=url,text=text,fetched=stamp(),sha=digest(text.encode()))
            try:
                self.folder.mkdir(parents=True,exist_ok=True)
                tmp=self.folder/(key+'.'+uuid.uuid4().hex+'.tmp')
                with gzip.open(tmp,'wt',encoding='utf-8',compresslevel=5) as f:
                    json.dump(obj,f,ensure_ascii=False)
                os.replace(tmp,path)
            except OSError:
                return Source(**obj,mode='在线取得，未写入本地')
            return Source(**obj,mode='在线取得')
        except Exception as exc:
            if backup:return backup
            if isinstance(exc,Unavailable):raise
            raise Unavailable('网络不可用、超时或来源格式改变') from exc
