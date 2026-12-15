import os, sys
SRC = os.path.abspath('src')
OUT = os.path.abspath('html'); os.makedirs(OUT, exist_ok=True)
FONT = '<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@500;700;900&display=swap" rel="stylesheet">'
BASE = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:%(h)dpx;font-family:'Cairo',sans-serif;direction:rtl;background:#14110d;color:#fff;overflow:hidden;position:relative}
.logo{position:absolute;top:44px;left:0;right:0;text-align:center;font-weight:900;letter-spacing:10px;font-size:30px;color:#e9d3a3;direction:ltr}
.logo small{display:block;font-weight:500;letter-spacing:6px;font-size:16px;color:#bfa77a}
.badges{position:absolute;bottom:%(bb)dpx;left:60px;right:60px;display:flex;gap:14px;justify-content:center}
.badge{flex:1;background:rgba(255,255,255,.08);border:1px solid rgba(233,211,163,.35);border-radius:18px;padding:16px 10px;text-align:center;font-size:24px;font-weight:700;color:#f3e6c8;line-height:1.25}
.cta{position:absolute;bottom:%(cb)dpx;left:50%%;transform:translateX(-50%%);background:#e9d3a3;color:#14110d;font-weight:900;font-size:36px;padding:18px 70px;border-radius:60px;white-space:nowrap}
.url{position:absolute;bottom:%(ub)dpx;left:0;right:0;text-align:center;font-size:22px;color:#bfa77a;direction:ltr;letter-spacing:2px}
h1{font-weight:900;color:#fff;text-align:center;line-height:1.2}
.gold{color:#e9d3a3}
"""
BADGES = '<div class="badges"><div class="badge">عربون والباقي<br>عند الاستلام</div><div class="badge">توصيل<br>لكل مصر</div><div class="badge"><span dir="ltr" style="unicode-bidi:isolate">+7,000</span><br>أوردر</div></div>'
def page(h, css, body):
    geo = dict(h=h, bb=150 if h==1350 else 260, cb=50 if h==1350 else 150, ub=14 if h==1350 else 100)
    return f'<!doctype html><html><head><meta charset="utf-8">{FONT}<style>{BASE % geo}{css}</style></head><body><div class="logo">ARTIFY WALLS<small>CANVAS ART</small></div><div style="position:absolute;left:0;right:0;top:{0 if h==1350 else 150}px;height:{h if h==1350 else h-150}px">{body}</div><div class="cta">اطلب دلوقتي</div><div class="url">artify-walls.store</div></body></html>'

ads = {}
# A: room transform
def A(h):
    img_h = 760 if h==1350 else 1080
    css = f""".hero{{position:absolute;top:130px;left:40px;right:40px;height:{img_h}px;border-radius:28px;background:url('{SRC}/c4.jpg') center/cover}}
    h1{{position:absolute;top:{130+img_h+20}px;left:40px;right:40px;font-size:62px}}
    .price{{position:absolute;top:{130+img_h-70}px;right:70px;background:#14110d;border:2px solid #e9d3a3;border-radius:16px;padding:10px 24px;font-size:30px;font-weight:900;color:#e9d3a3}}"""
    return page(h, css, f'<div class="hero"></div><div class="price">كانفاس <span dir="ltr" style="unicode-bidi:isolate">70×100</span> · <span dir="ltr" style="unicode-bidi:isolate">2,950</span> ج</div><h1>لوحة واحدة… <span class="gold">والأوضة بقت تانية</span></h1>{BADGES}')
# B: size ladder
def B(h):
    img_h = 560 if h==1350 else 820
    top2 = 130+img_h+30
    rows = [("60×90","2,200"),("70×100","2,950"),("80×110","3,400"),("90×120","4,600"),("100×130","5,400")]
    rh = 64 if h==1350 else 74
    r = ''.join(f'<div class="row"><span><span dir="ltr" style="unicode-bidi:isolate">{s}</span> سم</span><b><span dir="ltr" style="unicode-bidi:isolate">{p}</span> ج</b></div>' for s,p in rows)
    css = f""".hero{{position:absolute;top:130px;left:40px;right:40px;height:{img_h}px;border-radius:28px;background:url('{SRC}/c33.png') center 30%/cover}}
    .t{{position:absolute;top:{top2}px;left:60px;right:60px;font-size:44px;font-weight:900;text-align:center}}
    .tbl{{position:absolute;top:{top2+80}px;left:110px;right:110px}}
    .row{{display:flex;justify-content:space-between;align-items:center;height:{rh}px;border-bottom:1px solid rgba(233,211,163,.25);font-size:32px;font-weight:700}}
    .row b{{color:#e9d3a3;font-weight:900}}
    .badges{{display:none}}"""
    sub = '<div style="position:absolute;bottom:%dpx;left:0;right:0;text-align:center;font-size:24px;color:#cbb88f">5 ألوان برواز · جاهزة للتعليق · مصنوعة مخصوص ليك</div>' % (150 if h==1350 else 250)
    return page(h, css, f'<div class="hero"></div><div class="t">اختار <span class="gold">المقاس</span> اللي يليق بحيطتك</div><div class="tbl">{r}</div>{sub}')
# C: real customer walls
def C(h):
    ih = 640 if h==1350 else 960
    css = f""".pics{{position:absolute;top:240px;left:40px;right:40px;height:{ih}px;display:flex;gap:18px}}
    .pics div{{flex:1;border-radius:24px;background-size:cover;background-position:center 20%;position:relative}}
    .pics div{{background-size:auto 116% !important;background-position:center top !important}}
    .pics span{{position:absolute;bottom:16px;right:16px;background:rgba(20,17,13,.8);padding:6px 16px;border-radius:12px;font-size:22px;color:#e9d3a3}}
    h1{{position:absolute;top:128px;left:40px;right:40px;font-size:54px}}
    .q{{position:absolute;top:{240+ih+30}px;left:60px;right:60px;text-align:center;font-size:40px;font-weight:700}}
    .q small{{display:block;font-size:24px;color:#cbb88f;font-weight:500;margin-top:4px}}"""
    pics = f'<div class="pics"><div style="background-image:url(\'{SRC}/wall-2.jpg\');background-size:122% auto;background-position:center 0"><span>من بيت عميلنا</span></div><div style="background-image:url(\'{SRC}/wall-1.jpg\');background-size:122% auto;background-position:center 0"><span>من بيت عميلنا</span></div></div>'
    return page(h, css, f'<h1>مش صور كمبيوتر… <span class="gold">دي حيطان عملاءنا</span></h1>{pics}<div class="q">★★★★★ "حلو اوي تسلم ايديكم"<small>تقييم عميل حقيقي</small></div>{BADGES}')
# D: try on your wall
def D(h):
    ih = 700 if h==1350 else 1040
    css = f""".hero{{position:absolute;top:260px;left:40px;right:40px;height:{ih}px;border-radius:28px;background:url('{SRC}/c29.png') center/cover}}
    .frame{{position:absolute;top:{260+ih*0.06}px;left:50%;transform:translateX(-50%);width:{int(ih*0.42)}px;height:{int(ih*0.56)}px;border:4px dashed #e9d3a3;border-radius:6px}}
    .tag{{position:absolute;top:{260+ih*0.06+ih*0.56+12}px;left:50%;transform:translateX(-50%);background:#e9d3a3;color:#14110d;font-weight:900;font-size:24px;padding:6px 18px;border-radius:10px;white-space:nowrap}}
    h1{{position:absolute;top:128px;left:40px;right:40px;font-size:56px}}
    .s{{position:absolute;top:{260+ih+24}px;left:60px;right:60px;text-align:center;font-size:30px;color:#f3e6c8;font-weight:700}}"""
    return page(h, css, f'<h1>جرّبها على <span class="gold">حيطتك</span> قبل ما تطلب</h1><div class="hero"></div><div class="s">صوّر حيطتك على موقعنا وشوف اللوحة بالمقاس واللون</div>{BADGES}')
for name, fn in dict(A_room=A, B_sizes=B, C_customers=C, D_try=D).items():
    for h, tag in ((1350,'4x5'),(1920,'9x16')):
        open(f'{OUT}/{name}_{tag}.html','w').write(fn(h))
print('ok')
