import os
SRC = os.path.abspath('src'); OUT = os.path.abspath('html'); os.makedirs(OUT, exist_ok=True)
FONT = '<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@500;700;900&display=swap" rel="stylesheet">'
L = lambda t: f'<span dir="ltr" style="unicode-bidi:isolate">{t}</span>'
BASE = """*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:%(h)dpx;font-family:'Cairo',sans-serif;direction:rtl;background:linear-gradient(180deg,#fbf7f0,#f1e6d6);color:#3b2a1a;overflow:hidden;position:relative}
.logo{position:absolute;top:40px;left:0;right:0;text-align:center;font-weight:900;letter-spacing:10px;font-size:30px;color:#3b2a1a;direction:ltr}
.logo small{display:block;font-weight:500;letter-spacing:6px;font-size:15px;color:#a4502f}
.badges{position:absolute;bottom:%(bb)dpx;left:60px;right:60px;display:flex;gap:14px}
.rb{position:absolute;left:40px;right:40px;height:66px;line-height:66px;text-align:center;color:#fff;font-weight:900;font-size:32px;z-index:5}
.st{position:absolute;left:62px;width:190px;height:190px;border-radius:50%%;background:#a4502f;color:#fff;border:5px solid #fff;box-shadow:0 10px 26px rgba(90,40,20,.35);transform:rotate(-8deg);display:flex;flex-direction:column;align-items:center;justify-content:center;font-weight:900;font-size:26px;line-height:1.1;z-index:6}
.st b{font-size:56px;line-height:1}
.st small{font-size:20px;font-weight:700}
.hero.r{border-top:66px solid #a4502f;background-clip:padding-box;background-origin:padding-box}
.badge{flex:1;background:#fff;border:1px solid #e3d3bb;border-radius:18px;padding:14px 8px;text-align:center;font-size:23px;font-weight:700;color:#3b2a1a;line-height:1.25;box-shadow:0 4px 14px rgba(120,80,40,.08)}
.cta{position:absolute;bottom:%(cb)dpx;left:50%%;transform:translateX(-50%%);background:#a4502f;color:#fff;font-weight:900;font-size:36px;padding:16px 76px;border-radius:60px;white-space:nowrap;box-shadow:0 8px 20px rgba(164,80,47,.3)}
.url{position:absolute;bottom:%(ub)dpx;left:0;right:0;text-align:center;font-size:22px;color:#8a6a48;direction:ltr;letter-spacing:2px}
h1{font-weight:900;text-align:center;line-height:1.25;color:#3b2a1a}
.acc{color:#a4502f}
.hero{border-radius:28px;background-size:cover;background-position:center;box-shadow:0 14px 34px rgba(90,60,30,.18)}"""
BADGES = '<div class="badges"><div class="badge">مشدودة<br>يدوي</div><div class="badge">🚚 شحن مجاني<br>لكل مصر</div><div class="badge">جاهزة<br>للتعليق</div></div>'
OFFER = lambda top, x='': f'<div class="rb" style="top:{top}px;{x}">اطلب 3 لوحات… والتالتة بخصم '+L('25%')+'</div>'
ST = lambda top: f'<div class="st" style="top:{top}px">التالتة<b>{L("25%")}</b><small>خصم</small></div>'
def page(h, css, body):
    g = dict(h=h, lb=270 if h==1350 else 380, bb=150 if h==1350 else 260, cb=50 if h==1350 else 150, ub=14 if h==1350 else 100)
    off = 0 if h==1350 else 150
    return f'<!doctype html><html><head><meta charset="utf-8">{FONT}<style>{BASE % g}{css}</style></head><body><div class="logo">ARTIFY WALLS<small>CANVAS ART</small></div><div style="position:absolute;left:0;right:0;top:{off}px;height:{h-off}px">{body}</div><div class="cta">اطلب دلوقتي</div><div class="url">artify-walls.store</div></body></html>'
