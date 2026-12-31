"""Usage: python3 tools/make_loops.py [raw_audio_folder]   (needs ffmpeg + numpy)
Turn the uploaded tracks into seamless loops + trimmed jingles for the game.
Each loop file = [pre-roll | loop body | post-roll]; the game loops between pre and pre+L,
so encoder/decoder delay can't cause a gap (the audio either side of both points is identical)."""
import subprocess, json, numpy as np, os, sys
SR = 44100
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'assets', 'audio') + '/'
# put the raw Suno / Stable Audio downloads in this folder (or pass it as the first argument)
S = (sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'sources', 'audio')).rstrip('/') + '/'
def load(f):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
def save(x, name, kbps):
    tmp = '/tmp/' + name + '.f32'
    x.astype(np.float32).tofile(tmp)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', tmp,
                    '-c:a', 'libmp3lame', '-b:a', f'{kbps}k', OUT + name + '.mp3'], check=True)
def loudnorm(x, target_db):
    rms = np.sqrt(np.mean(x ** 2)); g = 10 ** (target_db / 20) / max(rms, 1e-9)
    y = x * g; peak = np.max(np.abs(y))
    return y / peak * 0.97 if peak > 0.97 else y
meta = {}
def make_loop(src, name, a, b, cf, target, kbps, roll=0.5):
    x = load(src); A, B, C, R = int(a * SR), int(b * SR), int(cf * SR), int(roll * SR)
    body = x[A:B - C].copy()
    t = np.linspace(0, np.pi / 2, C)[:, None]
    body[:C] = x[A:A + C] * np.sin(t) + x[B - C:B] * np.cos(t)       # equal-power crossfade tail -> head
    body = loudnorm(body, target)
    full = np.concatenate([body[-R:], body, body[:R]])
    save(full, name, kbps)
    meta[name] = {'loopStart': roll, 'loopEnd': roll + len(body) / SR}
    print(name, f'loop {len(body) / SR:.2f}s')
def make_jingle(src, name, length, fade, target, kbps):
    x = load(src)[:int(length * SR)].copy()
    F = int(fade * SR); x[-F:] *= np.linspace(1, 0, F)[:, None] ** 2
    x[:256] *= np.linspace(0, 1, 256)[:, None]
    save(loudnorm(x, target), name, kbps); meta[name] = {}
    print(name, f'{length}s')
make_loop(S + 'acilis.mp3', 'm_acilis', 0.0, 59.6, 3.0, -16, 96)
make_loop(S + 'kosu.mp3',   'm_kosu',   0.3, 54.6, 2.5, -16, 96)     # skip the dip at 55-58s
make_loop(S + 'dovus.mp3',  'm_dovus',  0.3, 59.8, 2.5, -16, 96)
make_loop(S + 'final.mp3',  'm_final',  0.0, 59.8, 3.0, -17, 96)
make_loop(S + 'gerilim.wav', 'a_gerilim', 0.0, 30.0, 1.5, -20, 80)
make_loop(S + 'kapi.wav',    'a_kapi',    0.0, 15.0, 1.0, -18, 80)
make_loop(S + 'yagmur.wav',  'a_yagmur',  0.0, 15.0, 1.5, -22, 64)
make_jingle(S + 'j_baslik.wav', 'j_baslik', 7.5, 2.0, -15, 96)
make_jingle(S + 'j_gecme.wav',  'j_gecme',  5.0, 1.5, -15, 96)
make_jingle(S + 'j_over.wav',   'j_over',   7.0, 2.0, -16, 96)
json.dump(meta, open(OUT + 'audio_meta.json', 'w'), indent=1)
os.system(f'du -ch {OUT}m_*.mp3 {OUT}a_*.mp3 {OUT}j_*.mp3 | tail -1')
