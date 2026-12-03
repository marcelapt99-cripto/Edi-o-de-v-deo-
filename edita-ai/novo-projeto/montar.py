# uso: python3 montar.py <pasta_video> <saida.mp4> [t0-t1,t0-t1...]
import json,sys,subprocess,os,re
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
D=sys.argv[1]; OUT=sys.argv[2]
RANGES=[tuple(map(float,r.split('-'))) for r in sys.argv[3].split(',')] if len(sys.argv)>3 else None
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','fonts')+'/'
MS=F+'Montserrat-SemiBold.ttf'; MB=F+'Montserrat-Bold.ttf'
EMO='/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'
W,H,FPS=1080,1920,30
BRANCO=(255,255,255); ROSE=(247,198,207); LARANJA=(255,122,0); ESCURO=(43,36,32)
CX=500   # centro horizontal dentro da zona segura (60..940)
cfg=json.load(open(f'{D}/montagem.json'))
# ---------- palavras e grupos de legenda
ws=json.load(open(f'{D}/palavras_corte.json'))
fix=cfg.get('trocas',{})
for w in ws: w['t']=fix.get(w['w'].strip(),w['w'].strip())
ws=[w for w in ws if w['t'] and w['t'] not in cfg.get('remover',[])]
def limpa(t): return re.sub(r'[,.;:!…]','',t).lower()
grupos=[];cur=[]
for i,w in enumerate(ws):
    cur.append(w)
    fim = i==len(ws)-1 or re.search(r'[,.?!]$',w['t']) or ws[i+1]['s']-w['e']>0.3 or len(cur)>=4
    if fim: grupos.append(cur);cur=[]
# ---------- desenho
def caixa(w,h,r,cor):
    im=Image.new('RGBA',(w,h),(0,0,0,0)); ImageDraw.Draw(im).rounded_rectangle([0,0,w-1,h-1],r,fill=cor); return im
def emoji(ch,h):
    f=ImageFont.truetype(EMO,109); im=Image.new('RGBA',(160,160),(0,0,0,0))
    ImageDraw.Draw(im).text((80,80),ch,font=f,embedded_color=True,anchor='mm')
    im=im.crop(im.getbbox()); return im.resize((int(im.width*h/im.height),h),Image.LANCZOS)
fl=ImageFont.truetype(MS,60)
cache={}
def legenda_img(g,k):
    key=(id(g),k)
    if key in cache: return cache[key]
    tx=[limpa(w['t']) for w in g]; d=ImageDraw.Draw(Image.new('RGBA',(1,1)))
    sp=d.textlength(' ',font=fl); ws_=[d.textlength(t,font=fl) for t in tx]
    tw=sum(ws_)+sp*(len(tx)-1); bw,bh=int(tw+48),92
    im=caixa(bw,bh,24,(0,0,0,120)); dd=ImageDraw.Draw(im); x=24
    for i,t in enumerate(tx):
        dd.text((x,bh/2+2),t,font=fl,fill=ROSE if i==k else BRANCO,anchor='lm'); x+=ws_[i]+sp
    cache[key]=im; return im
def gancho_img():
    f=ImageFont.truetype(MB,72); linhas=cfg['gancho']['linhas']
    d=ImageDraw.Draw(Image.new('RGBA',(1,1))); tw=max(d.textlength(re.sub(r'\*','',l),font=f) for l in linhas)
    bw,bh=int(tw+76),len(linhas)*90+46; im=caixa(bw,bh,30,(0,0,0,125)); dd=ImageDraw.Draw(im)
    for i,l in enumerate(linhas):
        partes=re.split(r'(\*[^*]+\*)',l); x=bw/2-d.textlength(re.sub(r'\*','',l),font=f)/2; y=23+45+i*90
        for p in partes:
            if not p: continue
            c=ROSE if p.startswith('*') else BRANCO; p=p.strip('*')
            dd.text((x,y),p,font=f,fill=c,anchor='lm'); x+=d.textlength(p,font=f)
    return im
def etiqueta_img(t):
    f=ImageFont.truetype(MB,50); fs=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',40)
    d=ImageDraw.Draw(Image.new('RGBA',(1,1))); tw=d.textlength(t,font=f); sw=d.textlength('✦',font=fs)
    im=caixa(int(tw+sw+14+64),92,46,(255,255,255,240)); dd=ImageDraw.Draw(im)
    dd.text((32,47),'✦',font=fs,fill=(196,138,58),anchor='lm'); dd.text((32+sw+14,47),t,font=f,fill=ESCURO,anchor='lm'); return im
