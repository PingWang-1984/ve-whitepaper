# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 P. Wang
"""本地 SQLite 追加式判定日志和分离的锚定记录。"""
import json
import sqlite3
from pathlib import Path
from rules import clean, decide, now, TRUE, FALSE


def pack(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(',', ':'))


class Store:
    def __init__(self, path):
        self.db = sqlite3.connect(path, isolation_level=None, timeout=5)
        self.db.row_factory = sqlite3.Row
        self.db.executescript("""
        PRAGMA foreign_keys=ON;
        CREATE TABLE IF NOT EXISTS claims(
          id INTEGER PRIMARY KEY, text TEXT NOT NULL UNIQUE);
        CREATE TABLE IF NOT EXISTS atoms(
          id INTEGER PRIMARY KEY, claim INTEGER NOT NULL REFERENCES claims(id),
          text TEXT NOT NULL,realm TEXT NOT NULL,UNIQUE(claim,text,realm));
        CREATE TABLE IF NOT EXISTS runs(
          id INTEGER PRIMARY KEY,claim INTEGER NOT NULL REFERENCES claims(id),
          at TEXT NOT NULL, confirmed INTEGER NOT NULL, calibration INTEGER NOT NULL,
          warnings TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS reports(
          id INTEGER PRIMARY KEY, run INTEGER NOT NULL REFERENCES runs(id),
          atom INTEGER NOT NULL REFERENCES atoms(id),data TEXT NOT NULL, result TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS review(
          id INTEGER PRIMARY KEY, report INTEGER NOT NULL REFERENCES reports(id),
          actor TEXT NOT NULL, note TEXT NOT NULL, at TEXT NOT NULL,
          UNIQUE(report));
        CREATE TABLE IF NOT EXISTS anchors(
          eid TEXT NOT NULL, version INTEGER NOT NULL, report INTEGER UNIQUE NOT NULL
            REFERENCES reports(id), record TEXT NOT NULL, PRIMARY KEY(eid,version));
        """)
        for table in ('claims','atoms','runs','reports','review','anchors'):
            for op in ('UPDATE','DELETE'):
                self.db.execute(f"""CREATE TRIGGER IF NOT EXISTS no_{op}_{table}
                  BEFORE {op} ON {table} BEGIN SELECT RAISE(ABORT,'append only'); END""")

    def anchors(self):
        q = """SELECT record FROM anchors JOIN
            (SELECT eid,MAX(version) version FROM anchors GROUP BY eid)
            USING(eid,version)"""
        return {a['eid']: a for a in (json.loads(r[0]) for r in self.db.execute(q))}

    def save_run(self, batch):
        items = batch['items']
        if not items or batch['private'] or any(x['data']['realm']=='观测界' for x in items):
            raise ValueError('观测界与含私人体验的混合命题仅即时显示，整组不存。')
        if batch['calibration']:
            raise ValueError('校准判例不写入正式数据。')
        self.db.execute('BEGIN IMMEDIATE')
        try:
            p = items[0]['data']['claim']
            self.db.execute('INSERT OR IGNORE INTO claims(text) VALUES(?)',(p,))
            cid = self.db.execute('SELECT id FROM claims WHERE text=?',(p,)).fetchone()[0]
            run = self.db.execute('INSERT INTO runs(claim,at,confirmed,calibration,warnings) VALUES(?,?,?,?,?)',
                 (cid,batch['timestamp'],int(batch['confirmed']),int(batch['calibration']),pack(batch['warnings']))).lastrowid
            ids=[]
            for x in items:
                a=clean(x['data'])
                if not a['actor'] or a['claim']!=p:
                    raise ValueError('缺少判定人，或同批原命题不一致。')
                key=(cid,a['atom'],a['realm'])
                self.db.execute('INSERT OR IGNORE INTO atoms(claim,text,realm) VALUES(?,?,?)',key)
                aid=self.db.execute('SELECT id FROM atoms WHERE claim=? AND text=? AND realm=?',key).fetchone()[0]
                ids.append(self.db.execute('INSERT INTO reports(run,atom,data,result) VALUES(?,?,?,?)',
                     (run,aid,pack(a),pack(x['result']))).lastrowid)
            self.db.commit()
            return ids
        except Exception:
            self.db.rollback()
            raise

    def add(self, raw):
        a=clean(raw)
        r=decide(a,self.anchors())
        ids=self.save_run(dict(items=[dict(data=a,result=r)],timestamp=r['t_judge'],
                 confirmed=a['precheck']=='已核对依赖图',calibration=False,private=False,warnings=[]))
        return ids[0],r

    def get(self, rid):
        r = self.db.execute('SELECT * FROM reports WHERE id=?', (rid,)).fetchone()
        if not r:
            raise ValueError('报告编号不存在')
        return dict(id=rid, data=json.loads(r['data']), result=json.loads(r['result']))

    def approve(self, rid, actor, note, eid):
        """仅人工确认的真、假记录可转为锚定版本。假只作历史，不作外部支点。"""
        actor, note, eid = actor.strip(), note.strip(), eid.strip()
        if not all((actor,note,eid)) or any(c in eid for c in ('\n','→','->')):
            raise ValueError('请填写有效的 EID、复核人和复核说明。')
        self.db.execute('BEGIN IMMEDIATE')
        try:
            item = self.get(rid)
            a, r = item['data'], item['result']
            t = now()
            run = self.db.execute('SELECT confirmed,calibration FROM runs JOIN reports ON runs.id=reports.run WHERE reports.id=?',(rid,)).fetchone()
            if not run['confirmed'] or run['calibration'] or a['origin'] in ('原稿校准','架构者校准') or '合成测试' in a['note']:
                raise ValueError('校准材料或未确认依赖结构的报告不能作为锚定依据。')
            if r['status'] not in (TRUE, FALSE) or a['realm'] == '观测界':
                raise ValueError('仅实体界和象征界已判真或假的报告可提交锚定。')
            if a['kind']=='理论实体' and not a['phenomena']:
                raise ValueError('缺少现象链。')
            if not a['until'] or a['until'] < t[:10]:
                raise ValueError('未填有效期或已过期，请重新提交带有效期的判定。')
            if self.db.execute('SELECT 1 FROM review WHERE report=?',(rid,)).fetchone():
                raise ValueError('该报告已经复核，如需更改请追加新判定。')
            anchors = self.anchors()
            if eid in r['references']:
                raise ValueError('不能将外部支点本身作为本条记录的 EID。')
            if a['origin'].startswith('已复核记录'):
                raise ValueError('只读复用的结果不可再次入库，请提供新材料重新检验。')
            if decide(a, anchors, t)['references'] != r['references']:
                raise ValueError('预检依据发生变化，请重新判定。')
            stack = list(r['references'])
            visited = set()
            while stack:
                node = stack.pop()
                if node == eid:
                    raise ValueError('外部支点间接依赖当前 EID，禁止循环写入。')
                if node not in visited:
                    visited.add(node)
                    stack.extend(anchors.get(node,{}).get('support_ids',[]))
            old = anchors.get(eid)
            keys = ('target','kind','realm')
            if old and any(old[k] != a[k] for k in keys):
                raise ValueError('该 EID 已指向其他对象、类型或界域，请核对。')
            if old and old['report'] >= rid:
                raise ValueError('已有更新的判定入库，请重新复核并追加新判定。')
            version = old['version'] + 1 if old else 1
            record = {k:a[k] for k in (*keys,'definition','t_exist','t_observe','source',
                                        'method','evidence','until','exists','proof','phenomena','scope')}
            record.update(eid=eid, version=version, report=rid, t_judge=r['t_judge'],
                          rule_version=r['rule_version'], status=r['status'],
                          reviewer=actor, reviewed_at=t, support_ids=list(r['references']))
            self.db.execute('INSERT INTO review(report,actor,note,at) VALUES(?,?,?,?)',
                            (rid,actor,note,t))
            self.db.execute('INSERT INTO anchors VALUES(?,?,?,?)',(eid,version,rid,pack(record)))
            self.db.commit()
            return record
        except Exception:
            self.db.rollback()
            raise

    def history(self):
        for r in self.db.execute("""SELECT r.*,a.eid,a.version FROM reports r
                LEFT JOIN anchors a ON r.id=a.report ORDER BY r.id DESC"""):
            yield dict(id=r['id'],run=r['run'],atom_id=r['atom'], data=json.loads(r['data']), result=json.loads(r['result']),
                       eid=r['eid'], version=r['version'])

    def export(self, folder):
        path = Path(folder)
        path.mkdir(parents=True,exist_ok=False)
        self.db.execute('BEGIN')
        try:
            streams = {
                'claims.jsonl': (dict(row) for row in self.db.execute('SELECT * FROM claims ORDER BY id')),
                'atoms.jsonl': (dict(row) for row in self.db.execute('SELECT * FROM atoms ORDER BY id')),
                'runs.jsonl': (dict(row) for row in self.db.execute('SELECT * FROM runs ORDER BY id')),
                'reports.jsonl': self.history(),
                'reviews.jsonl': (dict(row) for row in self.db.execute('SELECT * FROM review ORDER BY id')),
                'anchors.jsonl': (json.loads(row[0]) for row in self.db.execute(
                    'SELECT record FROM anchors ORDER BY eid,version')),
            }
            for name, rows in streams.items():
                with (path / name).open('x', encoding='utf8') as f:
                    for row in rows:
                        f.write(pack(row)+'\n')
        finally:
            self.db.rollback()

    def close(self):
        self.db.close()
