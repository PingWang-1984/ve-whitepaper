# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 P. Wang
"""本地桌面入口。"""
import os, sys, tkinter as tk
from tkinter import ttk, messagebox, filedialog, simpledialog
from datetime import datetime
from pathlib import Path
from queue import Queue, Empty
from threading import Thread
from store import Store
from analyze import analyze, classify, EXAMPLES, DEMO, RECORD, KING
from local_model import LocalModel
from rules import VERSION, OPTIONS, decide, now

INK='#132a39'
TEAL='#007366'
MUTED='#536776'
BG='#edf2f4'
FONT='Microsoft YaHei UI'

def format_report(batch):
    lines=[]
    if batch['private']:
        lines+=['仅即时显示  ·  全组不入库']
    if batch['calibration']:
        lines+=['校准案例  ·  不作为新事实']
    lines+=batch['warnings']
    if not batch['confirmed'] and not batch['calibration']:
        lines+=['依赖完整性尚未确认，不能转入真值库。']
    lines+=['原命题  '+batch['items'][0]['data']['claim']]
    for i,item in enumerate(batch['items'],1):
        a,r=item['data'],item['result']
        lines.extend(['',f"A{i}   {a['realm']}  /  {a['kind']}     {r['status']}",a['atom'],
                      '对象    '+a['target'],'理由    '+r['reason']])
        for key,label in [('evidence','依据'),('source','来源'),('phenomena','现象链'),('proof','推导链'),('summary','模型意见')]:
            if a[key]: lines.append(label+'    '+a[key])
        if r.get('trace'): lines.append('路径    '+' → '.join(r['trace']))
        for cycle in r.get('graph',{}).get('cycles',[]):
            lines.append('闭环    '+', '.join(cycle['nodes'])+'  ·  支点 '+str(cycle['support'] or '无'))
        lines.extend(['存在时间    '+a['t_exist']+'    观测时间    '+(a['t_observe'] or '未记录'),
                  '规则    '+r['provision']+'    ·    '+a['origin']])
    lines.extend(['','判定时间    '+batch['timestamp'],'规则版本    '+batch['items'][0]['result']['rule_version']])
    return '\n'.join(lines)

