# uso: python3 apertar.py silencios.txt trechos_in.txt trechos_out.txt
# corta toda pausa > 0.15 s dentro dos trechos: fica só 0.04 s depois da palavra e 0.03 s antes da próxima
import sys
sil=[tuple(map(float,l.split())) for l in open(sys.argv[1]) if l.strip()]
out=[]
for l in open(sys.argv[2]):
    if not l.strip(): continue
    src,a,b=l.split(); a=float(a); b=float(b)
    cur=a
    for s0,s1 in sil:
        if s1<=a or s0>=b: continue
        x0=max(s0+0.04,a) if s0>a else a; x1=min(s1-0.03,b) if s1<b else b
        if x0>cur+0.12: out.append((src,cur,x0))
        cur=max(cur,x1)
    if b-cur>0.12: out.append((src,cur,b))
open(sys.argv[3],'w').write(''.join(f'{s} {x:.3f} {y:.3f}\n' for s,x,y in out))
print(sys.argv[3],len(out),'trechos',round(sum(y-x for _,x,y in out),1),'s')
