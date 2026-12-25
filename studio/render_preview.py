from PIL import Image, ImageDraw, ImageFont
import math, os, random

W,H,FPS,DURATION=720,1280,15,60
OUT=os.environ.get("PREVIEW_OUTPUT_DIR","output/preview_frames")
os.makedirs(OUT,exist_ok=True)
FONT="/usr/share/fonts/truetype/noto/NotoSansBengali-Regular.ttf"
if not os.path.exists(FONT): FONT="/usr/share/fonts/truetype/noto/NotoSansBengali-VF.ttf"
font=lambda s: ImageFont.truetype(FONT,s)
random.seed(22)
RAIN=[(random.randrange(W),random.randrange(H),random.randrange(14,36)) for _ in range(140)]

def gradient(top,bottom):
    im=Image.new("RGB",(W,H)); p=im.load()
    for y in range(H):
        t=y/(H-1); c=tuple(int(top[i]*(1-t)+bottom[i]*t) for i in range(3))
        for x in range(W): p[x,y]=c
    return im.convert("RGBA")

def txt(d,xy,s,size=34,fill=(245,242,230)):
    d.text(xy,s,font=font(size),fill=fill,anchor="mm",stroke_width=2,stroke_fill=(8,12,22,220))

def rounded(d,box,fill,outline=None,r=24,w=3):
    d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=w)

def person(d,x,y,scale=1,coat=(32,44,64),skin=(224,190,157),hair=(26,22,27),pose=0,ghost=False):
    s=scale
    def P(a,b): return (int(x+a*s),int(y+b*s))
    if ghost:
        d.ellipse((x-49*s,y-52*s,x+49*s,y+48*s),fill=(206,218,226,235))
        d.polygon([P(-45,20),P(45,20),P(62,180),P(28,155),P(0,182),P(-25,156),P(-60,180)],fill=(194,207,218,235))
        d.ellipse((x-53*s,y-66*s,x+53*s,y+22*s),fill=(24,26,39,255))
        d.ellipse((x-27*s,y-8*s,x-12*s,y+8*s),fill=(8,12,24,255)); d.ellipse((x+12*s,y-8*s,x+27*s,y+8*s),fill=(8,12,24,255))
        d.arc((x-17*s,y+2*s,x+17*s,y+31*s),0,180,fill=(70,35,48),width=max(2,int(3*s)))
        return
    d.rounded_rectangle((x-38*s,y+36*s,x+38*s,y+170*s),radius=int(22*s),fill=coat)
    arm=math.sin(pose)*22*s
    d.line([P(-28,58),P(-68,118+arm)],fill=coat,width=max(7,int(20*s)))
    d.line([P(28,58),P(66,118-arm)],fill=coat,width=max(7,int(20*s)))
    d.line([P(-18,158),P(-28,225+math.sin(pose)*10)],fill=(22,24,34),width=max(7,int(22*s)))
    d.line([P(18,158),P(28,225-math.sin(pose)*10)],fill=(22,24,34),width=max(7,int(22*s)))
    d.ellipse((x-42*s,y-54*s,x+42*s,y+42*s),fill=skin)
    d.pieslice((x-46*s,y-63*s,x+46*s,y+27*s),180,360,fill=hair)
    d.ellipse((x-24*s,y-3*s,x-15*s,y+6*s),fill=(20,22,27)); d.ellipse((x+15*s,y-3*s,x+24*s,y+6*s),fill=(20,22,27))
    d.arc((x-12*s,y+8*s,x+12*s,y+27*s),10,160,fill=(105,54,52),width=max(1,int(2*s)))

_BASES={}
def scene_base(scene,t):
    if scene not in _BASES: _BASES[scene]=_build_scene_base(scene)
    im=_BASES[scene].copy(); d=ImageDraw.Draw(im,"RGBA")
    if scene in (0,1,4,5):
        for i,(rx,ry,l) in enumerate(RAIN):
            y=(ry+int(t*155*(1+i%3)))%H; x=(rx+int(t*9))%W
            d.line((x,y,x-5,y+l),fill=(145,185,210,60),width=2)
    return im

