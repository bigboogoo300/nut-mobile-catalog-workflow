#!/usr/bin/env python3
"""Nut-Mobile image set generator. Usage: python3 build_set.py config.json
config: {"title":..., "out":dir, "items":[[icon,text,cls],...] (icons: chip,display,ram,battery,sd,camera,os),
 "colors":[{"slug","en","th","back":path,"combo":path or null,"front":path or null}]}
Optional: "overview_img" (single official image for 01), "allcolors_mode":"grid" (02 = grid of per-color combos).
Per-color image uses 'combo' (official front+back render) if given, else back+front side by side."""
import os, sys, json, subprocess
from PIL import Image
import numpy as np

def flatten_crop(src, dst, pad=6):
    im = Image.open(src)
    if im.mode in ('RGBA','LA','P'):
        im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, (255,255,255,255)); bg.alpha_composite(im); im = bg
    im = im.convert('RGB'); a = np.array(im)
    nz = np.where((a < 248).any(axis=2))
    x0,y0,x1,y1 = nz[1].min(), nz[0].min(), nz[1].max(), nz[0].max()
    im.crop((max(0,x0-pad), max(0,y0-pad), min(im.width,x1+pad), min(im.height,y1+pad))).save(dst)
    return dst

grad='<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#38A3D1"/><stop offset="1" stop-color="#7B5EA7"/></linearGradient></defs>'
def svg(inner): return f'<svg width="64" height="64" viewBox="0 0 64 64" fill="none" stroke="url(#g)" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">{inner}</svg>'
ICONS={
'chip': svg('<rect x="16" y="16" width="32" height="32" rx="4"/><rect x="25" y="25" width="14" height="14" rx="2"/>'+''.join(f'<path d="M{x} 16V8M{x} 48v8"/>' for x in (24,32,40))+''.join(f'<path d="M16 {y}H8M48 {y}h8"/>' for y in (24,32,40))),
'display': svg('<rect x="6" y="14" width="36" height="40" rx="5"/><rect x="26" y="8" width="30" height="48" rx="5" fill="white"/><path d="M36 48h10"/>'),
'ram': svg('<rect x="4" y="18" width="56" height="26" rx="3"/><rect x="10" y="24" width="8" height="10" rx="1"/><rect x="22" y="24" width="8" height="10" rx="1"/><rect x="34" y="24" width="8" height="10" rx="1"/><rect x="46" y="24" width="8" height="10" rx="1"/><path d="M10 44v7M16 44v7M22 44v7M28 44v7M36 44v7M42 44v7M48 44v7M54 44v7"/>'),
'battery': svg('<rect x="6" y="20" width="46" height="26" rx="5"/><path d="M57 29v8"/><path d="M13 28v10M21 28v10M29 28v10"/>'),
'sd': svg('<path d="M16 6h22l10 10v36a4 4 0 0 1-4 4H16a4 4 0 0 1-4-4V10a4 4 0 0 1 4-4z"/><path d="M20 14v8M26 14v8M32 14v8M38 16v6"/><rect x="20" y="32" width="20" height="16" rx="2"/>'),
'camera': svg('<rect x="6" y="18" width="52" height="34" rx="6"/><path d="M22 18l3-6h14l3 6"/><circle cx="32" cy="35" r="10"/><circle cx="32" cy="35" r="4"/><circle cx="49" cy="26" r="1.5"/>'),
'os': svg('<rect x="10" y="6" width="30" height="52" rx="5"/><path d="M20 12h10"/><circle cx="43" cy="42" r="6"/><path d="M43 30v4M43 50v4M31 42h4M51 42h4M34.5 33.5l2.8 2.8M49.7 47.7l2.8 2.8M34.5 50.5l2.8-2.8M49.7 36.3l2.8-2.8"/>'),
}
LOGO='''<div class="logo"><svg width="110" height="110" viewBox="0 0 110 110"><circle cx="55" cy="55" r="55" fill="#E8741A"/>
<g fill="none" stroke="#fff" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><rect x="15" y="38" width="17" height="34" rx="3.5"/><path d="M21.5 42h4"/><circle cx="23.5" cy="67" r="1.2" fill="#fff"/></g>
<text x="38" y="58" font-family="Prompt" font-weight="700" font-size="16" fill="#fff" textLength="62" lengthAdjust="spacingAndGlyphs">นัท-โมบาย</text>
<text x="38" y="73" font-family="Prompt" font-weight="500" font-size="10.5" fill="#fff" textLength="62" lengthAdjust="spacingAndGlyphs">Nut-Mobile</text></svg></div>'''
CSS='''<style>*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1080px;background:#fff;position:relative;overflow:hidden;font-family:Prompt,sans-serif;color:#000}
.logo{position:absolute;left:25px;top:25px;width:110px;height:110px}
img{position:absolute;mix-blend-mode:multiply}
.title{position:absolute;top:62px;left:150px;width:780px;text-align:center;font-weight:700;letter-spacing:-1px;white-space:nowrap}
.row{position:absolute;top:850px;left:0;width:1080px;display:flex;justify-content:space-around;padding:0 18px}
.it{width:146px;text-align:center}.it svg{display:block;margin:0 auto 14px;width:68px;height:68px}
.it b{display:block;font-weight:700;font-size:23px;line-height:1.25}.it b.s{font-size:19px}
.cap{position:absolute;bottom:36px;left:0;width:1080px;text-align:center;font-weight:600;font-size:30px;color:#333}
</style>'''
def page(body): return f'<!doctype html><html><head><meta charset="utf-8">{CSS}</head><body><svg width=0 height=0 style=position:absolute>{grad}</svg>{LOGO}{body}</body></html>'
def dim(p): return Image.open(p).size
def row_imgs(paths, H, top, gap, maxw):
    ws=[H*dim(p)[0]/dim(p)[1] for p in paths]; tot=sum(ws)+gap*(len(ws)-1)
    if tot>maxw:
        s=(maxw-gap*(len(ws)-1))/sum(ws); H=H*s; ws=[w*s for w in ws]; tot=maxw
    x=(1080-tot)/2; out=''
    for p,w in zip(paths,ws):
        out+=f'<img src="file://{p}" style="left:{x:.1f}px;top:{top:.1f}px;height:{H:.1f}px">'; x+=w+gap
    return out,H
