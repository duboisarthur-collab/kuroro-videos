"""Kuroro le panda : dessin (à 2x puis réduit), poses en cache, bande du bas
(420 px) et fond de l'image d'aperçu."""
import math
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONT_BOLD = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
FONT_XB = "/usr/share/fonts/truetype/google-fonts/Poppins-ExtraBold.ttf"
NOIR = (25, 25, 30)
BLANC = (255, 255, 255)
ORANGE = (255, 138, 31)
VERT_FONCE = (24, 56, 38)
VERT_HALO = (62, 122, 74)
VERT_BAMBOU = (122, 190, 80)
BEIGE = (226, 204, 160)
BOIS = (233, 198, 140)

PW, PH = 380, 440  # taille d'une pose à 1x


def font(size, xb=False):
    try:
        return ImageFont.truetype(FONT_XB if xb else FONT_BOLD, size)
    except OSError:
        return ImageFont.truetype(FONT_BOLD, size)


def _ell(d, cx, cy, rx, ry, fill, w=0, outline=NOIR):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=fill, outline=outline if w else None, width=w)


@lru_cache(maxsize=64)
def pose(bouche=0, cligne=False, bras=0, oreille=0):
    """bouche 0..3, cligne bool, bras 0 (haut) / 1 (un peu plus bas), oreille 0/1.
    Renvoie une image RGBA PW x PH."""
    S = 2
    im = Image.new("RGBA", (PW * S, PH * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    s = lambda v: int(v * S)
    ow = 4 * S
    # corps / veste
    d.ellipse([s(55), s(250), s(305), s(560)], fill=BEIGE, outline=NOIR, width=ow)
    d.line([s(180), s(275), s(180), s(440)], fill=(190, 165, 120), width=s(3))
    for by in (305, 350, 395):
        _ell(d, s(198), s(by), s(9), s(9), ORANGE, s(2.5))
    # bras gauche (au repos)
    d.line([s(88), s(295), s(78), s(400)], fill=NOIR, width=s(40))
    _ell(d, s(80), s(402), s(22), s(20), NOIR)
    # bras droit levé vers l'illustration
    ang = -62 if bras == 0 else -48
    ex, ey = 282, 300
    L = 125
    hx = ex + L * math.cos(math.radians(ang)); hy = ey + L * math.sin(math.radians(ang))
    d.line([s(ex), s(ey), s(hx), s(hy)], fill=NOIR, width=s(40))
    _ell(d, s(hx), s(hy), s(25), s(25), NOIR)
    _ell(d, s(hx - 4), s(hy - 6), s(8), s(6), (70, 70, 78))
    # foulard
    d.rounded_rectangle([s(95), s(228), s(265), s(268)], radius=s(18), fill=VERT_BAMBOU, outline=NOIR, width=ow)
    d.polygon([(s(150), s(255)), (s(132), s(320)), (s(165), s(312))], fill=VERT_BAMBOU, outline=NOIR)
    d.polygon([(s(170), s(255)), (s(195), s(318)), (s(160), s(310))], fill=(100, 165, 62), outline=NOIR)
    _ell(d, s(160), s(250), s(18), s(16), (100, 165, 62), ow)
    # oreilles
    do = 3 if oreille else 0
    _ell(d, s(92 - do), s(52 - do), s(34), s(34), NOIR)
    _ell(d, s(268 + do), s(52 - do), s(34), s(34), NOIR)
    # tête
    _ell(d, s(180), s(140), s(112), s(102), BLANC, ow)
    # taches des yeux (gouttes)
    for cx, sens in ((130, -1), (230, 1)):
        tache = Image.new("RGBA", (s(64), s(92)), (0, 0, 0, 0))
        td = ImageDraw.Draw(tache)
        td.ellipse([0, s(14), s(64), s(92)], fill=NOIR)
        td.ellipse([s(14), 0, s(50), s(50)], fill=NOIR)
        tache = tache.rotate(sens * -28, expand=True, resample=Image.BICUBIC)
        im.alpha_composite(tache, (s(cx) - tache.width // 2, s(132) - tache.height // 2))
    # yeux
    for cx in (138, 222):
        if cligne:
            d.arc([s(cx - 15), s(118), s(cx + 15), s(142)], 200, 340, fill=BLANC, width=s(5))
        else:
            _ell(d, s(cx), s(130), s(16), s(17), BLANC)
            _ell(d, s(cx + 2), s(132), s(10), s(11), NOIR)
            _ell(d, s(cx + 6), s(126), s(4.5), s(4.5), BLANC)
    # joues
    joue = Image.new("RGBA", im.size, (0, 0, 0, 0))
    jd = ImageDraw.Draw(joue)
    for cx in (112, 248):
        _ell(jd, s(cx), s(178), s(20), s(12), (255, 150, 160, 120))
    im.alpha_composite(joue)
    # nez
    d.ellipse([s(166), s(160), s(194), s(178)], fill=NOIR)
    _ell(d, s(175), s(164), s(4), s(2.5), (90, 90, 100))
    # bouche
    if bouche == 0:
        d.arc([s(165), s(170), s(180), s(192)], 20, 160, fill=NOIR, width=s(3))
        d.arc([s(180), s(170), s(195), s(192)], 20, 160, fill=NOIR, width=s(3))
    else:
        h = {1: 10, 2: 18, 3: 27}[bouche]
        wv = {1: 13, 2: 16, 3: 19}[bouche]
        d.ellipse([s(180 - wv), s(185), s(180 + wv), s(185 + h)], fill=(120, 30, 40), outline=NOIR, width=s(3))
        if bouche >= 2:
            d.ellipse([s(180 - wv * 0.6), s(185 + h * 0.5), s(180 + wv * 0.6), s(185 + h - 2)], fill=(240, 110, 120))
    return im.resize((PW, PH), Image.LANCZOS)


def kuroro(t, niveau_bouche):
    """Pose et décalages pour l'instant t (s) : clignement toutes les 3 s,
    oreilles, balancement, bras qui bouge doucement."""
    cligne = (t % 3.0) < 0.12
    oreille = int((t * 1.3) % 2 < 0.25)
    bras = 0 if math.sin(t * 1.7) > -0.3 else 1
    im = pose(int(niveau_bouche), cligne, bras, oreille)
    dx = int(round(5 * math.sin(t * 2 * math.pi / 2.6)))
    dy = int(round(2 * math.sin(t * 2 * math.pi / 1.9)))
    return im, dx, dy


def _bambou(d, x, y0, y1, w, couleur=VERT_BAMBOU, alpha=255):
    c = couleur + (alpha,)
    d.rounded_rectangle([x, y0, x + w, y1], radius=w // 2, fill=c)
    y = y0 + 60
    while y < y1:
        d.rectangle([x - 2, y, x + w + 2, y + 6], fill=(60, 120, 50, alpha))
        y += 90
    d.polygon([(x + w, y0 + 120), (x + w + 55, y0 + 90), (x + w + 10, y0 + 135)], fill=c)


@lru_cache(maxsize=4)
def bande(edition_label, date_label):
    """Bande du bas 1080 x 420 sans le panda ni le bureau (fond), et calque du
    bureau (à poser par-dessus le panda). Renvoie (fond RGBA, bureau RGBA)."""
    W, H = 1080, 420
    fond = Image.new("RGBA", (W, H), VERT_FONCE + (255,))
    halo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    hd = ImageDraw.Draw(halo)
    hd.ellipse([20, 40, 420, 460], fill=VERT_HALO + (200,))
    halo = halo.filter(ImageFilter.GaussianBlur(40))
    fond.alpha_composite(halo)
    d = ImageDraw.Draw(fond)
    _bambou(d, 8, 10, 420, 22, alpha=170)
    _bambou(d, 450, 60, 420, 20, alpha=140)
    d.line([0, 0, W, 0], fill=ORANGE, width=5)
    f1 = font(52, True)
    tw = d.textlength(edition_label, font=f1)
    d.text((1040 - tw, 120), edition_label, font=f1, fill=BLANC)
    f2 = font(44)
    tw = d.textlength(date_label, font=f2)
    d.text((1040 - tw, 195), date_label, font=f2, fill=ORANGE)
    bureau = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(bureau)
    bd.rounded_rectangle([20, H - 90, 520, H + 20], radius=14, fill=BOIS, outline=ORANGE, width=6)
    bd.rounded_rectangle([110, H - 72, 430, H - 12], radius=10, fill=VERT_FONCE, outline=NOIR, width=3)
    f3 = font(44, True)
    tw = bd.textlength("KURORO", font=f3)
    bd.text((270 - tw / 2, H - 76), "KURORO", font=f3, fill=ORANGE)
    return fond, bureau


def composer_bande(edition_label, date_label, t, niveau_bouche):
    fond, bureau = bande(edition_label, date_label)
    im = fond.copy()
    k, dx, dy = kuroro(t, niveau_bouche)
    # le panda : haut de la tête vers y=12, bureau à y=330
    im.alpha_composite(k, (90 + dx, 8 + dy))
    im.alpha_composite(bureau)
    return im


def fond_apercu():
    """Fond de l'image d'aperçu 1080x1920 : vert forêt, halo en bas, 2 bambous,
    liseré orange en haut."""
    W, H = 1080, 1920
    im = Image.new("RGBA", (W, H), VERT_FONCE + (255,))
    halo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(halo).ellipse([140, 1250, 940, 2200], fill=VERT_HALO + (220,))
    im.alpha_composite(halo.filter(ImageFilter.GaussianBlur(80)))
    d = ImageDraw.Draw(im)
    _bambou(d, 25, 300, 1920, 30, alpha=190)
    _bambou(d, 1010, 500, 1920, 30, alpha=190)
    d.rectangle([0, 0, W, 14], fill=ORANGE)
    return im


def kuroro_grand(largeur=560):
    """Kuroro bras levé, bouche ouverte, à la largeur voulue (pour l'aperçu)."""
    k = pose(3, False, 0, 0)
    h = int(k.height * largeur / k.width)
    return k.resize((largeur, h), Image.LANCZOS)