def _build_scene_base(scene):
    palettes=[((9,19,38),(29,51,72)),((18,22,42),(60,39,54)),((13,26,43),(37,65,75)),((14,16,34),(56,35,51)),((13,22,39),(43,57,75)),((13,15,30),(49,31,46))]
    im=gradient(*palettes[scene]); d=ImageDraw.Draw(im,"RGBA")
    for k in range(7):
        xx=40+k*110; d.line((xx,0,xx-30,H),fill=(120,155,175,15),width=2)
    if scene in (0,1,2,3):
        d.polygon([(0,770),(W,770),(W,H),(0,H)],fill=(17,26,39,255))
        for k in range(6):
            yy=790+k*85; d.line((0,yy,W,yy),fill=(100,130,145,30),width=2)
        for xx in (65,555):
            rounded(d,(xx,280,xx+100,755),(12,18,31,255),(100,119,139,110),8,4)
            d.rectangle((xx+12,300,xx+88,735),fill=(19,27,43,255))
        d.ellipse((305,95,415,145),fill=(255,195,126,75))
    elif scene==4:
        rounded(d,(90,180,630,780),(13,25,42,255),(135,154,174,150),12,6)
        d.line((360,180,360,780),fill=(120,151,171,90),width=5)
        d.line((90,480,630,480),fill=(120,151,171,90),width=5)
    else:
        rounded(d,(125,160,595,890),(12,19,34,255),(170,181,194,210),90,12)
        d.rounded_rectangle((145,180,575,870),radius=76,fill=(18,30,47,255))
    return im

def render_frame(frame):
    t=frame/FPS; sc=min(5,int(t//10)); local=t-sc*10
    im=scene_base(sc,t); d=ImageDraw.Draw(im,"RGBA")
    if sc==0:
        x=int(180+local*25); person(d,x,545,1.22,pose=local*2.5)
        txt(d,(360,105),"রাত ১২টা • স্কুলের করিডর",32); caption="হিমেল শেষবারের মতো ক্লাসরুমে ফিরল।"
    elif sc==1:
        doorx=int(355+math.sin(local*1.2)*45)
        d.polygon([(350,290),(520,315),(520,735),(350,710)],fill=(37,32,43,255),outline=(140,124,130,200))
        d.line((doorx,320,doorx,700),fill=(255,192,124,120),width=8)
        person(d,260,555,1.08,pose=local*3)
        txt(d,(360,110),"ভেতর থেকে শব্দ এল…",36); caption="কিন্তু ঘরটা তো তালাবদ্ধ ছিল!"
    elif sc==2:
        person(d,250,550,1.08,pose=local*2.4)
        if local>2.5:
            gx=475+int(math.sin(local*1.4)*9); person(d,gx,520,0.92,ghost=True)
        txt(d,(360,105),"আয়নায় কেউ একজন দাঁড়িয়ে…",34); caption="হিমেল ঘুরে তাকাল—পেছনে কেউ নেই।"
    elif sc==3:
        person(d,225,555,1.08,pose=-local*3)
        gx=470+int(math.sin(local*1.1)*15); person(d,gx,530,1.05,ghost=True)
        txt(d,(360,105),"তারপর সে কথা বলল…",36); caption="“রক্তের রং কী?”"
    elif sc==4:
        person(d,230+int(local*9),550,1.05,pose=local*2)
        d.rectangle((485,230,570,710),fill=(47,35,52,190)); person(d,530,470,0.75,ghost=True)
        txt(d,(360,105),"ঢাকায় নতুন বাসা",38); caption="কয়েক সপ্তাহ পর, নতুন বাড়িতেও…"
    else:
        person(d,225,555,1.05,pose=local*2)
        if local>1.0: person(d,470,520,1.0,ghost=True)
        d.rectangle((0,920,W,H),fill=(3,7,15,220))
        txt(d,(360,995),"সে কি সত্যিই একা?",42); txt(d,(360,1085),"পর্ব ০১ • আয়নার ওপাশে",31,(235,201,154))
        caption="আয়নায় এবার দুজনকে দেখা গেল।"
    overlay=Image.new("RGBA",(W,H),(0,0,0,0)); od=ImageDraw.Draw(overlay)
    od.rectangle((0,0,W,150),fill=(0,0,0,35)); od.rectangle((0,930,W,H),fill=(0,0,0,55))
    im=Image.alpha_composite(im,overlay); d=ImageDraw.Draw(im,"RGBA")
    rounded(d,(36,1015,684,1140),(4,9,18,208),(180,190,202,70),22,2)
    txt(d,(360,1076),caption,31)
    edge=min(local,10-local)
    if edge<0.35:
        a=int(175*(1-edge/0.35)); im=Image.alpha_composite(im,Image.new("RGBA",(W,H),(0,0,0,a)))
    return im.convert("RGB")

for f in range(DURATION*FPS):
    path=f"{OUT}/f_{f:04d}.jpg"
    if os.path.exists(path): continue
    render_frame(f).save(path,quality=88,optimize=False)
print("FRAMES_OK",DURATION*FPS)
