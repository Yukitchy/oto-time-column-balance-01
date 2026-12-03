import json,html
D=json.load(open('data.json'));E=html.escape
def fmt(t):t=int(t);return f"{t//60}:{t%60:02d}"
V=[("0","現状（比較用）","左84pxを時刻だけが占有","時刻は左カラム固定（今の画面）"),
("1","見出しに同居","時刻を見出しの頭に小さく置く","時刻が見出しの行頭に。縦の場所は増えない"),
("2","上のチップ","見出しの上に小さな時刻チップ","▶ 0:30 の丸チップ＋章番号。本文は全幅"),
("3","見出し下に1行","「1/9・▶0:30」を見出し下に統合","章番号と時刻を1行にまとめ、淡く小さく"),
("4","極細の目盛り","左28pxだけ残して縦の目盛りに","現行の位置関係を残したまま幅だけ削る"),
("5","再生中だけ","今の章だけ時刻を出し、他は畳む","他の章は見出しだけ。見出しタップで再生")]
def frame(k):
    s=[]
    for i,c in enumerate(D['ch']):
        now=' now' if i==1 else ''
        t=fmt(c['t']);n=f"{i+1}/{D['n']}"
        tb=f'<button class="tm" data-t="{t}">{t}</button>'
        h=E(c['title'])
        if k=='0':head=f'{tb}<div><h4>{h}<small>{n}</small></h4>BODY</div>'
        elif k=='1':head=f'<div><h4><button class="tm" data-t="{t}">{t}</button> {h}</h4>BODY</div>'
        elif k=='2':head=f'<div><div class="chip"><button class="tm" data-t="{t}">▶ {t}</button><small>{n}</small></div><h4>{h}</h4>BODY</div>'
        elif k=='3':head=f'<div><h4>{h}</h4><div class="mt"><span>{n}</span> · <button class="tm" data-t="{t}">▶ {t}</button></div>BODY</div>'
        elif k=='4':head=f'<button class="tm v" data-t="{t}">{t}</button><div><h4>{h}<small>{n}</small></h4>BODY</div>'
        else:
            tm=f'<div class="chip"><button class="tm" data-t="{t}">▶ 再生中 {t}</button><small>{n}</small></div>' if now else ''
            head=f'<div>{tm}<h4 data-t="{t}">{h}{"" if now else f"<small>{n}</small>"}</h4>BODY</div>'
        body=''.join(f'<div class="cp"><div class="ph"><button class="pp">＋ポピ</button></div><p>{E(p)}</p></div>' for p in c['paras'])
        s.append(f'<section class="c{now}">{head.replace("BODY",body)}</section>')
    return f'<div class="ph-frame v{k}">{"".join(s)}</div>'