def fit(p, boxw, boxh, cx, cy):
    w0,h0=dim(p); s=min(boxw/w0, boxh/h0); w,h=w0*s,h0*s
    return f'<img src="file://{p}" style="left:{cx-w/2:.1f}px;top:{cy-h/2:.1f}px;width:{w:.1f}px;height:{h:.1f}px">'

def build(cfg):
    out=cfg['out']; A=os.path.join(out,'assets'); os.makedirs(A,exist_ok=True)
    cols=cfg['colors']
    for c in cols:
        for k in ('back','front','combo'):
            if c.get(k): c[k+'_c']=flatten_crop(c[k], f"{A}/{c['slug']}_{k}.png")
    pages={}
    t=cfg['title']; fs=cfg.get('title_size', 76 if len(t)<=14 else max(48, int(76*14/len(t))))
    row=''.join(f'<div class="it">{ICONS[k]}<b class="{c}">{tx}</b></div>' for k,tx,c in cfg['items'])
    backs=[c['back_c'] for c in cols]
    n=len(backs); gap=70 if n<=3 else (40 if n<=4 else -30)
    if cfg.get('overview_img'):
        ov=flatten_crop(cfg['overview_img'], f"{A}/overview_src.png"); ph=fit(ov, 1000, 600, 540, 480)
    else:
        ph,H1=row_imgs(backs, 570, 190, gap, 1010)
        if H1<570: ph,H1=row_imgs(backs, H1, 190+(570-H1)/2, gap, 1010)
    pages['01_spec_overview']=page(f'<div class="title" style="font-size:{fs}px">{t}</div>{ph}<div class="row">{row}</div>')
    if cfg.get('allcolors_mode')=='grid':
        imgs=[c.get('combo_c') or c['back_c'] for c in cols]; cols_n=cfg.get('grid_cols') or (len(imgs) if len(imgs)<=2 else (2 if len(imgs)==4 else 3))
        rows=[imgs[i:i+cols_n] for i in range(0,len(imgs),cols_n)]; top0,areaH=165,890; ch=areaH/len(rows); ph=''
        for ri,rw in enumerate(rows):
            cw=1040/cols_n; x0=(1080-cw*len(rw))/2
            for ci,p in enumerate(rw): ph+=fit(p, cw-24, ch-24, x0+cw*ci+cw/2, top0+ch*ri+ch/2)
    else:
        ph,H=row_imgs(backs, 680, 0, 16 if n<=3 else (14 if n<=4 else -40), 1030)
        ph=ph.replace('top:0.0px', f'top:{(1080-H)/2+60:.1f}px')
    pages['02_all_colors']=page(ph)
    for i,c in enumerate(cols):
        if c.get('combo_c'): body=fit(c['combo_c'], 960, 780, 540, 560)
        else:
            body,_=row_imgs([c['back_c'],c['front_c']], 760, 185, 50, 1000)
        cap=f'<div class="cap">{c["en"]} ({c["th"]})</div>' if cfg.get('caption',True) else ''
        pages[f"{i+3:02d}_color_{c['slug']}"]=page(body+cap)
    for n_,h in pages.items():
        hp=f'{A}/{n_}.html'; open(hp,'w',encoding='utf8').write(h)
        subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1','--window-size=1080,1080','--virtual-time-budget=3000','--allow-file-access-from-files',f'--screenshot={out}/{n_}.png',f'file://{hp}'],capture_output=True,timeout=120)
        print(n_, Image.open(f'{out}/{n_}.png').size)

if __name__=='__main__':
    build(json.load(open(sys.argv[1],encoding='utf8')))
