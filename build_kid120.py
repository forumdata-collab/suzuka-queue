# -*- coding: utf-8 -*-
"""鈴鹿モートピア 小童 <120cm 攻略頁生成器 → suzuka-map/site/kid120.html"""
import json, urllib.request, html, datetime, os

SRC = json.load(urllib.request.urlopen(urllib.request.Request(
    'https://suzuka.we1co.me/data/suzuka.json', headers={'User-Agent': 'Mozilla/5.0'})))

# (no, live nameZh, 官方乘車條件原文, 判定, zone)
# 判定: ok=可單獨 / acc=需13歲以上(中學生)陪同 / cond=條件式 / no=不可
R = [
 ('①','酷奇拉駕校','0歲〜4歲能自行坐直者需由中學生以上陪同；5歲以上可單獨使用','ok','A'),
 ('②','滴答電車','0歲〜6歲的未就學兒童需有中學生以上陪同；小學一年級以上可單獨使用','ok','A'),
 ('③','測試飛行員','2歲〜3歲需有中學生以上陪同；4歲以上可單獨使用','ok','A'),
 ('④','小小挖掘機','0歲〜2歲需有中學生以上陪同；3歲以上可單獨使用','ok','A'),
 ('⑤','小小巡邏隊','3歲以上可單獨使用','ok','A'),
 ('⑥','小小獎杯賽','3歲〜6歲的未就學兒童需有中學生以上陪同；小學一年級以上可單獨使用','ok','A'),
 ('⑦','飄飄熱氣球','0歲〜6歲的未就學兒童需有中學生以上陪同；小學一年級以上可單獨使用','ok','A'),
 ('⑧','小小遊行隊','0歲〜4歲需有中學生以上陪同；5歲以上可單獨使用','ok','B'),
 ('⑨','駕照中心','發行ライセンス卡（駕照卡）；乘過設施會蓋章','ok','A'),
 ('⑩','嗡嗡蜜蜂','0-6歲可自行坐直之未就學兒童需由中學生以上陪同；小一以上可單獨；每台車最多 2 名成人','ok','B'),
 ('⑪','綺拉拉的花車','0歲〜6歲的未就學兒童需有中學生以上陪同；小學一年級以上可單獨使用','ok','B'),
 ('⑫','點點蝸牛','0-6歲可自行坐直之未就學需陪同；小一以上可單獨；僅限能正常繫上安全桿者','ok','B'),
 ('⑬','菜園迷宮','3歲〜6歲未就學需陪同；小一以上可單獨；0-2歲可用嬰幼兒專區；滑梯限重 90kg','ok','B'),
 ('⑭','進化越野-X','2歲〜小學2年級需有中學生以上陪同；小學3年級以上可單獨使用','acc','C'),
 ('⑮','夢想卡丁-R','滿 9 歲且身高超過 120 公分','no','C'),
 ('⑯','節能競賽-1（ene-1）','2歲〜小學2年級需有中學生以上陪同；小學3年級以上可單獨使用','acc','C'),
 ('⑰','特技摩托車','（越野摩托）兒童摩托訓練營 A 級駕照的小一以上，或能騎無輔助輪自行車的小三以上','cond','C'),
 ('⑱','兒童摩托車訓練','能騎乘無輔助輪自行車的 3 歲以上（只練無踏板車／仍在輔助輪階段不可）','cond','C'),
 ('⑲','職業小摩托','3歲以上可單獨使用','ok','C'),
 ('⑳','牌照中心','發行駕照卡、A 級證照考核','ok','C'),
 ('㉑','冒險駕駛','（冒險過山車）身高需 100 公分以上；0-6歲未就學需陪同','ok','D'),
 ('—','險境冒險船','2歲〜小二需陪同；小三以上可單獨（今日官方運休）','susp','D'),
 ('㉒','煙霧衝刺冒險','0歲〜6歲未就學需有中學生以上陪同；小一以上可單獨（室內射擊）','ok','D'),
 ('㉔','空中鞦韆','3歲〜4歲需有中學生以上陪同；5歲以上可單獨使用','ok','D'),
 ('㉕','險峰過山車','身高需達 120 公分以上','no','D'),
 ('㉗','賽車場摩天輪','0歲〜6歲未就學需陪同；小一以上可單獨使用','ok','E'),
 ('㉙','GP摩托過山車','身高需達 120 公分以上','no','E'),
 ('㉚','決鬥GP','身高需達 120 公分以上','no','E'),
 ('㉛','摩托賽車戰士','兒童摩托訓練營 A 級證照且滿 6 歲，或能騎無輔助輪自行車的小三以上','cond','E'),
 ('—','卡丁車競速者','滿 9 歲且身高達 130 公分以上（不在即時等候名單，需現場確認）','no','E'),
 ('—','賽道挑戰者','2歲〜小二需陪同同乘；小三以上需陪同駕駛；小五以上可單獨（EV 體驗，另購票）','acc','E'),
]

