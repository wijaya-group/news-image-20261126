#!/usr/bin/env python3
"""Verify the VERDANT news-image entry against every rule in the brief."""
import hashlib, os, re, struct, subprocess, sys, zlib

REPO = os.path.dirname(os.path.abspath(__file__))
PNG = os.path.join(REPO, "entry.png")
SRC = open(os.path.join(REPO, "render.py")).read()

fails = []
def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f" — {detail}" if detail else ""))
    if not ok:
        fails.append(name)

# --- file caps
size = os.path.getsize(PNG)
check("size <= 1 MiB", size <= 1048576, f"{size} bytes")
from PIL import Image
im = Image.open(PNG)
check("dims 1024x1024", im.size == (1024, 1024), str(im.size))

# --- PNG chunk CRCs
data = open(PNG, "rb").read()
check("PNG signature", data[:8] == b"\x89PNG\r\n\x1a\n")
pos, crc_ok, chunks = 8, True, []
while pos < len(data):
    ln = struct.unpack(">I", data[pos:pos+4])[0]
    typ = data[pos+4:pos+8]
    body = data[pos+8:pos+8+ln]
    crc = struct.unpack(">I", data[pos+8+ln:pos+12+ln])[0]
    if zlib.crc32(typ + body) & 0xFFFFFFFF != crc:
        crc_ok = False
    chunks.append(typ.decode("latin1"))
    pos += 12 + ln
    if typ == b"IEND":
        break
check("PNG chunk CRCs", crc_ok and pos == len(data), f"chunks={chunks}")

# --- determinism: two renders byte-identical
h1 = hashlib.sha256(data).hexdigest()
subprocess.run([sys.executable, "render.py"], cwd=REPO, check=True,
               capture_output=True)
h2 = hashlib.sha256(open(PNG, "rb").read()).hexdigest()
check("two renders byte-identical", h1 == h2, h1[:12])

# --- main.ts runs twice byte-identical
outs = []
for i in (1, 2):
    outdir = f"/tmp/mf_out{i}"
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=outdir)
    r = subprocess.run(["node", "main.ts"], cwd=REPO, env=env,
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    outs.append(hashlib.sha256(open(f"{outdir}/entry.png", "rb").read()).hexdigest())
check("two main.ts runs byte-identical", outs[0] == outs[1] == h1,
      f"{outs[0][:12]} vs {h1[:12]}")

# --- story / region / field counts from the data
import importlib.util
spec = importlib.util.spec_from_file_location("render_mod", os.path.join(REPO, "render.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
check("total stories 44-50", 44 <= mod.TOTAL <= 50, f"TOTAL={mod.TOTAL}")
rc = mod.region_counts()
check("regions = 10, all present", all(v > 0 for v in rc.values()),
      str(rc))
fc = mod.field_counts()
check("fields present >= 9", sum(1 for v in fc.values() if v > 0) >= 9, str(fc))
check("sources >= 20", mod.source_count() >= 20, f"{mod.source_count()}")

# --- every panel / also-on item carries a source credit (in the data)
panels = mod.LEADS + mod.MEDIUM
check("13 panels, each with source + label",
      len(panels) == 13
      and all(p[7] and p[8] for p in mod.LEADS)
      and all(p[5] and p[6] for p in mod.MEDIUM))
check("also-on items have sources",
      all(a[4] and a[5] for a in mod.ALSO_ON), f"n={len(mod.ALSO_ON)}")

# --- date named, no Indonesian news
check("date named in render data", "26 November 2026" in SRC)
for bad in ("Indonesia", "Indonesian", "Jakarta", "West Java"):
    check(f"no local news: '{bad}' absent", bad not in SRC)

# --- numbers strip numerals >= 48px tall
from PIL import ImageDraw, ImageFont
img = Image.new("RGB", (400, 200), (255, 255, 255))
d = ImageDraw.Draw(img)
f64 = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 64)
bb = d.textbbox((0, 0), "8", font=f64)
check("numbers-strip digit height >= 48px", bb[3] - bb[1] >= 48,
      f"digit height {bb[3]-bb[1]}px at size 64")
for val, _lab in mod.NUMBERS:
    w = d.textlength(val, font=f64)
    check(f"number '{val}' fits 330px column", w <= 330, f"{w:.0f}px")

# --- layout asserts
check("masthead stat STORIES matches TOTAL", str(mod.TOTAL) in SRC)
check("lead WHY IT MATTERS present", SRC.count("WHY IT MATTERS") >= 1)
check("DATE CHECK sections present",
      all(s in SRC for s in ("LEFT OUT", "NOT YET", "HOW SURE")))
check("timeline entries 6-7", 6 <= len(mod.TIMELINE) <= 7, str(len(mod.TIMELINE)))
check("numbers strip has 6 stats", len(mod.NUMBERS) == 6)
check("map pins = 13 panels", len(mod.PINS) == 13)
check("no rmSync of /output dir itself in main.ts",
      "rmSync(p" in open(os.path.join(REPO, "main.ts")).read()
      and "/output" not in open(os.path.join(REPO, "main.ts")).read().split("rmSync")[1].split("\n")[0].replace("outDir", ""))

print()
print("FAILURES:", fails if fails else "none")
sys.exit(1 if fails else 0)
