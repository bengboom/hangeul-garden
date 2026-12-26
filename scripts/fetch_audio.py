from pathlib import Path
import json, urllib.request, urllib.parse, concurrent.futures, time
root=Path(__file__).resolve().parents[1];dest=root/'dist/assets/audio'
jobs=json.loads((root/'scripts/audio-jobs.json').read_text())
def get(item):
 key,txt=item;p=dest/(key+'.mp3')
 if p.exists() and p.stat().st_size>500:return
 url='https://translate.google.com/translate_tts?ie=UTF-8&client=tw-ob&tl=ko&q='+urllib.parse.quote(txt)
 for attempt in range(3):
  try:
   req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
   with urllib.request.urlopen(req,timeout=20) as res:
    b=res.read()
    if 'audio' not in res.headers.get('Content-Type','') or len(b)<500:raise ValueError('invalid audio')
   p.write_bytes(b);return
  except Exception:
   time.sleep(attempt+1)
 return key
with concurrent.futures.ThreadPoolExecutor(max_workers=10) as pool:
 failed=[]
 for i,result in enumerate(pool.map(get,jobs.items())):
  if result:failed.append(result)
  if (i+1)%40==0:print(i+1,'/',len(jobs),flush=True)
print('Audio complete; failed:',failed,flush=True)
(root/'scripts/audio-failures.json').write_text(json.dumps(failed))
