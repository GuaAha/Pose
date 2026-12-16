"""Index displayed frames with PTS. Export from the same decoded source only."""
import argparse, bisect, hashlib, json
from pathlib import Path
from PIL import Image
import av

def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

def save(p,d):
    p.write_text(json.dumps(d,indent=2,ensure_ascii=False),encoding='utf8')

def review(a):
    dest=a.folder
    (dest/'thumbs').mkdir(parents=True,exist_ok=False)
    frames=[]
    with av.open(str(a.video)) as src:
        st=src.streams.video[0]
        for i,f in enumerate(src.decode(st),1):
            if f.pts is None: raise SystemExit('缺失帧时间')
            if not frames: start=f.pts*f.time_base
            t=float(f.pts*f.time_base-start)
            if frames and t<=frames[-1]['t']: raise SystemExit('时间戳异常')
            key=f'F{i:04d}'
            frames.append(dict(id=key,t=t))
            scale=min(320/f.width,420/f.height,1)
            f.reformat(width=int(scale*f.width),height=int(scale*f.height),format='rgb24').to_image().save(dest/'thumbs'/(key+'.jpg'),quality=86)
            tail=float((f.duration or 0)*f.time_base)
        if not frames: raise SystemExit('空视频')
        if not tail:
            tail=frames[-1]['t']-frames[-2]['t'] if len(frames)>1 else 0
        duration=frames[-1]['t']+tail
        ok=abs(duration-10)<max(.001,tail*.51)
        meta=dict(width=st.width,height=st.height,duration=duration,ten_seconds=ok,
                  reference=a.reference,count=len(frames),sha256=digest(a.video))
    print(meta)
    save(dest/'index.json',dict(**meta,frames=frames))
    if a.reference: return
    if not ok: raise SystemExit('时长不符，未生成选片页面')
    page=(Path(__file__).resolve().parents[1]/'assets'/'select.html').read_text(encoding='utf8')
    (dest/'选帧.html').write_text(page.replace('FRAME_DATA',json.dumps(frames)),encoding='utf8')

def export(a):
    root=a.folder
    info=json.loads((root/'index.json').read_text(encoding='utf8'))
    if info['sha256']!=digest(a.video): raise SystemExit('视频版本已变化，请重新编索引')
    rows=info['frames']
    times=[r['t'] for r in rows]
    chosen={}
    for spec in a.picks:
        if spec.lower().endswith('s'):
            t=float(spec[:-1])
            if not 0<=t<info['duration']: raise SystemExit('时间超界')
            n=bisect.bisect_right(times,t)
        else:
            n=int(spec.upper().removeprefix('F'))
        if not 1<=n<=len(rows): raise SystemExit('帧号超界')
        chosen[n]=rows[n-1]
    dest=root/'selected'
    dest.mkdir(exist_ok=True)
    with av.open(str(a.video)) as src:
        for i,f in enumerate(src.decode(video=0),1):
            if i in chosen:
                path=dest/(chosen[i]['id']+'.png')
                if not path.exists(): f.to_image().save(path)
                with Image.open(path) as im:
                    if im.size!=(f.width,f.height) or im.convert('RGB').tobytes()!=f.to_image().tobytes():
                        raise SystemExit('选帧校验失败')
            if i==max(chosen):break
    if i<max(chosen): raise SystemExit('源视频不完整')
    save(dest/'last-selection.json',list(chosen.values()))
    print(list(chosen.values()))

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('mode',choices=['review','export'])
    p.add_argument('video',type=Path)
    p.add_argument('folder',type=Path)
    p.add_argument('picks',nargs='*')
    p.add_argument('--reference',action='store_true')
    a=p.parse_args()
    if a.mode=='export' and not a.picks:p.error('缺少用户选择的帧号')
    (review if a.mode=='review' else export)(a)
