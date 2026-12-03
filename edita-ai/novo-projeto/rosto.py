import cv2,json,sys
cap=cv2.VideoCapture(sys.argv[1]); fps=cap.get(cv2.CAP_PROP_FPS)
det=cv2.CascadeClassifier(cv2.data.haarcascades+'haarcascade_frontalface_default.xml')
out=[];i=0;step=int(fps/2)
while True:
    ok=cap.grab()
    if not ok: break
    if i%step==0:
        ok,f=cap.retrieve(); g=cv2.cvtColor(cv2.resize(f,(540,960)),cv2.COLOR_BGR2GRAY)
        fs=det.detectMultiScale(g,1.1,6,minSize=(120,120))
        if len(fs): x,y,w,h=max(fs,key=lambda r:r[2]*r[3]); out.append([round(i/fps,2),int(x*2),int(y*2),int(w*2),int(h*2)])
        else: out.append([round(i/fps,2),None,None,None,None])
    i+=1
json.dump(out,open(sys.argv[2],'w'))
v=[o for o in out if o[1] is not None]
print(len(out),'amostras',len(v),'com rosto')
import statistics as s
for k,n in [(1,'x'),(2,'y'),(3,'w'),(4,'h')]: print(n,min(o[k] for o in v),s.median(o[k] for o in v),max(o[k] for o in v))
print('base do rosto (y+h) max', max(o[2]+o[4] for o in v), 'topo min', min(o[2] for o in v))
