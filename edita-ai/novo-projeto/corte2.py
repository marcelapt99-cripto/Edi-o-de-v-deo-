# uso: python3 corte2.py <pasta>  -> lê palavras.json, silencios.txt, cortes.json ({"palavras":[[i,j]...], "tempos":[[a,b]...], "fim": t})
import json,sys
D=sys.argv[1]
ws=json.load(open(f'{D}/palavras.json'))
sil=[tuple(map(float,l.split())) for l in open(f'{D}/silencios.txt') if l.strip()]
c=json.load(open(f'{D}/cortes.json'))
fim=c.get('fim',ws[-1]['e']+0.4); ini=c.get('inicio',0.0)
cut=[list(x) for x in c.get('tempos',[])]
for i,j in c.get('palavras',[]):
    a=ws[i-1]['e']+0.10 if i>0 else 0; b=ws[j+1]['s']-0.06 if j+1<len(ws) else fim
    cut.append([a,b])
for s0,s1 in sil:
    if s1-s0>0.25: cut.append([s0+0.10,s1-0.06])
cut=sorted([x for x in cut if x[1]-x[0]>0.02])
keep=[];cur=ini
for a,b in cut:
    if b<=cur: continue
    if a>cur: keep.append([cur,min(a,fim)])
    cur=max(cur,b)
    if cur>=fim: break
if cur<fim: keep.append([cur,fim])
keep=[[round(a,3),round(b,3)] for a,b in keep if b-a>0.15]
json.dump(keep,open(f'{D}/trechos.json','w'))
print(len(keep),'trechos',round(sum(b-a for a,b in keep),1),'s')
