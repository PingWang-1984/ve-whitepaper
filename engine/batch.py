# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 P. Wang
"""JSONL 批量分析。默认规则模式，--ai 启用本地模型。不会自动复核入库。"""
import argparse, sys, json
from datetime import datetime
from pathlib import Path
from analyze import analyze
from local_model import LocalModel
from store import Store, pack

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('source',type=Path)
    ap.add_argument('output',type=Path)
    ap.add_argument('--ai',action='store_true')
    ap.add_argument('--log',action='store_true',help='将非校准、非观测界结果追加到本机日志')
    args=ap.parse_args()
    folder=Path.home()/'Documents'/'ChatGPT'/'ve'/'VE-Data'
    if args.log:folder.mkdir(parents=True,exist_ok=True)
    db=Store(folder/'ve.sqlite3') if args.log else None
    model=LocalModel() if args.ai else None
    failed=skipped=written=0
    try:
        with args.source.open(encoding='utf-8-sig') as fin,args.output.open('x',encoding='utf8') as fout:
            for n,line in enumerate(fin,1):
                if not line.strip():continue
                try:
                    a=json.loads(line)
                    if not isinstance(a,dict) or set(a)-set(('p','t','source','observed','evidence','phenomenon','deps','supports','confirmed','until')):
                        raise ValueError('字段错误')
                    if not isinstance(a.get('confirmed',False),bool):raise ValueError('confirmed 须为布尔值')
                    if any(not isinstance(v,str) for k,v in a.items() if k!='confirmed'):raise ValueError('文本字段错误')
                    until=a.pop('until','')
                    b=analyze(**a,model=model,db=db)
                    if b['private']:
                        skipped+=1
                        print(f'第 {n} 行为私密内容，已跳过。',file=sys.stderr)
                        continue
                    if until and datetime.strptime(until,'%Y-%m-%d').date().isoformat()!=until:
                        raise ValueError('有效期应为 YYYY-MM-DD')
                    for x in b['items']:x['data']['until']=until
                    if db and not b['calibration']:b['ids']=db.save_run(b)
                    b['line']=n
                    fout.write(pack(b)+'\n')
                    fout.flush()
                    written+=1
                except Exception as exc:
                    failed+=1
                    print(f'第 {n} 行失败，类型 {type(exc).__name__}',file=sys.stderr)
    finally:
        if model:model.close()
        if db:db.close()
    print(f'写入 {written} 组，私密跳过 {skipped} 组，失败 {failed} 组。')
    return int(bool(failed))
if __name__=='__main__':sys.exit(main())
