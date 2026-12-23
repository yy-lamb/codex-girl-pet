"""Reproduce the animated Codex Girl v2 atlas from user-supplied upstream art.

No character images are included in this repository. The original art is for
personal desktop decoration; obtain it from the upstream project.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import urllib.request
from PIL import Image
import numpy as np

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "build"
COMMIT = "91851c73b29e01003a1b8ccce84163e03e71622f"
UPSTREAM = "https://github.com/Robincheein/Blue-Fat-Fish-Table-Fridge"
RAW = f"https://raw.githubusercontent.com/Robincheein/Blue-Fat-Fish-Table-Fridge/{COMMIT}/assets/codex-girl/"
ASSETS = {
    "idle": ("codex-girl.png", "9ee1703e247edfe84484c9231d4c28789b4cbbd3d86b6f49036f917ae9742e57"),
    "happy": ("codex-girl-happy.png", "e1f01810fa1c24892ffd67fa845cba38c6413d06a3a2fcba58a87f3deabe1fb1"),
    "waiting": ("codex-girl-waiting.png", "a6b01a89487e172f13106a88aedf3828cfe52bdaba1bb273e70730f81b4681ab"),
    "thinking": ("codex-girl-thinking.png", "8f3850f457a9bf7473be52925e1e7fa784ff676575b82d1db19a2abb883f2d94"),
    "working": ("codex-girl-working.png", "381be0073ce2a3573ff13f38ac3eb4be4545a3fbef766f615a2d346985c93229"),
    "sleeping": ("codex-girl-sleeping.png", "9d6e1df6cff814f2facf3100eb9a2a887f4c40715d534ac49e67cbd29dea76d8"),
}

def sha(data):return hashlib.sha256(data).hexdigest()

def get_assets(asset_dir: Path | None):
    for state,(name,digest) in ASSETS.items():
        dest=OUT/f"{state}.png"
        if asset_dir:
            data=(asset_dir/name).read_bytes() if (asset_dir/name).is_file() else (asset_dir/f"{state}.png").read_bytes()
        else:
            with urllib.request.urlopen(RAW+name,timeout=30) as response:
                data=response.read(20_000_001)
        if len(data)>20_000_000 or sha(data)!=digest:
            raise RuntimeError(f"Original {name} does not match the verified source bytes")
        dest.write_bytes(data)

def native_grid():
    raw=np.array(Image.open(OUT/"thinking.png").convert("RGBA"))
    palette=[tuple(c) for c in np.unique(raw.reshape(-1,4),axis=0).tolist() if c[3]>0]
    for state in ASSETS:
        im=Image.open(OUT/f"{state}.png").convert("RGBA")
        if im.size==(1024,1024):
            a=np.array(im)
            if not np.all(a==np.repeat(np.repeat(a[::8,::8],8,axis=0),8,axis=1)):
                raise RuntimeError(f"{state} does not have the expected 8x8 pixel grid")
            im=im.resize((128,128),Image.Resampling.NEAREST)
        else:
            im=im.resize((128,128),Image.Resampling.NEAREST)
            im.putdata([(0,0,0,0) if a<128 else min(palette,key=lambda c:sum((c[i]-v)**2 for i,v in enumerate((r,g,b)))) for r,g,b,a in im.getdata()])
        im.save(OUT/f"{state}-native128.png")

def validate(atlas: Path):
    im=Image.open(atlas).convert("RGBA")
    if im.size!=(1536,2288): raise ValueError("wrong atlas dimensions")
    count=[6,8,8,4,5,8,6,6,6,8,8]
    for r,n in enumerate(count):
        for c in range(8):
            alpha=im.crop((c*192,r*208,(c+1)*192,(r+1)*208)).getchannel("A")
            required=c<n or (r==0 and c==6)
            if required!=(alpha.getbbox() is not None): raise ValueError(f"invalid cell {r},{c}")
    looks=[im.crop((192*(i%8),208*(9+i//8),192*(i%8+1),208*(10+i//8))).tobytes() for i in range(16)]
    if len(set(looks))!=16:raise ValueError("duplicate look frame")
    return sha(im.tobytes())

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--assets",type=Path,help="Optional directory containing the six original PNGs. If omitted, fetch pinned upstream files.")
    args=ap.parse_args()
    OUT.mkdir(exist_ok=True)
    get_assets(args.assets)
    native_grid()
    order=["blink-v2.py","blink-v5.py","build-manual-preview-v2.py","refine-directions.py","eye-match.py"]
    for s in order:shutil.copyfile(ROOT/"scripts"/s,OUT/s)
    for s in order:subprocess.run([sys.executable,s],cwd=OUT,check=True)
    atlas=OUT/"manual-animation"/"CodexGirl-manual-eyes-matched.png"
    digest=validate(atlas)
    install=OUT/"codex-girl-pet";install.mkdir(exist_ok=True)
    shutil.copyfile(atlas,install/"spritesheet.png")
    (install/"pet.json").write_text(json.dumps({
        "id":"codex-girl-pet","displayName":"Codex Girl","description":"Animated pixel-art Codex Girl companion. Artwork reference: Robincheein/Blue-Fat-Fish-Table-Fridge.",
        "spriteVersionNumber":2,"spritesheetPath":"spritesheet.png"
    },ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(f"Generated: {install}\nRGBA SHA256: {digest}\nPNG SHA256: {sha(atlas.read_bytes())}")

if __name__=="__main__": main()