ZONES = {
 'A': ('プッチタウン（園區北）', '幼兒駕駛城：駕校、電車、熱氣球、獎杯賽'),
 'B': ('東側・プッチタウン外圍', '遊行隊、蜜蜂、花車、蝸牛、菜園迷宮'),
 'C': ('ピピラのモトフィールド ＋ モトフィールド', '越野、ene-1、職業小摩托、兒童摩托訓練營'),
 'D': ('バットのアドベンチャーヴィレッジ（東）', '室內射擊、冒險過山車、空中鞦韆'),
 'E': ('GPフィールド（南西）', '摩天輪、GP 過山車、決鬥 GP、摩托賽車戰士'),
}

live = {a.get('nameZh') or a['name']: a for a in SRC['attractions']}

def badge(v):
    return {'ok': ('ok', '可單獨'), 'acc': ('acc', '需 13 歲以上陪同'),
            'cond': ('cond', '條件式'), 'no': ('no', '不可乘'),
            'susp': ('susp', '今日運休')}[v]

rows = []
SVC = {'駕照中心', '牌照中心'}
for no, name, cond, v, z in R:
    cls, label = badge(v)
    a = live.get(name, {})
    wait = a.get('wait')
    mins = a.get('rideMin') or ''
    rows.append(dict(no=no, name=name, cond=cond, cls=cls, label=label, zone=z,
                     wait=(-1 if wait is None else wait), mins=mins, live=bool(a)))

cnt = {k: sum(1 for r in rows if r['cls'] == k and r['name'] not in SVC) for k in ('ok', 'acc', 'cond', 'no', 'susp')}
now = datetime.datetime.utcnow() + datetime.timedelta(hours=9)

zone_html = []
for z, (zn, zd) in ZONES.items():
    items = [r for r in rows if r['zone'] == z]
    lis = ''.join(
        f'<li class="r {r["cls"]}" data-name="{html.escape(r["name"])}">'
        f'<span class="no">{r["no"]}</span><span class="nm">{html.escape(r["name"])}'
        f'<em>{html.escape(r["cond"])}</em></span>'
        f'<span class="tag {r["cls"]}">{r["label"]}</span>'
        f'<span class="wt" data-wt="{r["wait"]}">{("—" if r["wait"] < 0 else str(r["wait"])+"分")}</span>'
        f'<span class="mn">{html.escape(r["mins"])}</span></li>' for r in items)
    zone_html.append(f'<section class="zone"><h3>{z}　{zn}</h3><p class="zd">{zd}</p>'
                     f'<ul class="rides">{lis}</ul></section>')

table_rows = ''.join(
    f'<tr class="{r["cls"]}"><td>{r["no"]} {html.escape(r["name"])}</td>'
    f'<td>{html.escape(r["cond"])}</td><td class="c"><span class="tag {r["cls"]}">{r["label"]}</span></td></tr>'
    for r in rows)