def A(h):
    ih = 780 if h==1350 else 1080
    css = f".hero{{position:absolute;top:130px;left:40px;right:40px;height:{ih}px;background-image:url('{SRC}/c4.jpg');background-position:center top}} h1{{position:absolute;top:{130+ih+22}px;left:40px;right:40px;font-size:62px}}"
    return page(h, css, f'<div class="hero r"></div>{OFFER(130)}{ST(130+ih-215)}<h1>لوحة واحدة… <span class="acc">والأوضة بقت تانية</span></h1>{BADGES}')
def B(h):
    ih = 640 if h==1350 else 900
    pts = ['قماش كانفاس قطن','برواز خشب عميق','مشدودة يدوي','جاهزة للتعليق']
    li = ''.join(f'<div class="pt"><i>✓</i>{p}</div>' for p in pts)
    css = f""".hero{{position:absolute;top:130px;left:40px;right:40px;height:{ih}px;background-image:url('{SRC}/c23.png');background-position:center 12%}}
    h1{{position:absolute;top:{130+ih+24}px;left:40px;right:40px;font-size:52px}}
    .pts{{position:absolute;top:{130+ih+110}px;left:70px;right:70px;display:grid;grid-template-columns:1fr 1fr;gap:12px 24px}}
    .pt{{font-size:30px;font-weight:700;display:flex;align-items:center;gap:12px}} .pt i{{font-style:normal;background:#a4502f;color:#fff;border-radius:50%;width:38px;height:38px;display:inline-flex;align-items:center;justify-content:center;font-size:22px}}
    """
    return page(h, css, f'<div class="hero r"></div>{OFFER(130)}{ST(130+ih-215)}<h1>بتتعمل <span class="acc">مخصوص ليك</span></h1><div class="pts">{li}</div>{BADGES}')
def C(h):
    ih = 580 if h==1350 else 900
    css = f""".pics{{position:absolute;top:316px;left:40px;right:40px;height:{ih}px;display:flex;gap:18px}}
    .pics div{{flex:1;border-radius:24px;background-size:auto 116%;background-position:center top;position:relative;box-shadow:0 12px 30px rgba(90,60,30,.18)}}
    .pics span{{position:absolute;bottom:16px;right:16px;background:rgba(255,255,255,.92);padding:6px 16px;border-radius:12px;font-size:22px;font-weight:700;color:#a4502f}}
    h1{{position:absolute;top:128px;left:40px;right:40px;font-size:54px}}
    .q{{position:absolute;top:{316+ih+24}px;left:60px;right:60px;text-align:center;font-size:40px;font-weight:700}} .q b{{color:#d9a03a}}
    .q small{{display:block;font-size:24px;color:#8a6a48;font-weight:500}}"""
    pics = f'<div class="pics"><div style="background-image:url(\'{SRC}/wall-2.jpg\')"><span>من بيت عميلنا</span></div><div style="background-image:url(\'{SRC}/wall-1.jpg\')"><span>من بيت عميلنا</span></div></div>'
    return page(h, css, f'<h1>مش صور كمبيوتر… <span class="acc">دي حيطان عملاءنا</span></h1>{OFFER(240,'background:#a4502f;border-radius:20px')}{pics}{ST(316+ih-215)}<div class="q"><b>★★★★★</b> "حلو اوي تسلم ايديكم"<small>تقييم عميل حقيقي</small></div>{BADGES}')
def D(h):
    ih = 720 if h==1350 else 1040
    css = f".hero{{position:absolute;top:250px;left:40px;right:40px;height:{ih}px;background-image:url('{SRC}/c29.png');background-position:center top}} h1{{position:absolute;top:128px;left:40px;right:40px;font-size:56px}} .s{{position:absolute;top:{250+ih+22}px;left:60px;right:60px;text-align:center;font-size:30px;font-weight:700}}"
    return page(h, css, f'<h1>جرّبها على <span class="acc">حيطتك</span> قبل ما تطلب</h1><div class="hero r"></div>{OFFER(250)}{ST(250+ih-215)}<div class="s">صوّر حيطتك على موقعنا وشوف اللوحة عليها</div>{BADGES}')
for n, fn in dict(A_room=A, B_quality=B, C_customers=C, D_try=D).items():
    for h, t in ((1350,'4x5'),(1920,'9x16')): open(f'{OUT}/{n}_{t}.html','w').write(fn(h))
