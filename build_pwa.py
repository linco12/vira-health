"""
Builds the VIRA PWA package.
Run: python build_pwa.py
"""
import os, sys, shutil, math

BASE = os.path.dirname(os.path.abspath(__file__))
VIRA = os.path.join(BASE, "..", "VirtualHealthAssistant")

def gen_icons():
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        print("Installing Pillow..."); os.system(f"{sys.executable} -m pip install Pillow -q")
        from PIL import Image, ImageDraw

    def hex_to_rgb(h):
        h = h.lstrip("#")
        return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

    def lerp(c1, c2, t):
        return tuple(int(c1[i]+(c2[i]-c1[i])*t) for i in range(3))

    size = 512
    img = Image.new("RGBA", (size, size), (0,0,0,0))
    pix = img.load()
    cx = cy = size/2
    r = size/2 - 6
    purple = hex_to_rgb("#6C63FF")
    cyan   = hex_to_rgb("#3EC6E0")
    for y in range(size):
        for x in range(size):
            dx,dy = x-cx, y-cy
            d = math.hypot(dx,dy)
            if d <= r:
                t = (x+y)/(size*2)
                col = lerp(purple, cyan, t)
                alpha = int(255*(r-d+1.5)/1.5) if d > r-1.5 else 255
                pix[x,y] = (*col, alpha)

    draw = ImageDraw.Draw(img)
    at = int(size*0.145); al = int(size*0.285); ix=iy=int(cx); cr=at//3
    draw.rounded_rectangle([ix-al, iy-at//2, ix+al, iy+at//2], radius=cr, fill=(255,255,255,255))
    draw.rounded_rectangle([ix-at//2, iy-al, ix+at//2, iy+al], radius=cr, fill=(255,255,255,255))

    img.save(os.path.join(BASE,"icon-512.png"))
    for res, name in [(192,"icon-192.png"),(180,"icon-apple.png"),(96,"icon-96.png")]:
        img.resize((res,res), Image.LANCZOS).save(os.path.join(BASE, name))
    print("Icons generated.")

def copy_model():
    src = os.path.join(VIRA, "model_data.json")
    dst = os.path.join(BASE, "model_data.json")
    if not os.path.exists(src):
        print("model_data.json not found — run export_model.py first"); sys.exit(1)
    shutil.copy2(src, dst)
    mb = os.path.getsize(dst)/1_048_576
    print(f"Copied model_data.json ({mb:.2f} MB)")

if __name__ == "__main__":
    gen_icons()
    copy_model()
    print("Done — upload the VIRA-PWA folder to GitHub Pages.")
