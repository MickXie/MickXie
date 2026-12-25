"""共用的繪圖工具：海圖配色、外框文字、線條。只用標準函式庫。"""
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
GLYPHS = json.loads((HERE / "glyphs.json").read_text()) if (HERE / "glyphs.json").exists() else {}
MISSING = set()

# 日間取自紙本海圖：陸地米黃、淺水藍、深水留白、註記洋紅。夜間取自電子海圖的夜航配色。
DAY = dict(name="day", deep="#f8fbfb", mid="#dfedf3", shoal="#bddae6", dry="#cfdcb9", land="#f1e2b6",
           ink="#1e2a33", ink2="#4f5f6a", hair="#8fa3ae", grid="#a9bcc6", mark="#a3246b", water="#3d7f9c", paper="#fbfaf5")
NIGHT = dict(name="night", deep="#0b1218", mid="#10202b", shoal="#173544", dry="#26372b", land="#2b2719",
             ink="#d3dbdd", ink2="#94a4ab", hair="#4a5d68", grid="#2b3d48", mark="#dc83b6", water="#63a9c6", paper="#0f161c")

NUM, NUM_L, NUM_I = "Optima-Regular", "Optima-Regular", "Optima-Italic"
SONG, HEI, HEI_L = "STSongti-TC-Regular", "PingFangTC-Regular", "PingFangTC-Light"


def _shape(font, s):
    g = GLYPHS.get(f"{font}|{s}")
    if g is None:
        MISSING.add(f"{font}|{s}")
        return {"d": "", "w": 60.0 * len(s)}
    return g


def width(s, size, font=HEI):
    return _shape(font, s)["w"] * size / 100


def text(x, y, s, size, fill, font=HEI, anchor="start", halo=None):
    g = _shape(font, s)
    k = size / 100
    x -= {"start": 0, "middle": g["w"] * k / 2, "end": g["w"] * k}[anchor]
    h = f' stroke="{halo}" stroke-width="{3.2 / k:.1f}" paint-order="stroke" stroke-linejoin="round"' if halo else ""
    return f'<path transform="translate({x:.1f} {y:.1f}) scale({k:.4g})" d="{g["d"]}" fill="{fill}"{h}/>'


def digits(x, y, s, size, fill, font=NUM_I, anchor="middle"):
    """逐字排：給每天會變的數字用，字形表裡只要有 0–9 就夠。"""
    gs = [_shape(font, c) for c in s]
    k = size / 100
    w = sum(g["w"] for g in gs) * k
    x -= {"start": 0, "middle": w / 2, "end": w}[anchor]
    out = ""
    for g in gs:
        out += f'<path transform="translate({x:.1f} {y:.1f}) scale({k:.4g})" d="{g["d"]}" fill="{fill}"/>'
        x += g["w"] * k
    return out


def line(x1, y1, x2, y2, c, w=1, extra=""):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}" {extra}/>'


def rect(x, y, w, h, fill="none", stroke="none", sw=1, extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def circle(x, y, r, fill="none", stroke="none", sw=1, extra=""):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def scale_bar(x, y, w, h, n, c, bg):
    """海圖邊框上的黑白分度尺。"""
    s = w / n
    return rect(x, y, w, h, bg, c, 1) + "".join(rect(x + i * s, y, s, h, c) for i in range(0, n, 2))


def scale_bar_v(x, y, w, h, n, c, bg):
    s = h / n
    return rect(x, y, w, h, bg, c, 1) + "".join(rect(x, y + i * s, w, s, c) for i in range(0, n, 2))


def svg(w, h, inner, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}">'
            f'<title>{label}</title>{inner}</svg>')
