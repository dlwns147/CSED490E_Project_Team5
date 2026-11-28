import hashlib,json,tarfile,urllib.request
from pathlib import Path
import zstandard
root=Path(__file__).resolve().parents[1]
release=json.loads((root/'configs/ollama-release.json').read_text())
asset=next(a for a in release['assets'] if a['name']=='ollama-linux-amd64.tar.zst')
archive=root/'tools'/asset['name']
if not archive.exists() or archive.stat().st_size!=asset['size']:
    req=urllib.request.Request(asset['browser_download_url'],headers={'User-Agent':'matching-lab'})
    with urllib.request.urlopen(req,timeout=120) as src, archive.open('wb') as dst:
        n=0; mark=0
        while chunk:=src.read(8*1024*1024):
            dst.write(chunk); n+=len(chunk)
            if n-mark>=200*1024*1024:
                print(f'Downloaded {n//(1024*1024)} MiB / {asset["size"]//(1024*1024)} MiB',flush=True); mark=n
actual=hashlib.file_digest(archive.open('rb'),'sha256').hexdigest()
assert 'sha256:'+actual==asset['digest'], 'Release checksum mismatch'
target=root/'tools/ollama'; target.mkdir(exist_ok=True)
with archive.open('rb') as f, zstandard.ZstdDecompressor().stream_reader(f) as stream:
    with tarfile.open(fileobj=stream,mode='r|') as tar:
        tar.extractall(target,filter='data')
print('Verified and installed',release['tag'],actual,flush=True)
