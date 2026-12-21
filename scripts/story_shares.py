#!/usr/bin/env python3
"""Make the branded "share copies" of the homepage stories.

The story viewer's share button sends these files (not just a link) on phones, so a story shared
to WhatsApp Status, or anywhere else that takes media, plays there and still says where it came
from. The copies on the site itself stay clean:

  video  ->  static/stories/share/<name>.mp4   corner badge (avatar + site) and a short end card
  image  ->  static/stories/share/<name>.jpg   corner badge

It reads the stories from zola.toml ([[extra.stories]]). Per story, optional:
  credit = "@someone"   the clip isn't yours: the end card and badge say "via @someone"
  share_file = false    never share this story as a file, only as a link

Run it after adding or changing a story (needs ffmpeg, ffprobe and Pillow):

  python3 scripts/story_shares.py           # only stories whose source or settings changed
  python3 scripts/story_shares.py --force   # rebuild them all

It also writes static/stories/share/manifest.toml, which templates/index.html reads to know which
stories have a share copy. A story missing from it simply shares as a link, as before.
"""
import hashlib, json, subprocess, sys, tomllib
from pathlib import Path
from urllib.parse import urlparse
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
STATIC = ROOT / "static"
OUT = STATIC / "stories" / "share"
MANIFEST = OUT / "manifest.toml"
VERSION = "2"            # bump to rebuild every copy after changing the look below
END_SECONDS = 1.8
VIDEO_EXT = {".mp4", ".webm", ".mov", ".m4v"}

BOLD = ["/System/Library/Fonts/Supplemental/Arial Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]
REGULAR = ["/System/Library/Fonts/Supplemental/Arial.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]


def font(paths, size):
    for p in paths:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default(size)


def circle_avatar(path, d):
    im = Image.open(path).convert("RGBA")
    s = min(im.size)
    im = im.crop(((im.width - s) // 2, (im.height - s) // 2, (im.width + s) // 2, (im.height + s) // 2)).resize((d, d), Image.LANCZOS)
    mask = Image.new("L", (d * 4, d * 4), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, d * 4 - 1, d * 4 - 1), fill=255)
    im.putalpha(mask.resize((d, d), Image.LANCZOS))
    return im


def badge(side, avatar, site, credit):
    """Rounded dark pill: avatar, the site's host and, for someone else's clip, the credit."""
    scale = max(side, 360) / 720   # sized from the frame's shorter side
    pad, av = round(12 * scale), round(44 * scale)
    f1, f2 = font(BOLD, round(24 * scale)), font(REGULAR, round(18 * scale))
    line2 = f"via {credit}" if credit else ""
    tw = max(f1.getlength(site), f2.getlength(line2) if line2 else 0)
    bw, bh = round(pad * 2 + av + pad + tw + pad * 0.5), round(av + pad * 2)
    im = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, bw - 1, bh - 1), radius=bh // 2, fill=(10, 12, 16, 165))
    im.alpha_composite(circle_avatar(avatar, av), (pad, pad))
    tx = pad * 2 + av
    if line2:
        d.text((tx, bh / 2 - 2 * scale), site, font=f1, fill=(255, 255, 255, 240), anchor="ls")
        d.text((tx, bh / 2 + 20 * scale), line2, font=f2, fill=(225, 228, 235, 225), anchor="ls")
    else:
        d.text((tx, bh / 2), site, font=f1, fill=(255, 255, 255, 240), anchor="lm")
    return im


def place_badge(frame_w, frame_h, b):
    m = round(max(frame_w, frame_h) * 0.03)
    return frame_w - b.width - m, frame_h - b.height - m


def end_card(w, h, avatar, title, site, credit):
    im = Image.new("RGB", (w, h), (14, 16, 20))
    glow = Image.new("L", (w, h), 0)
    s = min(w, h)
    ImageDraw.Draw(glow).ellipse((w / 2 - s * 0.45, h / 2 - s * 0.55, w / 2 + s * 0.45, h / 2 + s * 0.35), fill=60)
    im.paste((60, 90, 110), (0, 0), glow.filter(ImageFilter.GaussianBlur(s * 0.12)))
    d = ImageDraw.Draw(im)
    av = round(s * 0.26)
    cy = h / 2 - av * 0.35
    im.paste(circle_avatar(avatar, av), (round(w / 2 - av / 2), round(cy - av / 2)), circle_avatar(avatar, av))
    d.ellipse((w / 2 - av / 2 - 4, cy - av / 2 - 4, w / 2 + av / 2 + 4, cy + av / 2 + 4), outline=(255, 255, 255), width=max(2, round(s * 0.006)))
    y = cy + av / 2 + s * 0.09
    d.text((w / 2, y), title, font=font(BOLD, round(s * 0.075)), fill=(255, 255, 255), anchor="ms")
    d.text((w / 2, y + s * 0.075), site, font=font(REGULAR, round(s * 0.05)), fill=(190, 205, 220), anchor="ms")
    if credit:
        d.text((w / 2, y + s * 0.16), f"Clip via {credit}", font=font(REGULAR, round(s * 0.04)), fill=(160, 165, 175), anchor="ms")
    return im


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height,r_frame_rate",
                          "-show_entries", "format=duration", "-of", "json", str(path)], check=True, capture_output=True, text=True)
    info = json.loads(out.stdout)
    v = next(s for s in info["streams"] if s["codec_type"] == "video")
    num, den = (int(x) for x in v["r_frame_rate"].split("/"))
    fps = num / den if den else 30
    return v["width"], v["height"], min(fps, 60), float(info["format"]["duration"]), any(s["codec_type"] == "audio" for s in info["streams"])