cards=''.join(f'''<article><div class="hd"><b>{n if n!="0" else "今"}</b><div><h2>{E(nm)}</h2><p>{E(one)}</p></div></div>
<div class="bw">本文の幅 <strong data-w></strong><span data-d></span></div>{frame(n)}<p class="ds">{E(det)}</p></article>''' for n,nm,one,det in V)
T="公開待ちコックピット 章立ての時刻表示5案"
page=f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>{T} | 見比べボード</title>
<meta property="og:title" content="{T}"><meta property="og:description" content="時刻だけで左カラムを使い切っていた章立てを、本文が広がる5通りに。スマホ幅(375px)の実物モック。">
<meta property="og:type" content="website"><meta property="og:url" content="https://yukitchy.github.io/oto-time-column-balance-01/"><meta property="og:image" content="https://yukitchy.github.io/oto-time-column-balance-01/og.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Crect width='16' height='16' fill='%23111'/%3E%3Cpath d='M5 3l8 5-8 5z' fill='%233F6E1E'/%3E%3C/svg%3E">
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@500;700;800&family=Noto+Sans+JP:wght@400;500;700;900&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box;min-width:0}}:root{{--bg:#F7F5F3;--ink:#111;--ch:#222;--gr:#6A6559;--sm:#E2E2E2;--g:#3F6E1E;--gl:#E4EDD9}}
body{{margin:0;background:#F3F1EC;color:#151413;font:15px/1.7 "Noto Sans JP",sans-serif}}button{{font:inherit;color:inherit;background:none;border:0;padding:0;cursor:pointer}}
.w{{max-width:1500px;margin:0 auto;padding:0 20px 60px}}header{{padding:28px 0 18px;border-bottom:4px solid #151413}}
h1{{font:900 clamp(24px,4vw,38px)/1.25 "Noto Sans JP";margin:0 0 10px}}header p{{margin:0;max-width:760px;font-size:14px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(340px,1fr));gap:34px 26px;padding-top:26px}}
.hd{{display:flex;gap:12px;align-items:flex-end;margin-bottom:8px}}.hd b{{font:800 52px/.8 "Inter Tight";color:var(--g)}}.hd h2{{font:900 19px/1.3 "Noto Sans JP";margin:0}}.hd p{{margin:2px 0 0;font-size:13px;color:var(--gr)}}
.bw{{font-size:13px;margin:0 0 8px}}.bw strong{{font:800 20px "Inter Tight"}}.bw [data-d]{{margin-left:8px;font-weight:700;color:var(--g)}}
.ds{{font-size:13px;color:var(--gr);margin:8px 0 0}}
/* ここから本番の章立てCSSに合わせたモック（スマホ幅375px固定） */
.ph-frame{{width:375px;max-width:100%;background:var(--bg);border:2px solid var(--ink);padding:14px;font:15px/1.7 "Inter Tight","Noto Sans JP",sans-serif;color:var(--ch)}}
.c{{display:grid;grid-template-columns:84px 1fr;gap:14px;margin-top:26px;border-top:2px solid var(--ink);padding-top:12px}}.c:first-child{{margin-top:0}}
.c h4{{margin:0;font:800 19px/1.5 "Noto Sans JP";color:var(--ink);cursor:pointer}}.c h4 small{{font:500 12px "Inter Tight";color:var(--gr);margin-left:8px}}
.tm{{font-variant-numeric:tabular-nums;font-weight:700;color:var(--g);font-size:14px;text-align:left;align-self:start;padding-top:6px}}.tm:hover{{text-decoration:underline}}
.cp{{padding:10px 0;border-bottom:1px solid var(--sm)}}.cp p{{margin:0;font-size:16px;line-height:1.95}}
.ph{{margin-bottom:2px}}.pp{{font-size:12px;color:var(--gr);border:1px solid var(--sm);border-radius:99px;padding:0 9px;background:#fff}}
.c.now{{background:#FFFDF0;box-shadow:-8px 0 0 #FFFDF0,8px 0 0 #FFFDF0}}
.v1 .c,.v2 .c,.v3 .c,.v5 .c{{grid-template-columns:1fr}}
.v1 h4 .tm{{font:700 13px "Inter Tight";padding:2px 7px;background:var(--gl);border-radius:4px;vertical-align:3px;margin-right:2px}}
.chip{{display:flex;align-items:center;gap:8px;margin-bottom:2px}}.chip .tm{{padding:1px 10px;background:var(--gl);border-radius:99px;font-size:13px}}.chip small{{font-size:12px;color:var(--gr)}}
.mt{{font-size:12px;color:var(--gr);margin:0 0 2px}}.mt .tm{{font-size:12px;padding:0;color:var(--gr)}}.mt .tm:hover{{color:var(--g)}}
.v4 .c{{grid-template-columns:28px 1fr;gap:10px}}.v4 .tm.v{{writing-mode:vertical-rl;letter-spacing:.04em;font-size:13px;padding:2px 0;border-left:2px solid var(--g);padding-left:7px;height:max-content}}
.v5 .c:not(.now) h4{{font-size:17px;font-weight:700}}
.toast{{position:fixed;left:50%;bottom:20px;transform:translateX(-50%);background:var(--ink);color:#fff;padding:8px 16px;font-size:14px;opacity:0;transition:opacity .2s;pointer-events:none}}.toast.on{{opacity:1}}
</style></head><body><div class="w"><header><h1>{T}</h1>
<p>章の頭の「0:30」のためだけに、左84pxを使っていました。スマホ幅(375px)では画面の約4分の1です。時刻の置き方を変え、本文を広げた5案です。どの案も時刻をタップするとその位置から再生できます（ここではメッセージが出ます）。中身は#153の実際の章です。</p></header>
<div class="grid">{cards}</div></div><div class="toast" id="t"></div>
<script>
document.addEventListener('click',e=>{{const b=e.target.closest('[data-t]');if(!b)return;const t=document.getElementById('t');t.textContent=b.dataset.t+' から再生します';t.classList.add('on');clearTimeout(t._);t._=setTimeout(()=>t.classList.remove('on'),1400)}});
function meas(){{const ws=[...document.querySelectorAll('article')].map(a=>Math.round(a.querySelector('.cp p').getBoundingClientRect().width));
document.querySelectorAll('article').forEach((a,i)=>{{a.querySelector('[data-w]').textContent=ws[i]+'px';if(i)a.querySelector('[data-d]').textContent='現状比 +'+(ws[i]-ws[0])+'px（'+Math.round((ws[i]/ws[0]-1)*100)+'%増）'}})}}
document.fonts.ready.then(meas);addEventListener('load',meas);
</script></body></html>'''
open('index.html','w').write(page)
