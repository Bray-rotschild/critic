"""Contact sheets and measurements of a video. python watch.py video.mp4 --out folder [--text]
--text needs whisper-cli and a whisper.cpp model, its path in WHISPER_MODEL."""
import argparse,json,os,re,shutil,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
for s in (sys.stdout,sys.stderr): s.reconfigure(encoding='utf-8')
a=argparse.ArgumentParser(); a.add_argument('video'); a.add_argument('--out',required=True); a.add_argument('--text',action='store_true'); a=a.parse_args()
missing=[x for x in ('ffmpeg','ffprobe') if not shutil.which(x)]
if missing: sys.exit('Not found: '+', '.join(missing)+'. Install ffmpeg: https://ffmpeg.org')
video=Path(a.video).resolve(); out=Path(a.out).resolve(); out.mkdir(parents=True,exist_ok=True)
def run(*c): return subprocess.run([str(x) for x in c],capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=300)
p=run('ffprobe','-v','error','-show_entries','format=duration:stream=codec_type,width,height,avg_frame_rate','-of','json',video)
if p.returncode: sys.exit('Could not open the video: '+p.stderr.strip())
info=json.loads(p.stdout); length=float(info['format']['duration']); pic=next(s for s in info['streams'] if s['codec_type']=='video'); sound=any(s['codec_type']=='audio' for s in info['streams'])
print(f"Length {length:.1f} s, {pic['width']}×{pic['height']}, {pic['avg_frame_rate']} fps, audio: {'yes' if sound else 'NONE'}")
STEP=2.0; GRID=12
def sheet(name,start,step,n,cols,width):
    r=run('ffmpeg','-v','error','-y','-ss',start,'-t',step*n,'-i',video,'-vf',f'fps=1/{step}:start_time=0:round=up,scale={width}:-2,tile={cols}x{-(-n//cols)}:padding=6','-frames:v',1,out/name)
    ok=r.returncode==0 and (out/name).is_file()
    return f"{out/name}: from {start:g} s, every {step:g} s, {cols} per row" if ok else f'{name}: NOT CREATED {r.stderr.strip()[:200]}'
def freeze():
    r=run('ffmpeg','-i',video,'-an','-vf','fps=10,scale=270:-2,freezedetect=n=0.001:d=1.5','-f','null','-').stderr
    return 'Frozen picture, 1.5 s or more: '+(', '.join(f'from {float(s):.1f} s' for s in re.findall(r'freeze_start: ([\d.]+)',r)) or 'none')
def audio():
    if not sound: return 'Loudness and silence: no audio'
    r=run('ffmpeg','-i',video,'-vn','-af','silencedetect=n=-40dB:d=0.9,ebur128=peak=true','-f','null','-').stderr
    gaps=re.findall(r'silence_end: ([\d.]+) \| silence_duration: ([\d.]+)',r); tail=r[r.rfind('Summary:'):]; loud=re.search(r'I:\s+(-?[\d.]+) LUFS',tail); peak=re.search(r'Peak:\s+(-?[\d.]+)',tail)
    return f"Loudness {loud[1] if loud else '?'} LUFS, peak {peak[1] if peak else '?'} dB. Silence, 0.9 s or more: "+(', '.join(f'{float(e)-float(d):.1f}–{float(e):.1f} s' for e,d in gaps) or 'none')
def speech():
    exe=shutil.which('whisper-cli') or shutil.which('whisper-cli',path=str(Path.home()/'bin')); model=Path(os.environ.get('WHISPER_MODEL') or '-')
    if not (sound and exe and model.is_file()): return 'Transcript: no audio, whisper-cli or model'
    wav=out/'speech.wav'; run('ffmpeg','-v','error','-y','-i',video,'-vn','-ac',1,'-ar',16000,wav)
    return 'Transcript:\n'+run(exe,'-m',model,'-l','auto','-np','-t',4,'-f',wav).stdout.strip()
jobs=[(sheet,('start.jpg',0,.375,8,4,300))]
n=max(1,int(-(-length//STEP)))
jobs+=[(sheet,(f'all_{i//GRID+1}.jpg',i*STEP,STEP,min(GRID,n-i),4,300)) for i in range(0,n,GRID)]
jobs+=[(sheet,('end.jpg',max(0,length-3),.375,8,4,300)),(freeze,()),(audio,())]+([(speech,())] if a.text else [])
with ThreadPoolExecutor(3) as pool:
    for r in [pool.submit(f,*x) for f,x in jobs]: print(r.result(),flush=True)
