#!/usr/bin/env python3
"""Build the self-contained Filez logo intro as a Lottie JSON composition."""
import json
from pathlib import Path

W, H, FPS, END = 720, 1280, 24, 96

def prop(value, animated=False):
    return {"a": 1 if animated else 0, "k": value}

def keyframes(start, middle, end, start_frame, mid_frame, end_frame):
    # Lottie keyframe interpolation; smooth eased movement, exact hold at end.
    return [
        {"t": start_frame, "s": start, "e": middle, "o": {"x": 0.2, "y": 0.8}, "i": {"x": 0.2, "y": 1}},
        {"t": mid_frame, "s": middle, "e": end, "o": {"x": 0.2, "y": 0}, "i": {"x": 0.2, "y": 1}},
        {"t": end_frame, "s": end},
    ]

def transform(pos, pos_anim=None, scale=(100,100), scale_anim=None, rotation=0, rotation_anim=None, opacity=100, opacity_anim=None):
    return {
        "o": prop(opacity_anim if opacity_anim else opacity, bool(opacity_anim)),
        "r": prop(rotation_anim if rotation_anim else rotation, bool(rotation_anim)),
        "p": {"a": 1 if pos_anim else 0, "k": pos_anim if pos_anim else list(pos)},
        "a": prop([0,0,0]),
        "s": {"a": 1 if scale_anim else 0, "k": scale_anim if scale_anim else [scale[0],scale[1],100]},
    }

def polygon_layer(name, points, color, index, delay=0, animated=True):
    # Store path coordinates around origin; layer position is polygon centroid.
    cx=sum(x for x,y in points)/len(points); cy=sum(y for x,y in points)/len(points)
    local=[[round(x-cx,3),round(y-cy,3)] for x,y in points]
    path={"i": [[0,0] for _ in local], "o": [[0,0] for _ in local], "v": local, "c": True}
    sh={"ty":"sh","ix":1,"ks":{"a":0,"k":path},"nm":name+" path"}
    fill={"ty":"fl","c":prop([*color,1]),"o":prop(100),"r":1,"nm":name+" fill"}
    shapes=[sh,fill,{"ty":"tr","p":prop([0,0]),"a":prop([0,0]),"s":prop([100,100]),"r":prop(0),"o":prop(100),"sk":prop(0),"sa":prop(0)}]
    if animated:
        st=delay; mid=delay+9; settle=delay+17
        pframes=keyframes([cx,cy+45,0],[cx,cy-5,0],[cx,cy,0],st,mid,settle)
        sframes=keyframes([72,72,100],[104,104,100],[100,100,100],st,mid,settle)
        oframes=keyframes([0],[100],[100],st,mid,settle)
        tr=transform((cx,cy),pframes,scale_anim=sframes,opacity_anim=oframes,rotation_anim=keyframes([-8],[1],[0],st,mid,settle))
    else: tr=transform((cx,cy))
    return {"ddd":0,"ind":index,"ty":4,"nm":name,"sr":1,"ks":tr,"ao":0,"shapes":shapes,"ip":0,"op":END,"st":0,"bm":0}

def rect_layer(name, x,y,w,h,radius,color,index,stroke=None):
    shapes=[{"ty":"rc","d":1,"s":prop([w,h]),"p":prop([x+w/2,y+h/2]),"r":prop(radius),"nm":name+" shape"},
            {"ty":"fl","c":prop([*color,1]),"o":prop(100),"r":1,"nm":name+" fill"}]
    if stroke:
        shapes.append({"ty":"st","c":prop([*stroke[0],1]),"o":prop(100),"w":prop(stroke[1]),"lc":2,"lj":2,"ml":4,"nm":name+" stroke"})
    shapes.append({"ty":"tr","p":prop([0,0]),"a":prop([0,0]),"s":prop([100,100]),"r":prop(0),"o":prop(100),"sk":prop(0),"sa":prop(0)})
    return {"ddd":0,"ind":index,"ty":4,"nm":name,"sr":1,"ks":transform((0,0)),"ao":0,"shapes":shapes,"ip":0,"op":END,"st":0,"bm":0}

layers=[]
# Lottie layer ordering: first layer is topmost.
layers.append(polygon_layer("Download arrow",[[345,574],[375,574],[375,639],[404,616],[421,635],[360,698],[299,635],[316,616],[345,639]],[0.341,0.898,0.110],1,delay=32))
# Facets of the package icon, split so they can unfold with a small stagger.
parts=[
 ("Top left front",[[104,445],[276,386],[276,518],[104,578]],[0.96,0.97,0.98]),
 ("Top left side",[[276,386],[360,352],[360,485],[276,518]],[0.82,0.85,0.88]),
 ("Top right side",[[360,352],[444,386],[444,518],[360,485]],[0.96,0.97,0.98]),
 ("Top right front",[[444,386],[616,445],[616,578],[444,518]],[0.84,0.87,0.90]),
 ("Left lower front",[[104,635],[232,592],[232,858],[104,819]],[0.96,0.97,0.98]),
 ("Left lower side",[[232,592],[250,586],[250,865],[232,858]],[0.78,0.82,0.86]),
 ("Right lower side",[[470,592],[488,586],[488,858],[470,865]],[0.78,0.82,0.86]),
 ("Right lower front",[[488,586],[616,635],[616,819],[488,858]],[0.84,0.87,0.90]),
 ("Bottom front",[[250,894],[360,930],[360,1017],[250,980]],[0.96,0.97,0.98]),
 ("Bottom side",[[360,930],[470,894],[470,980],[360,1017]],[0.82,0.85,0.88]),
 ("Notch left",[[190,422],[232,408],[232,467],[190,481]],[0.84,0.87,0.90]),
 ("Notch right",[[488,408],[530,422],[530,481],[488,467]],[0.84,0.87,0.90]),
]
for j,(name,pts,col) in enumerate(parts):
    layers.append(polygon_layer(name,pts,col,j+2,delay=5+j*2))
layers.append(rect_layer("Dark rounded app tile",18,185,684,880,112,[0.055,0.067,0.09],len(layers)+1,([0.067,0.09,0.13],8)))
layers.append({"ddd":0,"ind":len(layers)+1,"ty":1,"nm":"Background","sw":W,"sh":H,"sc":"#080b11","ks":transform((W/2,H/2)),"ao":0,"ip":0,"op":END,"st":0,"bm":0})
# Keep indices unique after background/layers have been assembled.
for n,layer in enumerate(layers,1): layer['ind']=n
comp={"v":"5.7.4","fr":FPS,"ip":0,"op":END,"w":W,"h":H,"nm":"Filez Logo Intro","ddd":0,"assets":[],"layers":layers,"markers":[{"tm":0,"cm":"Intro start","dr":0},{"tm":60,"cm":"Logo resolved","dr":36}]}
output=json.dumps(comp,separators=(',',':'))
Path('filez-logo-intro.json').write_text(output,encoding='utf-8')
android_res=Path('android-integration/src/main/res/raw/filez_logo_intro.json')
android_res.parent.mkdir(parents=True,exist_ok=True)
android_res.write_text(output,encoding='utf-8')
print('Wrote filez-logo-intro.json and Android raw resource')
