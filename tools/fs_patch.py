"""One-off patch: adds the fullscreen button (kept for history)."""
import os
P = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src', 'game.html')
g = open(P, encoding='utf-8').read()
def rep(a, b):
    global g
    assert a in g, 'MISSING: ' + a[:90]
    g = g.replace(a, b, 1)

# home-screen web-app mode (the only way to hide the address bar on iPhone)
rep('<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover">',
    '<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover">\n'
    '<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="mobile-web-app-capable" content="yes">\n'
    '<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">\n<meta name="apple-mobile-web-app-title" content="Gazino Gecesi">\n'
    '<meta name="theme-color" content="#000000">')
rep("  @media (orientation:portrait){#hint{display:block}}",
    "  @media (orientation:portrait){#hint{display:block}}\n  :fullscreen #hint,:-webkit-full-screen #hint{display:none}\n  :fullscreen body,:-webkit-full-screen body{background:#000}")

# three buttons, spaced for fingers
rep("const TOG = [{ k: 'music', x: W - 98, y: 112, icon: '♫', label: 'MÜZİK' }, { k: 'sfx', x: W - 40, y: 112, icon: '🔊', label: 'EFEKT' }];",
r"""const TOG = [{ k: 'fs', x: W - 176, y: 112, label: 'TAM EKRAN' }, { k: 'music', x: W - 108, y: 112, icon: '♫', label: 'MÜZİK' }, { k: 'sfx', x: W - 40, y: 112, icon: '🔊', label: 'EFEKT' }];
// ---------- fullscreen ----------
function isFs() { return !!(document.fullscreenElement || document.webkitFullscreenElement || navigator.standalone || matchMedia('(display-mode: standalone)').matches); }
function canFs() { const el = document.documentElement; return !!(el.requestFullscreen || el.webkitRequestFullscreen); }
let toast = null;
function showToast(lines, t = 5) { toast = { lines, t }; }
const IOS_TIP = ['iPhone’da tarayıcı tam ekranı desteklemiyor 😔', 'Safari’de  Paylaş ⬆️  →  “Ana Ekrana Ekle”', 'Oyunu ana ekrandaki simgeden açınca adres çubuğu olmadan tam ekran açılır.'];
function toggleFs() {
  const el = document.documentElement;
  if (document.fullscreenElement || document.webkitFullscreenElement) { (document.exitFullscreen || document.webkitExitFullscreen).call(document); return; }
  if (navigator.standalone || matchMedia('(display-mode: standalone)').matches) { showToast(['Zaten tam ekrandasın 👍'], 2); return; }
  const req = el.requestFullscreen || el.webkitRequestFullscreen;
  if (!req) { showToast(IOS_TIP, 7); return; }
  try {
    const p = req.call(el, { navigationUI: 'hide' });
    const lock = () => { try { screen.orientation && screen.orientation.lock && screen.orientation.lock('landscape').catch(() => {}); } catch (e) {} };
    if (p && p.then) p.then(lock).catch(() => showToast(IOS_TIP, 7)); else lock();
  } catch (e) { showToast(IOS_TIP, 7); }
}
function drawFsIcon(x, y, on) {   // corner brackets: outward = enter, inward = exit
  ctx.save(); ctx.strokeStyle = '#fff'; ctx.lineWidth = 3.5; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  const a = 11, b = 5, inw = on;
  for (const [sx, sy] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) {
    const cx = x + sx * a, cy = y + sy * a; ctx.beginPath();
    if (!inw) { ctx.moveTo(cx, cy - sy * b * -1 - sy * 0); ctx.moveTo(cx - sx * b, cy); ctx.lineTo(cx, cy); ctx.lineTo(cx, cy - sy * b); }
    else { const ix = x + sx * 4, iy = y + sy * 4; ctx.moveTo(ix + sx * b, iy); ctx.lineTo(ix, iy); ctx.lineTo(ix, iy + sy * b); }
    ctx.stroke();
  }
  ctx.restore();
}
function drawToast(dt) {
  if (!toast) return; toast.t -= dt; if (toast.t <= 0) { toast = null; return; }
  ctx.save(); ctx.globalAlpha = Math.min(1, toast.t * 2);
  const h = 40 + toast.lines.length * 38, y0 = H - 40 - h;
  ctx.fillStyle = 'rgba(8,4,18,0.92)'; rr(140, y0, W - 280, h, 18); ctx.fill(); ctx.strokeStyle = '#5cf2ff'; ctx.lineWidth = 3; ctx.stroke();
  toast.lines.forEach((ln, i) => txt(ln, W / 2, y0 + 38 + i * 38, i === 0 ? 28 : 24, i === 0 ? '#ffe14d' : '#fff', SANS, 'center', 0, i === 0 ? '900' : '700'));
  ctx.restore();
}""")
# draw: fullscreen button uses its own icon/state
rep("""  for (const b of TOG) {
    const on = OPT[b.k];""", """  for (const b of TOG) {
    if (b.k === 'fs') {
      const on = isFs();
      ctx.save(); ctx.globalAlpha = 0.9; ctx.beginPath(); ctx.arc(b.x, b.y, 24, 0, 7); ctx.fillStyle = 'rgba(8,4,18,0.75)'; ctx.fill();
      ctx.lineWidth = 3; ctx.strokeStyle = on ? '#ffe14d' : '#5cf2ff'; ctx.stroke(); ctx.restore();
      drawFsIcon(b.x, b.y, on);
      ctx.save(); ctx.globalAlpha = 0.85; ctx.font = `800 11px ${SANS}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = '#cfe'; ctx.fillText(on ? 'ÇIK' : b.label, b.x, b.y + 36); ctx.restore();
      continue;
    }
    const on = OPT[b.k];""")
# hit test: fullscreen must run on pointerup (touch only grants permission on release)
rep("""  for (const b of TOG) if (Math.hypot(x - b.x, y - b.y) < 38) { setOpt(b.k); if (b.k === 'sfx' && OPT.sfx) SFX.tap(); return true; }""",
    """  for (const b of TOG) if (Math.hypot(x - b.x, y - b.y) < 33) {
    if (b.k === 'fs') { fsPending = true; return true; }
    setOpt(b.k); if (b.k === 'sfx' && OPT.sfx) SFX.tap(); return true;
  }""")
rep("cv.addEventListener('pointerdown', e => {", """let fsPending = false;
addEventListener('pointerup', () => {
  if (AC && AC.state === 'suspended') AC.resume();      // phones only unlock audio when the finger lifts
  if (fsPending) { fsPending = false; toggleFs(); }
});
cv.addEventListener('pointerdown', e => {""")
rep("  if (e.key === 'm' || e.key === 'M') { initAudio(); setOpt('music'); return; }",
    "  if (e.key === 'f' || e.key === 'F') { toggleFs(); return; }\n  if (e.key === 'm' || e.key === 'M') { initAudio(); setOpt('music'); return; }")
rep("  drawToggles();", "  drawToggles();\n  drawToast(dt);")
open(P, 'w', encoding='utf-8').write(g)
print('ok')