class App:
    def __init__(self,w,path):
        self.w=w
        w.title('VE  判定工作台  /  0.1')
        w.geometry(f'{min(w.winfo_screenwidth()-40,1240)}x{min(w.winfo_screenheight()-95,850)}')
        w.minsize(900,645)
        w.configure(bg=BG)
        self.db=Store(path)
        self.model=LocalModel()
        self.batch=None
        self.busy=False
        self.queue=Queue()
        self.entries={}
        self.ai=tk.BooleanVar(value=True)
        self.confirm=tk.BooleanVar(value=False)
        self.info=tk.StringVar(value='本地运行  ·  复核前均为候选判定')
        w.option_add('*Font',(FONT,10))
        style=ttk.Style()
        style.theme_use('clam')
        style.configure('TButton',font=(FONT,10),padding=(9,6),background='#e5efee',foreground=INK,borderwidth=0)
        style.map('TButton',background=[('active','#cee6e3')])
        style.configure('Go.TButton',background=TEAL,foreground='white',font=(FONT,11,'bold'))
        style.map('Go.TButton',background=[('active','#07584e'),('disabled','#9cadaa')])
        style.configure('TCheckbutton',background='white',foreground=INK)
        style.configure('TCombobox',padding=4)
        style.configure('TEntry',padding=5,fieldbackground='#fafcfc')
        bar=tk.Frame(w,bg=INK)
        bar.pack(fill='x')
        tk.Label(bar,text='VE   /   判定工作台',bg=INK,fg='white',font=(FONT,16,'bold')).pack(side='left',padx=20,pady=12)
        for name,cmd in [('导出数据',self.export),('判定历史与复核',self.history)]:
            ttk.Button(bar,text=name,command=cmd).pack(side='right',padx=(0,15))
        tk.Label(w,textvariable=self.info,bg=BG,fg=MUTED,anchor='w').pack(side='bottom',fill='x',padx=20,pady=7)
        area=tk.PanedWindow(w,orient='horizontal',bg=BG,bd=0,sashwidth=14)
        area.pack(fill='both',expand=True,padx=16,pady=(16,0))
        l=tk.Frame(area,bg='white',padx=16,pady=12)
        r=tk.Frame(area,bg='white',padx=18,pady=12)
        area.add(l,width=530,minsize=365)
        area.add(r,minsize=395)
        def label(f,text,big=False):
            tk.Label(f,text=text,bg='white',fg=INK if big else MUTED,font=(FONT,12 if big else 10,'bold' if big else 'normal')).pack(anchor='w',pady=(2,1))
        def row(parent):
            f=tk.Frame(parent,bg='white')
            f.pack(fill='x',pady=3)
            return f
        def field(parent,k,title):
            f=tk.Frame(parent,bg='white')
            f.pack(side='left',fill='x',expand=True,padx=(0,5))
            label(f,title)
            e=ttk.Entry(f,width=12)
            e.pack(fill='x')
            self.entries[k]=e
        label(l,'01   输入命题',True)
        f=row(l)
        c=ttk.Combobox(f,values=EXAMPLES,state='readonly')
        c.set('选择一个校准案例或演示')
        c.pack(side='left',fill='x',expand=True)
        c.bind('<<ComboboxSelected>>',lambda _:self.example(c.get()))
        ttk.Button(f,text='清空',command=lambda:self.example('')).pack(side='right',padx=(8,0))
        self.claim=tk.Text(l,height=2,bg='#f4f8f9',fg=INK,wrap='char',bd=0,padx=9,pady=6,font=(FONT,12),undo=True)
        self.claim.pack(fill='x',pady=(5,4))
        f=row(l)
        field(f,'t','存在时间 / 窗口')
        field(f,'observed','材料的观测时间')
        label(l,'02   检验材料',True)
        field(row(l),'source','来源编号、文献或记录位置')
        label(l,'原文摘录   ·   没有材料时可留空')
        self.evidence=tk.Text(l,height=3,wrap='char',bg='#f4f8f9',fg=INK,bd=0,padx=9,pady=7,undo=True)
        self.evidence.pack(fill='both',expand=True)
        field(row(l),'phenomenon','理论实体的现象链   ·   从材料中摘录')
        f=row(l)
        field(f,'deps','依赖路径  A→B→A')
        field(f,'supports','外部支点 EID')
        field(f,'until','有效至 YYYY-MM-DD')
        ttk.Checkbutton(l,text='使用本机 AI 分析新命题（首次加载较慢）',variable=self.ai).pack(anchor='w',pady=(6,0))
        ttk.Checkbutton(l,text='我已检查依赖，已填全或确认无依赖',variable=self.confirm).pack(anchor='w')
        self.go=ttk.Button(l,text='执行判定',style='Go.TButton',command=self.start)
        self.go.pack(fill='x',pady=(8,0))
        label(r,'03   判定报告',True)
        label(r,'分界域输出   /   不合并为总真值')
        f=row(r)
        self.savebutton=ttk.Button(f,text='追加至判定日志',command=self.save)
        self.savebutton.pack(side='right')
        self.correctbutton=ttk.Button(f,text='人工校正与复判',command=self.correct)
        self.correctbutton.pack(side='left')
        self.report=tk.Text(r,wrap='char',font=(FONT,10),bg='white',fg=INK,bd=0,pady=8,spacing3=5)
        scroll=ttk.Scrollbar(r,command=self.report.yview)
        scroll.pack(side='right',fill='y')
        self.report.config(yscrollcommand=scroll.set)
        self.report.pack(fill='both',expand=True)
        self.report.tag_config('head',font=(FONT,12,'bold'),foreground=TEAL,spacing1=8)
        self.report.tag_config('meta',foreground=MUTED)
        w.protocol('WM_DELETE_WINDOW',self.close)
        self.example(KING)
        self.show(analyze(KING,'2026'))
        w.bind('<Control-Return>',lambda _: self.start())

    def example(self,p):
        if self.busy:return
        self.confirm.set(False)
        self.claim.delete('1.0','end')
        self.claim.insert('end',p)
        self.evidence.delete('1.0','end')
        vals={'t':str(datetime.now().year)}
        if p in EXAMPLES:vals['t']='2026'
        if p==DEMO:
            self.evidence.insert('end',RECORD)
            vals.update(source='合成演示记录',observed='2026-12-15')
        for k,v in self.entries.items():
            v.delete(0,'end')
            v.insert(0,vals.get(k,''))
        self.show(None)

    def inputs(self):
        return dict(p=self.claim.get('1.0','end').strip(),evidence=self.evidence.get('1.0','end').strip(),
                    confirmed=self.confirm.get(),**{k:v.get().strip() for k,v in self.entries.items()})

    def show(self,batch):
        self.batch=batch
        self.saved_inputs=self.inputs()
        self.savebutton.config(state='normal' if batch and not batch['private'] and not batch['calibration'] else 'disabled')
        self.correctbutton.config(state='normal' if batch and not batch['calibration'] else 'disabled')
        self.report.config(state='normal')
        self.report.delete('1.0','end')
        if batch:
            for line in format_report(batch).splitlines():
                tag='head' if line.startswith('A') and ' / ' in line else 'meta' if line.startswith(('判定时间','规则','路径','存在时间','来源')) else 'normal'
                self.report.insert('end',line+'\n',tag)
        else:self.report.insert('end','输入命题和证据后，点击「执行判定」。')
        self.report.config(state='disabled')

    def start(self):
        if self.busy:return
        args=self.inputs()
        until=args.pop('until')
        from datetime import date
        try:
            if until and date.fromisoformat(until).isoformat()!=until: raise ValueError
        except ValueError:
            return messagebox.showerror('提示','有效期格式应为 YYYY-MM-DD，未知时留空。')
        self.busy=True
        self.go.config(state='disabled')
        self.show(None)
        self.info.set('正在分析  ·  本地 AI 可能需要数分钟。请勿重复提交。')
        model=self.model if self.ai.get() else None
        anchors=self.db.anchors()
        class Snapshot:
            def anchors(self):return anchors
        def work():
            try:
                batch=analyze(**args,model=model,db=Snapshot())
                for x in batch['items']:x['data']['until']=until
                self.queue.put(batch)
            except Exception as exc:self.queue.put(exc)
        Thread(target=work,daemon=True).start()
        self.w.after(150,self.poll)

    def poll(self):
        try:b=self.queue.get_nowait()
        except Empty:
            self.w.after(150,self.poll)
            return
        self.busy=False
        self.go.config(state='normal')
        if isinstance(b,Exception):
            self.info.set('请修正输入后重试。')
            return messagebox.showerror('无法判定',str(b))
        if self.inputs()!=self.saved_inputs:
            self.info.set('输入已更改，旧结果未保存。请重新判定。')
            return
        self.show(b)
        self.info.set('判定完成  ·  只在点击追加后保存，校准与私人体验不写入。')

    def save(self):
        if self.saved_inputs!=self.inputs():return messagebox.showwarning('提示','输入已变动，请重新判定。')
        try:
            ids=self.db.save_run(self.batch)
            self.info.set('已追加报告  '+', '.join('#'+str(i) for i in ids)+'   ·   尚未写入真值库')
            self.savebutton.config(state='disabled')
        except Exception as exc:messagebox.showerror('保存失败',str(exc))

    def correct(self):
        if self.saved_inputs!=self.inputs():return messagebox.showwarning('提示','输入已变动，请重新判定。')
        items=self.batch['items']
        i=1 if len(items)==1 else simpledialog.askinteger('选择断言','输入 A 后的编号',minvalue=1,maxvalue=len(items))
        if not i:return
        a=items[i-1]['data'].copy()
        pop=tk.Toplevel(self.w)
        pop.title('人工校正  /  A'+str(i))
        pop.transient(self.w)
        pop.grab_set()
        widgets={}
        labels=[('atom','原子断言'),('realm','界域'),('kind','实体类别'),('target','锚定对象'),
            ('definition','定义或关系角色'),('anchor','锚定'),('exists','存在检验'),('cause','未完成原因'),
            ('observed','观测'),('chain','合法理推导链'),('proof','推导路径'),('method','检验路径'),
            ('evidence','依据摘录'),('actor','校正人 / 代号')]
        for j,(key,title) in enumerate(labels):
            ttk.Label(pop,text=title).grid(row=j,column=0,padx=10,pady=3,sticky='w')
            if key in OPTIONS:
                e=ttk.Combobox(pop,values=OPTIONS[key],state='readonly')
                e.set(a[key])
            else:
                e=ttk.Entry(pop,width=52)
                e.insert(0,a[key] if key!='actor' else '')
            e.grid(row=j,column=1,sticky='ew',padx=10,pady=2)
            widgets[key]=e
        def apply():
            from analyze import lookup_key
            a.update({k:v.get().strip() for k,v in widgets.items()})
            if a['realm']!='观测界' and classify(a['atom'])=='体验实体':return messagebox.showwarning('提示','含私人体验的内容须选观测界。',parent=pop)
            if not a['actor']:return messagebox.showwarning('提示','请填写校正人代号',parent=pop)
            a.update(origin='人工复判',scope=lookup_key(a['atom']),summary='',owner='非亲历者')
            if a['realm']=='观测界':
                a['owner']='亲历者本人' if messagebox.askyesno('观测界','你是该体验的亲历者吗？',parent=pop) else '非亲历者'
            if a['realm']=='观测界' and a['owner']=='亲历者本人':
                answer=messagebox.askyesnocancel('亲历确认','在所填时间内，你确实体验到了这一感受吗？\n是 = 确认，否 = 明确否认，取消 = 无法确认。',parent=pop)
                a.update(kind='体验实体',source='亲历者自述',method='本人即时确认',evidence='亲历者确认结果',
                        t_observe=a['t_observe'] or now(),anchor='已锚定',observed='已完成',cause='亲历者未能确认。' if answer is None else '',
                        exists='无法检验' if answer is None else '存在' if answer else '不存在')
            try:r=decide(a,self.db.anchors())
            except Exception as exc:return messagebox.showerror('复判失败',str(exc),parent=pop)
            items[i-1]=dict(data=a,result=r)
            self.batch['timestamp']=r['t_judge']
            self.batch['private'] |= a['realm']=='观测界' or classify(a['evidence'])=='体验实体'
            self.show(self.batch)
            pop.destroy()
        ttk.Button(pop,text='重新判定所选断言',command=apply,style='Go.TButton').grid(row=len(labels),columnspan=2,pady=10)

    def history(self):
        win=tk.Toplevel(self.w)
        win.title('判定历史  /  仅保存的非私密记录')
        win.geometry('980x640')
        grid=ttk.Treeview(win,columns=('id','realm','atom','status','eid'),show='headings',height=9)
        for k,n,width in zip(grid['columns'],('编号','界域','原子断言','结果','锚定版本'),(60,90,400,165,125)):
            grid.heading(k,text=n)
            grid.column(k,width=width)
        grid.pack(fill='x',padx=12,pady=12)
        btn=ttk.Button(win,text='核对原始材料后，追加锚定版本',style='Go.TButton')
        btn.pack(side='bottom',pady=8)
        detail=tk.Text(win,wrap='char',font=(FONT,10),padx=10,pady=8,spacing3=4)
        detail.pack(fill='both',expand=True,padx=12)
        def refresh():
            grid.delete(*grid.get_children())
            for x in self.db.history():
                a=x['data']
                grid.insert('','end',iid=str(x['id']),values=(x['id'],a['realm'],a['atom'],x['result']['status'],
                            f"{x['eid']} v{x['version']}" if x['eid'] else '未入库'))
        def detail_view(*_):
            if not grid.selection():return
            x=self.db.get(int(grid.selection()[0]))
            txt=format_report(dict(items=[x],private=False,confirmed=True,calibration=False,warnings=[],
                                   timestamp=x['result']['t_judge']))
            a=x['data']
            detail.config(state='normal')
            detail.delete('1.0','end')
            detail.insert('end',txt+'\n有效至    '+(a['until'] or '未设置')+'\n'+a['note']+'\n材料全文\n'+a['raw_evidence'])
            detail.config(state='disabled')
        def approve():
            if not grid.selection():return
            rid=int(grid.selection()[0])
            ask=lambda s:simpledialog.askstring('复核 #'+str(rid),s,parent=win)
            eid=ask('请核对主体、方向、时间和原文。输入实体或关系 EID，同一对象复用同一编号。')
            if not eid:return
            actor=ask('复核人代号')
            if not actor:return
            note=ask('复核依据与结论。确认后追加版本，不覆盖原记录。')
            if not note:return
            try:
                record=self.db.approve(rid,actor,note,eid)
                refresh()
                self.info.set(f"已复核  {eid}  v{record['version']}")
            except Exception as exc:messagebox.showerror('未写入',str(exc),parent=win)
        btn.config(command=approve)
        grid.bind('<<TreeviewSelect>>',detail_view)
        refresh()
        if grid.get_children():grid.selection_set(grid.get_children()[0])

    def export(self):
        folder=filedialog.askdirectory(title='选择导出目录')
        if folder:
            path=Path(folder)/datetime.now().strftime('VE-%Y%m%d-%H%M%S-%f')
            try:
                self.db.export(path)
                messagebox.showinfo('已导出','六份 JSONL 数据文件已保存至\n'+str(path))
            except Exception as exc:messagebox.showerror('导出失败',str(exc))

    def close(self):
        self.model.close()
        self.db.close()
        self.w.destroy()

def main():
    root=tk.Tk()
    try:
        folder=Path.home()/'Documents'/'ChatGPT'/'ve'/'VE-Data'
        folder.mkdir(parents=True,exist_ok=True)
        app=App(root,folder/'ve.sqlite3')
        root.mainloop()
    except Exception as exc:
        messagebox.showerror('VE 启动失败',str(exc))
        raise
if __name__=='__main__':
    main()
