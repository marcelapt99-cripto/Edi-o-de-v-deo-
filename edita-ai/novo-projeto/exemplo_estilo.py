from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys
F='fonts/'; W,H=1080,1920
MS=F+'Montserrat-SemiBold.ttf'; MB=F+'Montserrat-Bold.ttf'; GV=F+'GreatVibes-Regular.ttf'
EMO='/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'
ROSE=(247,198,207); BRANCO=(255,255,255); LARANJA=(255,122,0)
def grad(c1,c2):
    im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H; d.line([(0,y),(W,y)],fill=tuple(int(a+(b-a)*t) for a,b in zip(c1,c2)))
    return im.convert('RGBA')
def sombra_txt(base, xy, txt, font, fill, anchor='mm', r=6, a=115):
    s=Image.new('RGBA',base.size,(0,0,0,0)); ImageDraw.Draw(s).text((xy[0],xy[1]+3),txt,font=font,fill=(0,0,0,a),anchor=anchor)
    base.alpha_composite(s.filter(ImageFilter.GaussianBlur(r)))
    ImageDraw.Draw(base).text(xy,txt,font=font,fill=fill,anchor=anchor)
def emoji(ch,h):
    f=ImageFont.truetype(EMO,109); im=Image.new('RGBA',(160,160),(0,0,0,0))
    ImageDraw.Draw(im).text((80,80),ch,font=f,embedded_color=True,anchor='mm')
    im=im.crop(im.getbbox()); return im.resize((int(im.width*h/im.height),h),Image.LANCZOS)
def pill(base,y,txt):
    f=ImageFont.truetype(MB,44); d=ImageDraw.Draw(base); e=emoji('🛒',50)
    w=d.textlength(txt,font=f)+e.width+16; x=W/2-w/2-36
    s=Image.new('RGBA',base.size,(0,0,0,0)); ImageDraw.Draw(s).rounded_rectangle([x,y-40+6,x+w+72,y+40+6],40,fill=(0,0,0,70))
    base.alpha_composite(s.filter(ImageFilter.GaussianBlur(14)))
    d.rounded_rectangle([x,y-40,x+w+72,y+40],40,fill=LARANJA)
    d.text((x+36,y),txt,font=f,fill=BRANCO,anchor='lm')
    base.alpha_composite(e,(int(x+36+w-e.width),int(y-e.height/2)))
def legenda(base,y,palavras,falada):
    f=ImageFont.truetype(MS,58); d=ImageDraw.Draw(base)
    ws=[d.textlength(p,font=f) for p in palavras]; sp=d.textlength(' ',font=f)
    x=W/2-(sum(ws)+sp*(len(ws)-1))/2
    for i,p in enumerate(palavras):
        sombra_txt(base,(x,y),p,f,ROSE if i==falada else BRANCO,anchor='lm'); x+=ws[i]+sp

# A - falando
a=grad((196,184,172),(120,108,98)); d=ImageDraw.Draw(a)
d.ellipse([340,560,740,1060],fill=(150,136,124)); d.rounded_rectangle([200,1000,880,1920],260,fill=(150,136,124))
fh=ImageFont.truetype(MS,52)
for i,l in enumerate(['Achei o hidratante que','minha pele amou']): sombra_txt(a,(W/2,300+i*66),l,fh,BRANCO)
legenda(a,1250,['textura','levinha','e','cheirosa'],1)
pill(a,1480,'Link no carrinho laranja')
# B - produto + musica
b=grad((206,170,166),(150,116,112)); d=ImageDraw.Draw(b)
s=Image.new('RGBA',b.size,(0,0,0,0)); ImageDraw.Draw(s).rounded_rectangle([400,820,680,1400],60,fill=(0,0,0,60)); b.alpha_composite(s.filter(ImageFilter.GaussianBlur(30)))
d.rounded_rectangle([400,800,680,1380],60,fill=(255,250,247)); d.rounded_rectangle([440,700,640,810],24,fill=(214,190,182))
sombra_txt(b,(W/2,330),'Sérum de vitamina C',ImageFont.truetype(MB,66),BRANCO,a=140)
sombra_txt(b,(W/2,450),'perfeito',ImageFont.truetype(GV,150),BRANCO,a=140)
fs=ImageFont.truetype(MS,34); sombra_txt(b,(W/2,560),'textura leve e cheirinho bom',fs,BRANCO,a=140)
for (x,y,r) in [(150,300,16),(935,285,11),(760,470,9)]:
    sombra_txt(b,(x,y),'✦',ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',r*3),BRANCO)
pill(b,1480,'Link no carrinho laranja')
# montagem
out=Image.new('RGB',(1200,1060),(250,247,243)); od=ImageDraw.Draw(out); fl=ImageFont.truetype(MB,30)
for i,(im,t) in enumerate([(a,'1 · Você falando'),(b,'2 · Produto + música')]):
    x=40+i*580; od.text((x+260,50),t,font=fl,fill=(60,50,45),anchor='mm')
    sm=im.resize((520,924),Image.LANCZOS); m=Image.new('L',sm.size,0); ImageDraw.Draw(m).rounded_rectangle([0,0,519,923],28,fill=255)
    out.paste(sm,(x,100),m)
out.save(sys.argv[1])