def make_video(src, dst, avatar, title, site, credit, tmp):
    w, h, fps, dur, has_audio = probe(src)
    W, H = w - w % 2, h - h % 2
    b = badge(min(W, H), avatar, site, credit)
    bx, by = place_badge(W, H, b)
    b.save(tmp / "badge.png")
    end_card(W, H, avatar, title, site, credit).save(tmp / "end.png")
    fade = 0.35
    audio_main = (f"[0:a]aformat=sample_rates=44100:channel_layouts=stereo,apad,atrim=0:{dur:.3f}[a0];" if has_audio
                  else f"anullsrc=r=44100:cl=stereo,atrim=0:{dur:.3f}[a0];")
    graph = (
        f"[0:v]scale={W}:{H},fps={fps:.3f},format=yuv420p,setsar=1[v0];"
        f"[v0][1:v]overlay={bx}:{by}:format=auto,format=yuv420p,trim=0:{dur:.3f},setpts=PTS-STARTPTS[vm];"
        f"[2:v]scale={W}:{H},fps={fps:.3f},format=yuv420p,setsar=1,trim=0:{END_SECONDS},setpts=PTS-STARTPTS,"
        f"fade=t=in:st=0:d={fade}[ve];"
        + audio_main +
        f"anullsrc=r=44100:cl=stereo,atrim=0:{END_SECONDS}[a1];"
        "[vm][a0][ve][a1]concat=n=2:v=1:a=1[v][a]"
    )
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-loop", "1", "-i", str(tmp / "badge.png"),
                    "-loop", "1", "-i", str(tmp / "end.png"), "-filter_complex", graph, "-map", "[v]", "-map", "[a]",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "23", "-pix_fmt", "yuv420p", "-profile:v", "high",
                    "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(dst)], check=True)


def make_image(src, dst, avatar, site, credit):
    im = Image.open(src).convert("RGB")
    if im.width > 1080:
        im = im.resize((1080, round(im.height * 1080 / im.width)), Image.LANCZOS)
    b = badge(min(im.size), avatar, site, credit)
    im = im.convert("RGBA")
    im.alpha_composite(b, place_badge(im.width, im.height, b))
    im.convert("RGB").save(dst, quality=88, optimize=True, progressive=True)


def main():
    force = "--force" in sys.argv
    cfg = tomllib.loads((ROOT / "zola.toml").read_text())
    extra = cfg["extra"]
    stories = extra.get("stories", [])
    avatar = STATIC / extra["avatar"]
    site = urlparse(cfg["base_url"]).netloc or cfg["base_url"]
    title = cfg.get("title", site)
    OUT.mkdir(parents=True, exist_ok=True)
    tmp = OUT / ".tmp"
    tmp.mkdir(exist_ok=True)

    old = {}
    if MANIFEST.exists():
        old = {k: v for k, v in tomllib.loads(MANIFEST.read_text()).get("shares", {}).items()}
    shares, keep = {}, set()
    for s in stories:
        src_rel = s["image"]
        if s.get("share_file") is False:
            continue
        src = STATIC / src_rel
        is_video = src.suffix.lower() in VIDEO_EXT
        dst_rel = f"stories/share/{src.stem}.{'mp4' if is_video else 'jpg'}"
        dst = STATIC / dst_rel
        credit = s.get("credit", "")
        h = hashlib.sha256()
        h.update(src.read_bytes()); h.update(avatar.read_bytes())
        h.update(json.dumps([VERSION, site, title, credit]).encode())
        digest = h.hexdigest()[:16]
        keep.add(dst.name)
        prev = old.get(src_rel, {})
        if not force and dst.exists() and prev.get("hash") == digest:
            print(f"  up to date  {dst_rel}")
        else:
            print(f"  building    {dst_rel}")
            if is_video:
                make_video(src, dst, avatar, title, site, credit, tmp)
            else:
                make_image(src, dst, avatar, site, credit)
        shares[src_rel] = {"file": dst_rel, "type": "video/mp4" if is_video else "image/jpeg", "hash": digest}

    for f in OUT.iterdir():   # drop copies of stories that are gone
        if f.is_file() and f.name != MANIFEST.name and f.name not in keep:
            print(f"  removing    stories/share/{f.name}")
            f.unlink()
    for f in tmp.iterdir():
        f.unlink()
    tmp.rmdir()

    lines = ["# Written by scripts/story_shares.py; read by templates/index.html. Don't edit by hand.", "[shares]"]
    for k, v in shares.items():
        lines.append(f'"{k}" = {{ file = "{v["file"]}", type = "{v["type"]}", hash = "{v["hash"]}" }}')
    MANIFEST.write_text("\n".join(lines) + "\n")
    print(f"{len(shares)} share copies, manifest at {MANIFEST.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
