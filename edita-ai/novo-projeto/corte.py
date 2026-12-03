import json,sys
ws=json.load(open('palavras.json'))
sil=[tuple(map(float,l.split())) for l in open('silencios.txt') if l.strip()]
cortar=set()
for a,b in json.load(open('cortes_palavras.json')): cortar|=set(range(a,b+1))
keep=[i for i in range(len(ws)) if i not in cortar]
runs=[];cur=[keep[0]]
for i in keep[1:]:
    if i==cur[-1]+1: cur.append(i)
    else: runs.append(cur);cur=[i]
runs.append(cur)
iv=[]
for r in runs:
    a=ws[r[0]]['s']-0.06; b=ws[r[-1]]['e']+0.10
    if r[0]>0: a=max(a,ws[r[0]-1]['e'])
    if r[-1]+1<len(ws): b=min(b,ws[r[-1]+1]['s'])
    # se a borda cai num silencio, encosta no silencio
    for s0,s1 in sil:
        if s0<=b<=s1: b=min(b,s0+0.10)
        if s0<=a<=s1: a=max(a,s1-0.06)
    iv.append([max(0,a),b])
out=[]
for a,b in iv:
    pcs=[[a,b]]
    for s0,s1 in sil:
        x0,x1=s0+0.10,s1-0.06
        if x1-x0<=0.02: continue
        new=[]
        for p,q in pcs:
            if x1<=p or x0>=q: new.append([p,q])
            else:
                if x0>p: new.append([p,x0])
                if x1<q: new.append([x1,q])
        pcs=new
    out+= [p for p in pcs if p[1]-p[0]>0.12]
json.dump([[round(a,3),round(b,3)] for a,b in out],open('trechos.json','w'))
tot=sum(b-a for a,b in out); print(len(out),'trechos',round(tot,1),'s')
f=open('corte.txt','w');n=len(out)
for k,(a,b) in enumerate(out):
    d=b-a
    f.write(f"[0:v]trim=start={a:.3f}:end={b:.3f},setpts=PTS-STARTPTS[v{k}];\n")
    f.write(f"[0:a]atrim=start={a:.3f}:end={b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={d-0.01:.3f}:d=0.01[a{k}];\n")
f.write(''.join(f'[v{k}][a{k}]' for k in range(n))+f"concat=n={n}:v=1:a=1[vc][a];[vc]fps=30[v]\n")