HTML = f'''<!DOCTYPE html>
<html lang="zh-HK"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="鈴鹿賽車場モートピア：小童未夠 120cm（6 歲・小一）可玩設施清單、需陪同設施、身高不可玩設施、分區路線與即時等候時間。依官方乘車條件整理。">
<title>鈴鹿モートピア｜未夠 120cm 小童攻略</title>
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><rect width='32' height='32' rx='6' fill='%23dc2626'/><path d='M6 21h20l-3-8H9z' fill='%23fff'/></svg>">
<style>
:root{{--bg:#0f172a;--card:#1e293b;--card2:#24334a;--text:#e2e8f0;--sub:#94a3b8;--green:#22c55e;--amber:#f59e0b;--red:#ef4444;--blue:#3b82f6;--border:#334155;--accent:#dc2626}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans TC","Noto Sans JP",system-ui,sans-serif;background:var(--bg);color:var(--text);line-height:1.6;padding:0 0 40px;-webkit-text-size-adjust:100%}}
.wrap{{max-width:900px;margin:0 auto;padding:0 14px}}
header{{padding:18px 0 12px;border-bottom:1px solid var(--border)}}
h1{{font-size:1.12rem;font-weight:700;display:flex;gap:8px;align-items:center;flex-wrap:wrap}}
h1 .flag{{width:16px;height:11px;background:linear-gradient(180deg,var(--accent) 0 55%,#fff 55% 100%);border-radius:2px;flex:none;box-shadow:0 0 0 1px var(--border)}}
h1 small{{font-size:.66rem;color:var(--sub);font-weight:400}}
.sub{{font-size:.78rem;color:var(--sub);margin-top:6px}}
.sub b{{color:var(--text)}}
.tiles{{display:grid;grid-template-columns:repeat(auto-fit,minmax(96px,1fr));gap:8px;margin:14px 0}}
.tile{{background:var(--card);border:1px solid var(--border);border-radius:11px;padding:9px 11px;text-align:center}}
.tile b{{display:block;font-size:1.3rem;font-variant-numeric:tabular-nums}}
.tile span{{font-size:.65rem;color:var(--sub)}}
.tile.ok b{{color:var(--green)}} .tile.acc b{{color:var(--amber)}} .tile.no b{{color:var(--red)}} .tile.susp b{{color:var(--sub)}}
h2{{font-size:.9rem;font-weight:600;margin:22px 0 8px;padding-left:9px;border-left:3px solid var(--accent)}}
p.lead{{font-size:.8rem;color:var(--sub);margin:6px 0 12px}}
.zone{{background:var(--card);border:1px solid var(--border);border-radius:12px;padding:12px 13px;margin:10px 0}}
.zone h3{{font-size:.82rem;font-weight:600}}
.zd{{font-size:.68rem;color:var(--sub);margin:3px 0 8px}}
ul.rides{{list-style:none}}
ul.rides li.r{{display:grid;grid-template-columns:26px 1fr auto auto;gap:6px;align-items:start;padding:7px 0;border-top:1px dashed var(--border);font-size:.78rem}}
ul.rides li.r:first-child{{border-top:none}}
.no{{color:var(--sub);font-size:.72rem}}
.nm em{{display:block;font-style:normal;font-size:.67rem;color:var(--sub);line-height:1.35;margin-top:2px}}
.tag{{font-size:.62rem;padding:1px 7px;border-radius:999px;white-space:nowrap;border:1px solid transparent}}
.tag.ok{{background:rgba(34,197,94,.16);color:#86efac;border-color:rgba(34,197,94,.4)}}
.tag.acc{{background:rgba(245,158,11,.14);color:#fcd34d;border-color:rgba(245,158,11,.4)}}
.tag.cond{{background:rgba(59,130,246,.14);color:#93c5fd;border-color:rgba(59,130,246,.4)}}
.tag.no{{background:rgba(239,68,68,.14);color:#fca5a5;border-color:rgba(239,68,68,.4)}}
.tag.susp{{background:rgba(148,163,184,.14);color:#cbd5e1;border-color:rgba(148,163,184,.4)}}
.wt{{font-variant-numeric:tabular-nums;font-size:.75rem;color:var(--amber);text-align:right;min-width:40px}}
.mn{{font-size:.62rem;color:var(--sub);text-align:right;min-width:38px}}
.tw{{overflow-x:auto}}
table{{width:100%;border-collapse:collapse;font-size:.74rem}}
th,td{{padding:6px 7px;border-bottom:1px solid var(--border);text-align:left;vertical-align:top}}
th{{color:var(--sub);font-weight:500;font-size:.68rem}}
td.c{{text-align:center}}
tr.no td{{color:var(--sub)}}
ol.plan{{margin:8px 0 0 18px;font-size:.79rem}}
ol.plan li{{margin:7px 0}}
ol.plan b{{color:#fff}}
.tips{{background:var(--card2);border:1px solid var(--border);border-radius:12px;padding:12px 14px;margin:12px 0}}
.tips h3{{font-size:.8rem;margin-bottom:6px}}
.tips ul{{margin-left:16px;font-size:.77rem;color:#cbd5e1}}
.tips li{{margin:5px 0}}
.note{{font-size:.68rem;color:var(--sub);margin-top:10px}}
a{{color:#93c5fd}}
footer{{margin-top:24px;padding-top:12px;border-top:1px solid var(--border);font-size:.68rem;color:var(--sub)}}
@media(max-width:520px){{
 ul.rides li.r{{grid-template-columns:22px 1fr;grid-template-areas:"no nm" ". meta"}}
 .wt,.mn{{grid-area:meta}}
}}
</style></head><body>
<div class="wrap">
<header>
<h1><span class="flag"></span>鈴鹿モートピア　未夠 120cm 小童攻略 <small>6 歲・小一</small></h1>
<p class="sub">今日 <b id="today">{now.strftime('%Y-%m-%d')}（JST）</b>　園區 <b>{SRC['park']['hoursOpen']}–{SRC['park']['hoursClose']}</b>　資料：官方「乘車條件」＋本站即時等候（每 5 分鐘更新）</p>
</div>
<div class="wrap">
<div class="tiles">
<div class="tile ok"><b>{cnt['ok']}</b><span>可單獨乘</span></div>
<div class="tile acc"><b>{cnt['acc']}</b><span>需大人陪</span></div>
<div class="tile cond"><b>{cnt['cond']}</b><span>條件式</span></div>
<div class="tile no"><b>{cnt['no']}</b><span>身高不可乘</span></div>
<div class="tile susp"><b>{cnt['susp']}</b><span>今日運休</span></div>
</div>
<p class="lead">判定基準：<b>6 歲．小學一年級．身高 100–119cm</b>。身高門檻 120cm 的 5 項一律不可乘；「需大人陪」＝要有 13 歲以上（中學生）同行者，家長可以。若小朋友仲未入小一（未就學），下面標「可單獨」的會變成需陪同。</p>

<h2>一、按園區分：邊啲玩得、邊啲唔好排</h2>
<p class="lead">等候時間為載入時即時值，頁面每 60 秒自動更新。</p>
{''.join(zone_html)}

<h2>二、剩餘時間路線（3 小時版）</h2>
<ol class="plan">
<li><b>GP フィールド（南西）</b>：賽車場摩天輪（12 分鐘、可望整條賽道）→ 跳過 GP 過山車／決鬥 GP（120cm）。</li>
<li><b>バットのアドベンチャーヴィレッジ（東）</b>：煙霧衝刺冒險（室內、雨天首選）→ 冒險過山車（身高 100cm 以上可乘）→ 空中鞦韆（5 歲以上可單獨）。</li>
<li><b>ピピラのモトフィールド</b>：職業小摩托（3 歲以上可單獨）→ 兒童摩托車訓練營（能騎無輔助輪自行車就可，會考 A 級駕照）→ 有 A 級駕照即解鎖越野摩托／摩托賽車戰士。</li>
<li><b>プッチタウン（北）</b>：駕照中心蓋章 → 酷奇拉駕校、滴答電車、飄飄熱氣球、小小獎杯賽，一次過掃完。</li>
<li><b>東側</b>：嗡嗡蜜蜂、綺拉拉的花車、點點蝸牛、菜園迷宮（室內外混合），閉園前 30 分鐘折返。</li>
</ol>
<p class="note">順序可按你當時位置調整；同一區內步行 1–3 分鐘，跨區 6–10 分鐘。</p>

<h2>三、完整乘車條件（官方原文）</h2>
<div class="tw"><table><thead><tr><th>設施</th><th>官方乘車條件</th><th>判定</th></tr></thead><tbody>{table_rows}</tbody></table></div>

<div class="tips"><h3>現場貼士</h3>
<ul>
<li>3 歲以上要護照或單項票；パークパスポート已包全部設施，唔使逐項買。</li>
<li>入園先去「駕照中心」拿ライセンス卡：乘設施會蓋章，是這園的招牌玩法，離園前可換紀念品。</li>
<li>「兒童摩托訓練營」要能騎無輔助輪自行車；只騎輔助輪或平衡車唔可以。過關有 A 級駕照，即時解鎖越野摩托（小一以上）同摩托賽車戰士（6 歲以上）。</li>
<li>冒險過山車門檻 100cm；如果小朋友 100–119cm，這是唯一玩得到的過山車。</li>
<li>今日有雨：優先 煙霧衝刺冒險（室內）、Honda RACING Gallery 展館；プッチタウン 多數戶外。</li>
<li>閉園 17:00，16:40 前離開園區往白子駅；巴士班次疏，趕不上就的士（約 20 分、¥2,300–2,600）。</li>
</ul></div>

<footer>
資料來源：鈴鹿賽車場官方「乗車条件」（zh-tw／ja，2026-10-21 讀取）、本站即時等候 JSON。條件以現場告示及工作人員指示為準。非官方頁面。
</footer>
</div>
<script>
(function(){{
  var els=[].slice.call(document.querySelectorAll('.wt'));
  async function refresh(){{
    try{{
      var r=await fetch('data/suzuka.json?cb='+Date.now(),{{cache:'no-store'}});
      var d=await r.json();
      var m={{}};(d.attractions||[]).forEach(function(a){{m[a.nameZh||a.name]=a.wait;}});
      els.forEach(function(e){{
        var li=e.closest('li'); if(!li) return;
        var nm=li.getAttribute('data-name'); var w=m[nm];
        if(w===undefined) return;
        e.textContent=(w===null?'—':w+'分');
      }});
      var t=document.getElementById('today'); if(t) t.textContent=d.park.date+'（JST）';
    }}catch(err){{}}
  }}
  refresh(); setInterval(refresh,60000);
}})();
</script>
</body></html>'''

out = '/home/ubuntu/suzuka-map/site/kid120.html'
open(out, 'w', encoding='utf-8').write(HTML)
print('wrote', out, len(HTML), 'bytes')
print('counts', cnt, 'rows', len(rows))
missing = [a.get('nameZh') for a in SRC['attractions'] if a.get('nameZh') not in [r[1] for r in R]]
print('live rides not in guide:', missing)