def pilula_img(t):
    f=ImageFont.truetype(MB,46); e=emoji('🛒',52); d=ImageDraw.Draw(Image.new('RGBA',(1,1)))
    tw=d.textlength(t,font=f); bw=int(tw+e.width+16+76); im=caixa(bw,88,44,LARANJA+(255,))
    dd=ImageDraw.Draw(im); dd.text((38,45),t,font=f,fill=BRANCO,anchor='lm'); im.alpha_composite(e,(int(38+tw+16),44-e.height//2))
    s=Image.new('RGBA',(bw+60,148),(0,0,0,0)); s.alpha_composite(caixa(bw,88,44,(0,0,0,90)),(30,36)); s=s.filter(ImageFilter.GaussianBlur(12))
    s.alpha_composite(im,(30,30)); return s
G=gancho_img(); P=pilula_img(cfg['chamada']['texto']); ETQ=[(e['t0'],e['t1'],etiqueta_img(e['texto'])) for e in cfg['etiquetas']]
def ease(p): p=min(max(p,0),1); return 1-(1-p)**3
def colar(base,im,cx,cy,esc=1.0,alfa=1.0):
    if esc!=1.0: im=im.resize((max(1,int(im.width*esc)),max(1,int(im.height*esc))),Image.LANCZOS)
    if alfa<1.0: a=im.getchannel('A').point(lambda v:int(v*alfa)); im=im.copy(); im.putalpha(a)
    base.alpha_composite(im,(int(cx-im.width/2),int(cy-im.height/2)))
# ---------- cortes (zoom alternado)
segs=[l.split() for l in open(f'{D}/seg/lista.txt')]
bord=[0.0]
for k,a,d in segs: bord.append(bord[-1]+float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{D}/seg/v{k}.mp4'],capture_output=True,text=True).stdout))
ZC=cfg.get('zoom_centro',[540,760]); Z=1.08
def zoom_em(t):
    for i in range(len(bord)-1):
        if bord[i]<=t<bord[i+1]: return i%2==1
    return False
# ---------- loop de quadros
dur=bord[-1]; N=int(round(dur*FPS))
quero=lambda t: RANGES is None or any(a<=t<b for a,b in RANGES)
dec=subprocess.Popen(['ffmpeg','-v','error','-i',f'{D}/corte.mp4','-vf','scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
  '-vf','scale=out_color_matrix=bt709:in_range=pc:out_range=tv,format=yuv420p','-c:v','libx264','-crf','18','-preset','medium','-threads','2',
  '-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',f'{D}/_video.mp4'],stdin=subprocess.PIPE)
gk=0; usados=[]
for n in range(N):
    buf=dec.stdout.read(W*H*3)
    if len(buf)<W*H*3: break
    t=n/FPS
    if not quero(t): continue
    usados.append(t)
    im=Image.frombuffer('RGB',(W,H),buf).convert('RGBA')
    if zoom_em(t):
        zw,zh=int(W*Z),int(H*Z); im=im.resize((zw,zh),Image.BILINEAR)
        x0=int(ZC[0]*(Z-1)); y0=int(ZC[1]*(Z-1)); im=im.crop((x0,y0,x0+W,y0+H))
    # gancho
    g0,g1=cfg['gancho']['t0'],cfg['gancho']['t1']
    if g0<=t<g1:
        p=(t-g0)/0.13; esc=0.9+0.1*ease(p); al=min(1,ease(p))*min(1,(g1-t)/0.15)
        colar(im,G,CX,cfg['gancho']['y'],esc,al)
    # etiquetas de produto (entram deslizando da esquerda)
    for e0,e1,E in ETQ:
        if e0<=t<e1:
            p=ease((t-e0)/0.3); al=p*min(1,(e1-t)/0.2)
            colar(im,E,CX-40*(1-p),cfg.get('etiqueta_y',330),1.0,al)
    # chamada
    c0=cfg['chamada']['t0']
    if t>=c0:
        p=(t-c0)/0.3; esc=0.6+0.46*ease(p/0.6) if p<0.6 else 1.06-0.06*ease((p-0.6)/0.4)
        colar(im,P,CX,cfg['chamada']['y'],min(esc,1.06),min(1,ease(p*2)))
    # legenda
    while gk<len(grupos)-1 and t>=grupos[gk+1][0]['s']-0.05: gk+=1
    g=grupos[gk]
    if g[0]['s']-0.05<=t<=g[-1]['e']+0.25 and not any(a<=t<b for a,b in cfg.get('sem_legenda',[])):
        k=0
        for i,w in enumerate(g):
            if t>=w['s']-0.03: k=i
        colar(im,legenda_img(g,k),CX,cfg.get('legenda_y',1420))
    enc.stdin.write(im.convert('RGB').tobytes())
enc.stdin.close(); enc.wait(); dec.kill()
# ---------- audio (mesmos trechos) + volume
if RANGES:
    sel='+'.join(f'between(t,{a},{b})' for a,b in RANGES)
    af=f"aselect='{sel}',asetpts=N/SR/TB"
else: af='anull'
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{D}/corte.mp4','-vn','-af',af,'-ar','48000',f'{D}/_audio.wav'],check=True)
j=subprocess.run(['ffmpeg','-i',f'{D}/_audio.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
m=json.loads(j[j.rfind('{'):j.rfind('}')+1])
ln=f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{D}/_video.mp4','-i',f'{D}/_audio.wav','-map','0:v','-map','1:a','-c:v','copy','-af',ln+',aresample=48000',
  '-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],check=True)
print('ok',OUT,len(grupos),'grupos de legenda')
