b='/home/claude/boat/'; cd=open('/home/claude/campus-drive/index.html').read()
def cut(s,a,z): i=s.index(a); return s[i:s.index(z,i+len(a))]
gfx=cut(cd,'// Shared graphics upgrades','</script>') if '// Shared graphics upgrades' in cd else cut(open('/home/claude/ft/rc_before.html').read(),'// Shared graphics upgrades','</script>')
bo=open(b+'boats.js').read(); people=cut(bo,'function canvasTex(','function buildRacer') if 'function buildRacer' in bo else ''
i=bo.index('function canvasTex('); j=bo.index('\n}\n',bo.index('function person(p, o)'))+3; people=bo[i:j]
js=open('derby.js').read().replace('/*PEOPLE*/',people)
css="""html,body{margin:0;height:100%;overflow:hidden;background:#9cc9ef;font-family:-apple-system,system-ui,"Segoe UI",Roboto,sans-serif;color:#fff}canvas{display:block}button{font:inherit;color:#fff;cursor:pointer}
.hud{position:fixed;z-index:5;display:none}body.playing .hud{display:flex}#top{top:calc(env(safe-area-inset-top) + 10px);left:calc(env(safe-area-inset-left) + 10px);gap:12px;align-items:baseline;background:rgba(12,28,44,.72);border-radius:14px;padding:8px 14px}#hS{font-size:24px;font-weight:900;color:#ffd23a}#hT{font-weight:700}#hF{font-weight:800;color:#ff9a4a}
#btns{top:calc(env(safe-area-inset-top) + 10px);right:calc(env(safe-area-inset-right) + 10px);gap:8px}#btns button{border:1px solid rgba(255,255,255,.22);background:rgba(12,28,44,.72);border-radius:12px;padding:9px 13px;font-weight:700}
#swing{right:calc(env(safe-area-inset-right) + 22px);bottom:calc(env(safe-area-inset-bottom) + 22px);width:128px;height:128px;border-radius:50%;border:4px solid rgba(255,255,255,.5);background:#e0352c;font-weight:900;font-size:24px;align-items:center;justify-content:center;touch-action:none;box-shadow:0 8px 22px rgba(0,0,0,.35)}#swing:active{transform:scale(.94)}
#msg{position:fixed;z-index:6;top:20%;left:0;right:0;text-align:center;font-weight:800;font-size:22px;white-space:pre-line;text-shadow:0 2px 10px rgba(0,0,0,.65);opacity:0;transition:opacity .2s;pointer-events:none;padding:0 16px}#msg.big{font-size:clamp(28px,6vw,54px);font-weight:900;color:#ffd23a;line-height:1.12}
.ov{position:fixed;inset:0;z-index:20;background:linear-gradient(rgba(8,20,32,.35),rgba(8,20,32,.72));overflow:auto;padding:calc(env(safe-area-inset-top) + 12px) 12px calc(env(safe-area-inset-bottom) + 12px);box-sizing:border-box;display:flex}.card{margin:auto;width:min(720px,100%);background:rgba(12,28,44,.9);border:1px solid rgba(255,255,255,.18);border-radius:20px;padding:20px;box-sizing:border-box}h1{margin:0;font-size:32px;font-weight:900}h1 span{color:#ffd23a}.row{display:flex;align-items:center;justify-content:space-between;gap:10px}h3{margin:14px 0 7px;font-size:13px;letter-spacing:.08em;text-transform:uppercase;opacity:.75}
.g{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:9px}#lR{grid-template-columns:repeat(3,1fr)}.opt{text-align:left;background:rgba(255,255,255,.08);border:2px solid transparent;border-radius:14px;padding:11px 12px}.opt.sel{border-color:#ffd23a;background:rgba(255,210,58,.14)}.opt b{font-size:16px}.opt i{float:right;font-style:normal;color:#ffd23a;font-size:14px}.opt small{display:block;opacity:.85;margin-top:3px;line-height:1.3;font-size:13px}.opt em{font-style:normal;color:#ffd23a;font-size:12px}
.go{width:100%;margin-top:14px;border:0;border-radius:14px;padding:15px;background:#ffd23a;color:#10202e;font-weight:900;font-size:20px;position:sticky;bottom:0}.how{font-size:13px;line-height:1.45;opacity:.85;margin:12px 0 0}#over .card{max-width:420px;text-align:center}#oS{font-size:40px;font-weight:900;color:#ffd23a;margin:4px 0}#oR{font-size:34px;letter-spacing:4px;color:#ffd23a}#oM{width:100%;margin-top:9px;padding:12px;border-radius:12px;border:1px solid rgba(255,255,255,.25);background:none;font-weight:700}#load{position:fixed;inset:0;z-index:40;display:flex;align-items:center;justify-content:center;background:#17445f;font-weight:800;font-size:20px}
@media(max-width:600px){h1{font-size:25px}.card{padding:15px}.g{grid-template-columns:1fr 1fr}.opt{padding:9px 10px}.opt b{font-size:14px}.opt small{font-size:11.5px}.opt i{float:none;display:block;font-size:12px}#swing{width:112px;height:112px;right:calc(50% - 56px)}#hF{font-size:12px}}@media(max-height:500px){h1{font-size:22px}.card{padding:12px 14px}h3{margin:8px 0 5px}.opt small{font-size:11.5px}#swing{width:104px;height:104px}#msg{top:15%}#mR{grid-template-columns:repeat(4,1fr)}.opt i{float:none;display:block;font-size:12px}.opt b{font-size:14px}.how{display:none}}"""
html=f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover">
<meta name="apple-mobile-web-app-capable" content="yes"><meta name="theme-color" content="#17445f">
<title>Home Run Derby</title>
<style>{css}</style></head><body>
<div id="load">Mowing the outfield…</div>
<div class="hud" id="top"><span id="hS">0 HR</span><span id="hT"></span><span id="hF"></span></div>
<div class="hud" id="btns"><button id="bS">🔊</button><button id="bM">☰ Menu</button></div>
<button class="hud" id="swing">SWING</button><div id="msg"></div>
<div class="ov" id="menu"><div class="card"><div class="row"><h1>Home Run <span>Derby</span></h1><b id="tot"></b></div>
<h3>Pick a game</h3><div class="g" id="mR"></div><h3>Pitching</h3><div class="g" id="lR"></div><button class="go" id="go">Play ball!</button>
<p class="how"><b>Phone:</b> tap SWING, or anywhere on the field, when the ring closes on the ball. On Pro, drag to aim. <b>Computer:</b> Space or click. <b>Controller:</b> A or a trigger swings, the stick aims on Pro. Swing early to pull it to left field, late to push it right.</p></div></div>
<div class="ov" id="over" style="display:none"><div class="card"><div id="oT"></div><div id="oS"></div><div id="oR"></div><div id="oN"></div><button class="go" id="again">Play again</button><button id="oM">Change game</button></div></div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
<script>
{gfx}</script>
<script>
{open(b+'phone.js').read()}{open(b+'pad.js').read().replace('var PAD = ','var GPAD = ')}</script>
<script>
{js}</script></body></html>
"""
open('site/index.html','w').write(html); open('all.js','w').write(js); print(len(html))
