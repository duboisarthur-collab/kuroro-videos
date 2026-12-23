"""Bibliothèque de symboles Pillow (style plat, contours noirs, couleurs vives).
symbole(nom, taille, **options) -> image RGBA carrée, mise en cache.
Liste : NOMS. Les dessins se font sur une grille 100x100 agrandie à 2x puis réduite."""
import math
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont

FONT = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
N = (25, 25, 30)
W_ = (255, 255, 255)
C = dict(rouge=(235, 72, 72), orange=(255, 138, 31), jaune=(255, 205, 60), vert=(90, 185, 95),
         bleu=(70, 140, 235), ciel=(140, 200, 245), violet=(150, 100, 220), rose=(255, 140, 180),
         gris=(170, 175, 185), brun=(170, 115, 70), beige=(240, 220, 180), creme=(252, 244, 225),
         turquoise=(60, 200, 190), fluo=(120, 255, 140))


class _D:
    def __init__(self, taille):
        self.k = taille * 2 / 100
        self.im = Image.new("RGBA", (taille * 2, taille * 2), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.im)
        self.lw = max(2, int(3.2 * self.k))

    def p(self, *xy):
        return [v * self.k for v in xy]

    def ell(self, x0, y0, x1, y1, f, o=True, w=None):
        self.d.ellipse(self.p(x0, y0, x1, y1), fill=f, outline=N if o else None, width=w or self.lw)

    def rect(self, x0, y0, x1, y1, f, r=4, o=True):
        self.d.rounded_rectangle(self.p(x0, y0, x1, y1), radius=r * self.k, fill=f, outline=N if o else None,
                                 width=self.lw)

    def poly(self, pts, f, o=True):
        q = [(x * self.k, y * self.k) for x, y in pts]
        self.d.polygon(q, fill=f)
        if o:
            self.d.line(q + [q[0]], fill=N, width=self.lw, joint="curve")

    def line(self, pts, col=N, w=3.2):
        self.d.line([(x * self.k, y * self.k) for x, y in pts], fill=col, width=max(1, int(w * self.k)), joint="curve")

    def arc(self, box, a0, a1, col=N, w=3.2):
        self.d.arc(self.p(*box), a0, a1, fill=col, width=max(1, int(w * self.k)))

    def text(self, x, y, t, size, col=N):
        f = ImageFont.truetype(FONT, int(size * self.k))
        tw = self.d.textlength(t, font=f)
        self.d.text((x * self.k - tw / 2, y * self.k - size * self.k * 0.62), t, font=f, fill=col)

    def fin(self, taille):
        return self.im.resize((taille, taille), Image.LANCZOS)


def _parchemin(D, o):
    D.rect(18, 15, 82, 85, C["beige"], 3)
    D.ell(10, 8, 26, 24, C["beige"]); D.ell(74, 76, 90, 92, C["beige"])
    for y in (32, 44, 56, 68):
        D.line([(28, y), (72, y)], (150, 120, 80), 2.5)


def _livre(D, o):
    D.rect(12, 20, 50, 82, C["bleu"], 3); D.rect(50, 20, 88, 82, C["bleu"], 3)
    D.rect(17, 25, 49, 77, C["creme"], 2, False); D.rect(51, 25, 83, 77, C["creme"], 2, False)
    for y in (36, 46, 56, 66):
        D.line([(22, y), (44, y)], C["gris"], 2); D.line([(56, y), (78, y)], C["gris"], 2)


def _plume(D, o):
    D.poly([(78, 10), (90, 18), (35, 78), (25, 80), (28, 70)], C["creme"])
    D.line([(85, 15), (20, 88)], N, 3)


def _calendrier(D, o):
    D.rect(10, 16, 90, 90, W_, 6)
    D.rect(10, 16, 90, 38, C["rouge"], 6)
    D.line([(30, 8), (30, 24)], N, 5); D.line([(70, 8), (70, 24)], N, 5)
    jour, mois = o.get("jour"), o.get("mois")
    if jour:
        D.text(50, 29, mois or "", 13, W_)
        D.text(50, 66, str(jour), 36 if len(str(jour)) < 3 else 27, N)
    else:
        for i in range(3):
            for j in range(4):
                D.rect(18 + j * 17, 45 + i * 14, 28 + j * 17, 54 + i * 14, C["gris"], 1, False)


def _horloge(D, o):
    D.ell(10, 10, 90, 90, W_); D.ell(15, 15, 85, 85, W_, False)
    D.line([(50, 50), (50, 24)], N, 5); D.line([(50, 50), (68, 58)], N, 5)
    D.ell(46, 46, 54, 54, N)


def _sablier(D, o):
    D.rect(20, 8, 80, 18, C["brun"], 3); D.rect(20, 82, 80, 92, C["brun"], 3)
    D.poly([(26, 18), (74, 18), (54, 50), (74, 82), (26, 82), (46, 50)], C["ciel"])
    D.poly([(36, 74), (64, 74), (68, 80), (32, 80)], C["jaune"], False)


def _frise(D, o):
    D.line([(8, 50), (92, 50)], N, 6)
    for x, c in ((20, "bleu"), (50, "orange"), (80, "vert")):
        D.ell(x - 9, 41, x + 9, 59, C[c])


def _globe(D, o):
    D.ell(10, 10, 90, 90, C["bleu"])
    D.poly([(30, 25), (48, 22), (52, 40), (38, 52), (26, 42)], C["vert"])
    D.poly([(58, 50), (76, 46), (80, 66), (62, 78), (55, 64)], C["vert"])
    D.arc((10, 30, 90, 70), 0, 360, (255, 255, 255, 120), 1.5)


def _carte_monde(D, o):
    D.rect(5, 18, 95, 82, C["ciel"], 4)
    for pts in ([(15, 30), (35, 26), (38, 45), (25, 55), (14, 42)], [(28, 58), (38, 58), (36, 76), (30, 76)],
                [(46, 28), (62, 26), (60, 42), (48, 44)], [(48, 46), (60, 46), (58, 68), (50, 66)],
                [(64, 28), (88, 30), (86, 48), (66, 46)], [(76, 60), (88, 60), (86, 72), (76, 70)]):
        D.poly(pts, C["vert"])
    if o.get("point"):  # point orange (x, y sur la grille 100), ex. Mongolie (76, 36)
        x, y = o.get("point")
        D.ell(x - 6, y - 6, x + 6, y + 6, C["orange"])


def _carte_france(D, o):
    D.poly([(42, 8), (58, 14), (78, 22), (84, 34), (76, 50), (80, 70), (70, 84), (52, 90), (40, 84), (22, 80),
            (26, 60), (18, 44), (10, 36), (24, 28), (36, 24)], C["bleu"])
    if o.get("ville"):  # point de ville (x, y sur la grille 100), ex. Lyon (64, 58)
        x, y = o.get("ville")
        D.ell(x - 6, y - 6, x + 6, y + 6, C["orange"])


def _bateau(D, o):
    D.poly([(10, 62), (90, 62), (78, 84), (22, 84)], C["brun"])
    D.line([(50, 62), (50, 12)], N, 4)
    D.poly([(52, 14), (82, 54), (52, 54)], W_); D.poly([(48, 20), (22, 54), (48, 54)], W_)


def _train(D, o):
    D.rect(12, 30, 80, 78, C["rouge"], 6); D.rect(20, 38, 44, 56, C["ciel"], 3)
    D.rect(52, 38, 72, 56, C["ciel"], 3); D.rect(70, 18, 82, 32, N, 2)
    D.ell(18, 72, 36, 90, N); D.ell(56, 72, 74, 90, N)


def _avion(D, o):
    D.poly([(10, 50), (80, 42), (92, 50), (80, 58)], W_)
    D.poly([(44, 46), (30, 18), (40, 18), (60, 46)], C["bleu"])
    D.poly([(44, 54), (30, 82), (40, 82), (60, 54)], C["bleu"])
    D.poly([(14, 50), (10, 34), (20, 36), (26, 48)], C["bleu"])


def _fusee(D, o):
    D.poly([(50, 6), (66, 30), (66, 70), (34, 70), (34, 30)], W_)
    D.ell(42, 30, 58, 46, C["ciel"])
    D.poly([(34, 52), (20, 76), (34, 70)], C["rouge"]); D.poly([(66, 52), (80, 76), (66, 70)], C["rouge"])
    D.poly([(40, 72), (60, 72), (50, 94)], C["orange"])


def _planete(D, o):
    D.ell(24, 24, 76, 76, C["orange"])
    D.arc((6, 40, 94, 62), 160, 380, N, 4)


def _etoile(D, o):
    pts = []
    for i in range(10):
        r = 44 if i % 2 == 0 else 19
        a = -math.pi / 2 + i * math.pi / 5
        pts.append((50 + r * math.cos(a), 52 + r * math.sin(a)))
    D.poly(pts, o.get("couleur", C["jaune"]))


def _loupe(D, o):
    D.line([(60, 60), (88, 88)], N, 12); D.line([(62, 62), (86, 86)], C["brun"], 7)
    D.ell(10, 10, 68, 68, C["ciel"]); D.ell(20, 20, 40, 34, (255, 255, 255, 180), False)


def _ampoule(D, o):
    D.ell(20, 8, 80, 66, C["jaune"]); D.rect(36, 62, 64, 84, C["gris"], 3)
    D.line([(40, 70), (60, 70)], N, 2); D.line([(40, 77), (60, 77)], N, 2)
    D.line([(44, 50), (50, 36), (56, 50)], C["orange"], 3)


def _engrenage(D, o):
    pts = []
    for i in range(16):
        r = 44 if i % 2 == 0 else 34
        a = i * math.pi / 8
        pts.append((50 + r * math.cos(a), 50 + r * math.sin(a)))
    D.poly(pts, C["gris"]); D.ell(38, 38, 62, 62, W_)


def _microscope(D, o):
    D.rect(18, 82, 82, 92, C["gris"], 3)
    D.rect(30, 66, 70, 74, C["gris"], 2)
    D.line([(64, 84), (64, 40), (50, 26)], N, 8)
    D.poly([(30, 10), (44, 4), (62, 46), (48, 52)], W_)
    D.rect(42, 52, 54, 62, C["bleu"], 2)


def _fiole(D, o):
    D.poly([(40, 8), (60, 8), (60, 36), (84, 86), (16, 86), (40, 36)], W_)
    D.poly([(28, 60), (72, 60), (84, 86), (16, 86)], o.get("couleur", C["fluo"]), False)
    D.line([(40, 8), (40, 36), (16, 86), (84, 86), (60, 36), (60, 8)], N, 3.2)
    D.rect(36, 4, 64, 12, C["brun"], 2)
    D.ell(38, 68, 46, 76, W_, False); D.ell(54, 72, 60, 78, W_, False)


def _adn(D, o):
    for i in range(9):
        y = 8 + i * 10.5
        x1 = 50 + 26 * math.sin(i * 0.8); x2 = 50 - 26 * math.sin(i * 0.8)
        D.line([(x1, y), (x2, y)], C["gris"], 3)
        D.ell(x1 - 6, y - 6, x1 + 6, y + 6, C["bleu"]); D.ell(x2 - 6, y - 6, x2 + 6, y + 6, C["rouge"])


def _coupe(D, o):
    D.poly([(22, 10), (78, 10), (70, 44), (50, 56), (30, 44)], C["jaune"])
    D.rect(44, 56, 56, 74, C["jaune"], 2); D.rect(28, 74, 72, 88, C["brun"], 3)
    D.arc((6, 14, 30, 40), 90, 270, N, 4); D.arc((70, 14, 94, 40), 270, 450, N, 4)


def _medaille(D, o):
    D.poly([(30, 4), (46, 4), (54, 40), (40, 40)], C["bleu"]); D.poly([(70, 4), (54, 4), (46, 40), (60, 40)], C["rouge"])
    D.ell(22, 36, 78, 92, C["jaune"]); D.text(50, 66, "1", 30)


def _chrono(D, o):
    D.rect(42, 4, 58, 14, C["gris"], 2); D.ell(12, 14, 88, 90, W_)
    D.line([(50, 52), (50, 26)], C["rouge"], 5); D.ell(46, 48, 54, 56, N)


def _appareil(D, o):
    D.rect(8, 26, 92, 84, C["gris"], 8); D.rect(30, 16, 54, 28, C["gris"], 3)
    D.ell(32, 36, 72, 76, N); D.ell(40, 44, 64, 68, C["bleu"])


def _note(D, o):
    D.ell(14, 66, 40, 88, N); D.ell(58, 58, 84, 80, N)
    D.line([(38, 76), (38, 18), (82, 10), (82, 68)], N, 6)


def _colonnes(D, o):
    D.poly([(8, 30), (50, 8), (92, 30)], W_); D.rect(10, 30, 90, 38, W_, 1)
    for x in (18, 38, 58, 76):
        D.rect(x, 40, x + 8, 80, W_, 1)
    D.rect(6, 80, 94, 90, W_, 1)


def _immeubles(D, o):
    D.rect(8, 30, 40, 92, C["bleu"], 2); D.rect(42, 10, 70, 92, C["gris"], 2); D.rect(72, 44, 94, 92, C["violet"], 2)
    for y in range(20, 88, 12):
        D.rect(48, y, 54, y + 6, C["jaune"], 1, False); D.rect(58, y, 64, y + 6, C["jaune"], 1, False)


def _maison(D, o):
    D.poly([(8, 46), (50, 10), (92, 46)], C["rouge"]); D.rect(18, 44, 82, 90, C["creme"], 2)
    D.rect(42, 62, 58, 90, C["brun"], 2); D.rect(24, 54, 36, 66, C["ciel"], 2)


def _usine(D, o):
    D.poly([(8, 90), (8, 50), (32, 36), (32, 50), (56, 36), (56, 50), (92, 30), (92, 90)], C["gris"])
    D.rect(70, 8, 82, 40, C["rouge"], 2)


def _arbre(D, o):
    D.rect(42, 56, 58, 92, C["brun"], 3); D.ell(14, 8, 86, 70, C["vert"])


def _goutte(D, o):
    D.poly([(50, 6), (76, 52), (70, 80), (50, 92), (30, 80), (24, 52)], C["bleu"])


def _thermo(D, o):
    D.rect(40, 8, 60, 70, W_, 10); D.ell(30, 62, 70, 94, C["rouge"]); D.rect(46, 30, 54, 70, C["rouge"], 3, False)


def _journal(D, o):
    D.rect(10, 12, 90, 88, W_, 3)
    D.rect(16, 18, 84, 32, N, 2, False)
    D.text(50, 26, o.get("titre", "")[:10], 10, W_)
    D.rect(16, 38, 46, 64, C["gris"], 2, False)
    for y in (40, 48, 56, 64, 72, 80):
        D.line([(52, y), (84, y)], C["gris"], 2.5)
    for y in (72, 80):
        D.line([(16, y), (46, y)], C["gris"], 2.5)


def _fleche(D, o):
    D.poly([(6, 40), (60, 40), (60, 24), (94, 50), (60, 76), (60, 60), (6, 60)], o.get("couleur", C["orange"]))


def _bulle(D, o):
    D.ell(6, 10, 94, 76, W_); D.poly([(26, 66), (18, 94), (46, 72)], W_)
    D.ell(10, 14, 90, 72, W_, False)


def _carte_texte(D, o):
    D.rect(6, 20, 94, 80, W_, 8)


def _silhouette(D, o):
    col = o.get("couleur", C["gris"])
    D.ell(34, 6, 66, 38, col); D.poly([(20, 94), (24, 52), (36, 42), (64, 42), (76, 52), (80, 94)], col)


def _coche(D, o):
    D.ell(6, 6, 94, 94, C["vert"]); D.line([(28, 52), (44, 68), (74, 34)], W_, 10)


def _cerveau(D, o):
    D.ell(10, 16, 58, 80, C["rose"]); D.ell(42, 16, 90, 80, C["rose"])
    D.ell(20, 10, 80, 50, C["rose"]); D.ell(14, 40, 86, 86, C["rose"])
    D.ell(16, 18, 84, 82, C["rose"], False)
    D.line([(50, 16), (50, 82)], (200, 90, 130), 3)
    for pts in ([(24, 34), (34, 30), (40, 40)], [(60, 30), (70, 36), (74, 28)], [(22, 60), (32, 54), (40, 64)],
                [(60, 58), (68, 66), (78, 58)], [(30, 46), (42, 48)], [(58, 46), (72, 46)]):
        D.line(pts, (200, 90, 130), 3)


def _calmar(D, o):
    col = o.get("couleur", (255, 150, 130))
    fonce = tuple(max(0, c - 60) for c in col)
    # tentacules ondulés
    for i, x in enumerate((30, 38, 46, 54, 62, 70)):
        pts = [(x + 5 * math.sin(i + y / 6), y) for y in range(58, 97, 3)]
        D.line(pts, N, 8)
        D.line(pts, col, 4.5)
    # manteau pointu avec nageoires en haut
    D.poly([(50, 2), (66, 20), (34, 20)], fonce)
    D.poly([(34, 14), (14, 30), (36, 30)], col); D.poly([(66, 14), (86, 30), (64, 30)], col)
    D.poly([(50, 4), (70, 28), (68, 54), (60, 64), (40, 64), (32, 54), (30, 28)], col)
    D.ell(34, 38, 48, 52, W_); D.ell(52, 38, 66, 52, W_)
    D.ell(38, 42, 46, 50, N, False); D.ell(56, 42, 64, 50, N, False)
    D.ell(42, 18, 47, 23, (255, 210, 200), False); D.ell(53, 24, 57, 28, (255, 210, 200), False)


def _cellule(D, o):
    col = o.get("couleur", C["fluo"])
    D.ell(10, 10, 90, 90, col); D.ell(34, 34, 62, 62, (40, 140, 70))
    D.ell(20, 20, 34, 32, (255, 255, 255, 160), False)


def _oeil(D, o):
    D.poly([(4, 50), (28, 26), (50, 20), (72, 26), (96, 50), (72, 74), (50, 80), (28, 74)], W_)
    D.ell(32, 32, 68, 68, C["bleu"]); D.ell(42, 42, 58, 58, N); D.ell(44, 40, 50, 46, W_, False)


def _fontaine(D, o):
    col = o.get("couleur", C["fluo"])
    D.rect(18, 70, 82, 90, C["gris"], 4)
    D.line([(50, 72), (50, 28)], col, 8)
    D.arc((18, 18, 50, 90), 200, 330, col, 7); D.arc((50, 18, 82, 90), 210, 340, col, 7)
    for x, y in ((24, 40), (76, 44), (50, 18), (34, 26), (66, 26)):
        D.ell(x - 5, y - 5, x + 5, y + 5, col)


def _oeuf(D, o):
    D.ell(22, 8, 78, 92, C["creme"])
    D.line([(24, 52), (34, 44), (42, 54), (52, 44), (62, 54), (70, 44), (77, 50)], N, 3)


def _bambou(D, o):
    D.rect(40, 4, 60, 96, C["vert"], 8)
    for y in (30, 62):
        D.line([(38, y), (62, y)], (50, 110, 50), 4)
    D.poly([(60, 22), (92, 6), (66, 32)], C["vert"])


def _croix_soin(D, o):
    D.poly([(36, 8), (64, 8), (64, 36), (92, 36), (92, 64), (64, 64), (64, 92), (36, 92), (36, 64), (8, 64),
            (8, 36), (36, 36)], o.get("couleur", C["rouge"]))


def _chercheur(D, o):
    D.ell(34, 6, 66, 38, C["gris"]); D.poly([(20, 94), (24, 52), (36, 42), (64, 42), (76, 52), (80, 94)], W_)
    D.line([(50, 44), (50, 94)], C["gris"], 2); D.ell(36, 16, 48, 26, W_); D.ell(52, 16, 64, 26, W_)
    D.line([(48, 21), (52, 21)], N, 2)


def _point_interro(D, o):
    D.ell(8, 8, 92, 92, o.get("couleur", C["violet"])); D.text(50, 56, "?", 62, W_)


def _recette(D, o):
    D.rect(14, 8, 86, 92, C["creme"], 4)
    D.text(50, 26, "RECETTE", 12)
    for y in (42, 54, 66, 78):
        D.ell(22, y - 4, 30, y + 4, C["orange"], False); D.line([(36, y), (78, y)], C["gris"], 3)


# ---------- ajoutés le 2026-12-05 (météo, pollution, ville) ----------
def _nuage(D, o):
    col = o.get("couleur", (225, 228, 235))
    for b in ((8, 40, 44, 76), (28, 22, 66, 62), (52, 30, 92, 72), (20, 48, 80, 82)):
        D.ell(*b, col)
    for b in ((10, 42, 42, 74), (30, 24, 64, 60), (54, 32, 90, 70), (22, 50, 78, 80)):
        D.ell(*b, col, False)


def _fumee(D, o):
    col = o.get("couleur", (95, 95, 105))
    for x, y, r in ((30, 78, 14), (46, 58, 17), (62, 36, 20), (74, 18, 13)):
        D.ell(x - r, y - r, x + r, y + r, col)


def _charbon(D, o):
    D.poly([(6, 92), (94, 92), (82, 64), (62, 50), (40, 48), (18, 66)], (55, 55, 62))
    for x, y, r in ((30, 70, 9), (52, 62, 10), (70, 74, 9), (44, 82, 8), (62, 86, 7)):
        D.ell(x - r, y - r, x + r, y + r, (40, 40, 46))
        D.ell(x - r / 2, y - r / 1.4, x, y - r / 3, (120, 120, 135), False)


def _feu(D, o):
    D.poly([(50, 6), (70, 34), (80, 60), (72, 84), (50, 94), (28, 84), (20, 60), (32, 40), (40, 52)], C["orange"])
    D.poly([(50, 40), (62, 60), (60, 80), (50, 88), (40, 80), (38, 62)], C["jaune"], False)


def _bus(D, o):
    col = o.get("couleur", C["rouge"])
    D.rect(8, 14, 92, 82, col, 8)
    for y in (22, 50):
        for x in (14, 34, 54, 74):
            D.rect(x, y, x + 14, y + 18, C["ciel"], 2)
    D.ell(18, 74, 36, 92, N); D.ell(64, 74, 82, 92, N)
    D.ell(24, 80, 30, 86, C["gris"], False); D.ell(70, 80, 76, 86, C["gris"], False)


def _ecole(D, o):
    D.rect(12, 40, 88, 92, C["creme"], 2); D.poly([(6, 42), (50, 14), (94, 42)], C["brun"])
    D.line([(50, 14), (50, 2)], N, 3); D.poly([(50, 2), (66, 6), (50, 10)], C["rouge"])
    D.rect(42, 64, 58, 92, C["bleu"], 2)
    for x in (18, 68):
        D.rect(x, 52, x + 14, 66, C["ciel"], 2)


def _stop(D, o):
    import math as _m
    pts = [(50 + 44 * _m.cos(_m.radians(22.5 + 45 * i)), 50 + 44 * _m.sin(_m.radians(22.5 + 45 * i))) for i in range(8)]
    D.poly(pts, C["rouge"]); D.text(50, 54, "STOP", 24, W_)


def _couvercle(D, o):
    D.poly([(4, 70), (14, 46), (40, 34), (60, 34), (86, 46), (96, 70)], o.get("couleur", C["ciel"]))
    D.rect(40, 18, 60, 36, C["gris"], 6)


def _vent(D, o):
    for y, l in ((30, 66), (50, 80), (70, 56)):
        D.line([(8, y), (8 + l, y)], N, 11)
        D.line([(8, y), (8 + l, y)], C["bleu"], 6)
        D.arc((l - 6, y - 16, l + 14, y), 200, 450, N, 9)
        D.arc((l - 6, y - 16, l + 14, y), 200, 450, C["bleu"], 5)
    if o.get("barre", False):
        D.line([(14, 90), (86, 10)], C["rouge"], 10)


def _flocon(D, o):
    col = o.get("couleur", C["ciel"])
    import math as _m
    for i in range(3):
        a = _m.radians(90 + 60 * i)
        dx, dy = 40 * _m.cos(a), 40 * _m.sin(a)
        D.line([(50 - dx, 50 - dy), (50 + dx, 50 + dy)], N, 11)
        D.line([(50 - dx, 50 - dy), (50 + dx, 50 + dy)], col, 6)
    D.ell(42, 42, 58, 58, W_)


def _poumons(D, o):
    col = o.get("couleur", C["rose"])
    D.poly([(44, 26), (30, 22), (14, 44), (10, 80), (22, 90), (44, 80)], col)
    D.poly([(56, 26), (70, 22), (86, 44), (90, 80), (78, 90), (56, 80)], col)
    D.line([(50, 6), (50, 40)], N, 7); D.line([(50, 38), (40, 48)], N, 5); D.line([(50, 38), (60, 48)], N, 5)


def _chaussures(D, o):
    for x in (6, 52):
        D.poly([(x + 6, 40), (x + 22, 40), (x + 24, 62), (x + 40, 70), (x + 42, 84), (x + 4, 84)], C["brun"])
        D.line([(x + 4, 80), (x + 42, 80)], N, 3)


def _zone(D, o):
    D.ell(6, 6, 94, 94, W_); D.ell(14, 14, 86, 86, W_, False)
    for x, y, r in ((40, 62, 9), (50, 48, 11), (60, 34, 9)):
        D.ell(x - r, y - r, x + r, y + r, C["gris"])
    D.d.ellipse(D.p(8, 8, 92, 92), outline=(220, 50, 50), width=int(9 * D.k))
    D.line([(22, 22), (78, 78)], (220, 50, 50), 9)


def _soleil(D, o):
    import math as _m
    for i in range(8):
        a = _m.radians(45 * i)
        D.line([(50 + 30 * _m.cos(a), 50 + 30 * _m.sin(a)), (50 + 46 * _m.cos(a), 50 + 46 * _m.sin(a))], C["orange"], 7)
    D.ell(24, 24, 76, 76, C["jaune"])


DESSINS = dict(parchemin=_parchemin, livre=_livre, plume=_plume, calendrier=_calendrier, horloge=_horloge,
               sablier=_sablier, frise=_frise, globe=_globe, carte_monde=_carte_monde, carte_france=_carte_france,
               bateau=_bateau, train=_train, avion=_avion, fusee=_fusee, planete=_planete, etoile=_etoile,
               loupe=_loupe, ampoule=_ampoule, engrenage=_engrenage, microscope=_microscope, fiole=_fiole,
               adn=_adn, coupe=_coupe, medaille=_medaille, chronometre=_chrono, appareil_photo=_appareil,
               note=_note, colonnes=_colonnes, immeubles=_immeubles, maison=_maison, usine=_usine, arbre=_arbre,
               goutte=_goutte, thermometre=_thermo, journal=_journal, fleche=_fleche, bulle=_bulle,
               carte_texte=_carte_texte, silhouette=_silhouette, coche=_coche, cerveau=_cerveau, calmar=_calmar,
               cellule=_cellule, oeil=_oeil, fontaine=_fontaine, oeuf=_oeuf, bambou=_bambou,
               croix_soin=_croix_soin, chercheur=_chercheur, point_interro=_point_interro, recette=_recette,
               nuage=_nuage, fumee=_fumee, charbon=_charbon, feu=_feu, bus=_bus, ecole=_ecole, stop=_stop,
               couvercle=_couvercle, vent=_vent, flocon=_flocon, poumons=_poumons, chaussures=_chaussures,
               zone_sans_fumee=_zone, soleil=_soleil)
NOMS = sorted(DESSINS)


# ---------- ajoutés le 2026-12-05 après-midi (Rome antique, archéologie) ----------
def _colisee(D, o):
    pierre = o.get("couleur", (232, 205, 160))
    fonce = (190, 160, 115)
    D.poly([(4, 90), (4, 34), (14, 24), (86, 14), (96, 20), (96, 90)], pierre)
    D.poly([(60, 18), (86, 14), (96, 20), (96, 90), (60, 90)], fonce)
    for y0, y1 in ((32, 48), (54, 70), (74, 88)):
        D.line([(4, y0 - 4), (96, y0 - 4)], N, 2.4)
        for i, x in enumerate(range(8, 92, 12)):
            D.rect(x, y0, x + 8, y1, (120, 95, 70), 4)
    D.line([(4, 90), (96, 90)], N, 3)


def _bloc_marbre(D, o):
    D.rect(4, 26, 96, 74, (240, 238, 232), 3)
    D.line([(10, 34), (30, 40), (44, 36)], (200, 200, 205), 2)
    D.line([(60, 64), (78, 60), (92, 66)], (200, 200, 205), 2)
    import random
    r = random.Random(7)
    for i in range(int(o.get("trous", 26))):
        x = 10 + r.random() * 80; y = 34 + r.random() * 32
        D.ell(x - 2, y - 2, x + 2, y + 2, (70, 70, 80), False)


def _lettre_bronze(D, o):
    D.rect(14, 8, 86, 92, (205, 140, 60), 10)
    D.text(50, 54, o.get("lettre", "D"), 70, (120, 70, 20))
    D.ell(20, 14, 34, 24, (250, 210, 140), False)


def _laser(D, o):
    D.rect(8, 30, 52, 70, C["gris"], 8); D.rect(46, 40, 62, 60, (90, 90, 100), 3)
    D.ell(16, 40, 30, 54, C["bleu"])
    D.poly([(62, 46), (96, 20), (96, 80), (62, 54)], (90, 160, 255, 150), False)
    D.line([(62, 50), (96, 50)], (40, 110, 255), 3)
    D.rect(24, 70, 34, 90, (90, 90, 100), 2)


def _couronne_laurier(D, o):
    col = o.get("couleur", C["vert"])
    D.arc((14, 14, 86, 86), 100, 260, N, 9); D.arc((14, 14, 86, 86), 100, 260, (60, 130, 60), 5)
    D.arc((14, 14, 86, 86), 280, 440, N, 9); D.arc((14, 14, 86, 86), 280, 440, (60, 130, 60), 5)
    import math as _m
    for a in range(110, 255, 22):
        for s in (1, -1):
            aa = _m.radians(a if s == 1 else 180 - a)
            x, y = 50 + 36 * _m.cos(aa), 50 + 36 * _m.sin(aa)
            D.ell(x - 7, y - 4, x + 7, y + 4, col)


def _tresor(D, o):
    D.rect(10, 40, 90, 90, C["brun"], 6); D.rect(6, 28, 94, 46, (140, 90, 50), 6)
    D.rect(42, 40, 58, 58, C["jaune"], 3)
    for x, y in ((24, 24), (40, 18), (58, 20), (74, 26)):
        D.ell(x - 9, y - 9, x + 9, y + 9, C["jaune"])


def _trappe(D, o):
    D.rect(6, 40, 94, 94, (200, 170, 120), 2)
    for x in range(16, 94, 14):
        D.line([(x, 40), (x, 94)], (150, 115, 75), 2)
    D.rect(30, 52, 70, 82, (60, 45, 35), 2)
    D.poly([(30, 52), (70, 52), (78, 16), (38, 16)], (215, 180, 125))
    D.line([(50, 52), (50, 6)], N, 3); D.ell(46, 2, 54, 10, C["gris"])


DESSINS.update(colisee=_colisee, bloc_marbre=_bloc_marbre, lettre_bronze=_lettre_bronze, laser=_laser,
               couronne_laurier=_couronne_laurier, tresor=_tresor, trappe=_trappe)
NOMS = sorted(DESSINS)


# ---------- ajoutés le 2026-12-06 (son, enregistrement, inventions du XIXe) ----------
def _cylindre_etain(D, o):
    D.rect(14, 30, 86, 70, (200, 205, 215), 6)
    for x in range(22, 82, 7):
        D.line([(x, 32), (x + 3, 68)], (150, 155, 165), 1.6)
    D.ell(6, 30, 22, 70, (215, 220, 230)); D.ell(78, 30, 94, 70, (185, 190, 200))


def _manivelle(D, o):
    D.ell(36, 36, 64, 64, C["gris"]); D.line([(50, 50), (82, 22)], N, 10)
    D.line([(50, 50), (82, 22)], C["gris"], 6); D.rect(74, 8, 92, 30, C["brun"], 6)


def _aiguille(D, o):
    D.ell(22, 8, 78, 40, C["creme"]); D.ell(30, 14, 70, 34, (230, 210, 170), False)
    D.rect(44, 38, 56, 62, C["gris"], 2)
    D.poly([(44, 62), (56, 62), (50, 94)], (120, 125, 135))


def _phonographe(D, o):
    D.rect(6, 72, 94, 88, C["brun"], 3)
    D.rect(16, 64, 24, 74, C["gris"], 1); D.rect(76, 64, 84, 74, C["gris"], 1)
    D.rect(10, 46, 90, 66, (200, 205, 215), 6)
    for x in range(18, 86, 6):
        D.line([(x, 48), (x + 2, 64)], (150, 155, 165), 1.4)
    D.line([(90, 56), (98, 56), (98, 40)], N, 4)
    D.rect(92, 34, 100, 44, C["brun"], 2)
    D.rect(42, 34, 52, 48, C["gris"], 2)
    D.ell(30, 14, 64, 36, C["creme"]); D.ell(38, 19, 56, 31, (230, 210, 170), False)


def _feuille_etain(D, o):
    D.poly([(14, 22), (80, 14), (88, 76), (20, 86)], (205, 210, 220))
    D.line([(24, 30), (76, 24)], W_, 3); D.line([(26, 50), (80, 44)], (170, 175, 185), 2)
    D.line([(28, 70), (82, 64)], (170, 175, 185), 2)


def _telegraphe(D, o):
    D.rect(8, 70, 92, 86, C["brun"], 3)
    D.rect(20, 52, 80, 60, C["gris"], 2); D.rect(44, 60, 56, 72, C["gris"], 1)
    D.rect(66, 36, 80, 54, N, 4); D.ell(64, 28, 82, 42, N)
    D.line([(10, 78), (2, 78), (2, 30)], N, 3)
    for k, y in enumerate((20, 28, 36)):
        D.rect(84, y, 84 + (6 if k % 2 else 14), y + 4, C["orange"], 1, False)


def _telephone(D, o):
    D.rect(22, 50, 78, 90, C["brun"], 6)
    D.ell(36, 58, 64, 84, C["creme"]); D.ell(44, 66, 56, 76, N)
    D.line([(30, 50), (30, 26)], N, 5); D.line([(70, 50), (70, 26)], N, 5)
    D.rect(16, 14, 84, 30, N, 10)


def _cylindre_cire(D, o):
    D.rect(26, 14, 74, 86, (110, 70, 40), 6)
    D.ell(26, 6, 74, 22, (150, 100, 60)); D.ell(36, 10, 64, 18, (90, 55, 30), False)
    for y in range(30, 82, 8):
        D.line([(28, y), (72, y)], (140, 95, 60), 1.6)


def _disque(D, o):
    D.ell(6, 6, 94, 94, N)
    for r in (40, 34, 28):
        D.arc((50 - r, 50 - r, 50 + r, 50 + r), 200, 300, (90, 90, 100), 1.6)
    D.ell(34, 34, 66, 66, o.get("couleur", C["rouge"])); D.ell(47, 47, 53, 53, W_)


def _enveloppe(D, o):
    D.rect(8, 24, 92, 80, C["creme"], 4)
    D.line([(10, 26), (50, 56), (90, 26)], N, 3)
    D.ell(40, 46, 60, 66, o.get("couleur", C["rouge"]))


def _agneau(D, o):
    for cx, cy in ((34, 44), (50, 38), (66, 44), (30, 58), (50, 62), (70, 58)):
        D.ell(cx - 14, cy - 14, cx + 14, cy + 14, W_)
    D.ell(64, 26, 92, 50, (60, 55, 60)); D.ell(78, 32, 84, 38, W_)
    for x in (34, 46, 58, 70):
        D.rect(x, 70, x + 6, 90, (60, 55, 60), 2)


def _drapeau_usa(D, o):
    D.line([(12, 6), (12, 96)], N, 4)
    D.rect(14, 12, 92, 62, W_, 1)
    for i in range(0, 7, 2):
        D.rect(14, 12 + i * 7.1, 92, 12 + (i + 1) * 7.1, C["rouge"], 0, False)
    D.rect(14, 12, 48, 40, C["bleu"], 0, False)
    for i in range(3):
        for j in range(3):
            D.ell(19 + j * 10, 17 + i * 8, 23 + j * 10, 21 + i * 8, W_, False)
    D.rect(14, 12, 92, 62, None, 1)


def _drapeau_france(D, o):
    D.line([(12, 6), (12, 96)], N, 4)
    D.rect(14, 12, 40, 62, C["bleu"], 0, False); D.rect(40, 12, 66, 62, W_, 0, False)
    D.rect(66, 12, 92, 62, C["rouge"], 0, False); D.rect(14, 12, 92, 62, None, 1)


def _ondes(D, o):
    col = o.get("couleur", C["orange"])
    for r in (16, 30, 44):
        D.arc((10 - r, 50 - r, 10 + r, 50 + r), -55, 55, col, 7)


def _smartphone(D, o):
    D.rect(26, 6, 74, 94, N, 10); D.rect(30, 14, 70, 82, C["ciel"], 3, False)
    D.ell(46, 85, 54, 92, C["gris"], False)
    D.rect(34, 30, 66, 44, W_, 6, False); D.rect(34, 52, 60, 66, C["vert"], 6, False)


DESSINS.update(cylindre_etain=_cylindre_etain, manivelle=_manivelle, aiguille=_aiguille, phonographe=_phonographe,
               feuille_etain=_feuille_etain, telegraphe=_telegraphe, telephone=_telephone,
               cylindre_cire=_cylindre_cire, disque=_disque, enveloppe=_enveloppe, agneau=_agneau,
               drapeau_usa=_drapeau_usa, drapeau_france=_drapeau_france, ondes=_ondes, smartphone=_smartphone)


# ---- natation (ajoutés le 6/12 actu) ----
def _nageur(D, o):
    """Nageur neutre de profil, en crawl, dans l'eau (bonnet coloré, lunettes)."""
    D.rect(4, 56, 96, 92, C["ciel"], 10)
    D.poly([(18, 62), (70, 54), (84, 62), (34, 70)], (240, 200, 160))
    D.line([(60, 58), (66, 30), (86, 26)], N, 11)
    D.line([(60, 58), (66, 30), (86, 26)], (240, 200, 160), 7)
    D.ell(70, 44, 92, 64, o.get("couleur", C["bleu"]))
    D.rect(80, 52, 92, 57, N, 2, False)
    for x in (8, 30, 52):
        D.arc((x, 52, x + 22, 66), 200, 340, W_, 3)
    D.line([(6, 76), (16, 72), (26, 76)], W_, 3)


def _piscine(D, o):
    """Bassin vu de dessus avec couloirs et lignes d'eau."""
    D.rect(6, 14, 94, 86, C["bleu"], 6)
    for y in (32, 50, 68):
        for i, x in enumerate(range(16, 84, 7)):
            D.ell(x, y - 2.5, x + 5, y + 2.5, C["rouge"] if i % 2 else W_, False)
    D.rect(6, 14, 14, 86, (220, 225, 235), 2)
    D.rect(86, 14, 94, 86, (220, 225, 235), 2)


def _plot(D, o):
    D.poly([(20, 40), (80, 30), (80, 50), (20, 56)], W_)
    D.rect(30, 52, 70, 92, (220, 225, 235), 3)
    D.text(50, 74, o.get("num", "4"), 22)


def _drapeau_japon(D, o):
    D.line([(12, 6), (12, 96)], N, 4)
    D.rect(14, 12, 92, 62, W_, 1)
    D.ell(40, 24, 66, 50, C["rouge"], False)


def _drapeau_chine(D, o):
    D.line([(12, 6), (12, 96)], N, 4)
    D.rect(14, 12, 92, 62, (222, 41, 16), 1)
    D.d.regular_polygon((26 * D.k, 26 * D.k, 7 * D.k), 5, fill=(255, 222, 0))
    for x, y in ((38, 18), (42, 24), (42, 31), (38, 37)):
        D.d.regular_polygon((x * D.k, y * D.k, 2.4 * D.k), 5, fill=(255, 222, 0))


def _jambe(D, o):
    """Cuisse et jambe avec éclairs de douleur."""
    D.poly([(30, 8), (58, 8), (60, 52), (56, 88), (40, 88), (36, 52)], (240, 200, 160))
    D.ell(30, 84, 66, 96, (240, 200, 160))
    for (x, y) in ((70, 24), (12, 40), (70, 56)):
        D.poly([(x, y), (x + 10, y + 2), (x + 6, y + 9), (x + 14, y + 13), (x + 2, y + 11), (x + 5, y + 5)], C["jaune"])


def _podium(D, o):
    D.rect(36, 30, 64, 92, C["jaune"], 2); D.text(50, 50, "1", 20)
    D.rect(8, 50, 36, 92, (205, 210, 220), 2); D.text(22, 66, "2", 18)
    D.rect(64, 62, 92, 92, (215, 150, 90), 2); D.text(78, 76, "3", 18)


def _micro(D, o):
    D.rect(38, 8, 62, 52, (120, 125, 135), 12)
    for y in (18, 26, 34, 42):
        D.line([(42, y), (58, y)], (80, 85, 95), 1.6)
    D.arc((28, 26, 72, 66), 0, 180, N, 4)
    D.line([(50, 66), (50, 84)], N, 4); D.rect(34, 84, 66, 92, N, 3)


def _sieste(D, o):
    D.rect(10, 50, 90, 86, W_, 18)
    D.line([(24, 64), (76, 64)], (200, 205, 215), 2)
    D.text(64, 34, "Z", 20, C["bleu"]); D.text(80, 18, "z", 14, C["bleu"]); D.text(48, 44, "z", 12, C["bleu"])


def _cube_eau(D, o):
    """Grande piscine en forme de cube bleu à bulles (vue simple)."""
    D.rect(10, 22, 90, 88, C["ciel"], 2)
    for x, y, r in [(22, 34, 8), (42, 32, 9), (64, 36, 10), (80, 30, 7), (30, 54, 10),
                    (54, 58, 8), (76, 56, 9), (20, 76, 8), (44, 76, 9), (68, 78, 8)]:
        D.ell(x - r, y - r, x + r, y + r, (170, 220, 250), True, max(1, int(1.6 * D.k)))


DESSINS.update(nageur=_nageur, piscine=_piscine, plot=_plot, drapeau_japon=_drapeau_japon,
               drapeau_chine=_drapeau_chine, jambe=_jambe, podium=_podium, micro=_micro, sieste=_sieste,
               cube_eau=_cube_eau)

NOMS = sorted(DESSINS)


@lru_cache(maxsize=256)
def _symbole(nom, taille, opts):
    D = _D(taille)
    DESSINS[nom](D, dict(opts))
    return D.fin(taille)


def symbole(nom, taille, **o):
    """Image RGBA carrée taille x taille. Options : jour, mois (calendrier),
    titre (journal), couleur (etoile, fiole, fleche, silhouette, calmar, cellule...)."""
    return _symbole(nom, int(taille), tuple(sorted(o.items())))


# ---------- ajoutés le 2026-12-07 (espace, photo de la Terre) ----------
def _terre(D, o):
    """Terre vue de l'espace, entièrement éclairée : océan, continent stylisé,
    nuages blancs, calotte polaire. sud_haut=True met la calotte en haut."""
    import math as _m
    D.ell(6, 6, 94, 94, (40, 110, 215))
    afr = [(40, 20), (58, 18), (66, 30), (70, 44), (62, 56), (58, 70), (50, 78), (46, 66), (42, 52), (34, 44), (32, 30)]
    ara = [(66, 26), (78, 30), (76, 40), (68, 38)]
    mad = [(68, 62), (72, 60), (72, 70), (68, 72)]
    cal = [(30, 82), (42, 79), (58, 79), (70, 82), (64, 90), (50, 92), (36, 90)]
    nuages = [(20, 46, 34, 54), (68, 50, 86, 58), (24, 66, 44, 74), (56, 78, 76, 84), (48, 8, 66, 14)]
    if o.get("sud_haut"):
        f = lambda pts: [(100 - x, 100 - y) for x, y in pts]
        afr, ara, mad, cal = f(afr), f(ara), f(mad), f(cal)
        nuages = [(100 - x1, 100 - y1, 100 - x0, 100 - y0) for x0, y0, x1, y1 in nuages]
    D.poly(afr, (120, 175, 80), False); D.poly(ara, (215, 180, 110), False); D.poly(mad, (120, 175, 80), False)
    D.poly(cal, (250, 252, 255), False)
    for b in nuages:
        D.d.rounded_rectangle(D.p(*b), radius=4 * D.k, fill=(255, 255, 255, 215))
    D.ell(6, 6, 94, 94, None)
    D.arc((14, 14, 86, 86), 200, 250, (255, 255, 255, 160), 3)


def _lune(D, o):
    D.ell(10, 10, 90, 90, (215, 215, 222))
    for x, y, r in ((34, 32, 9), (62, 40, 6), (44, 64, 11), (70, 68, 5), (26, 56, 4)):
        D.ell(x - r, y - r, x + r, y + r, (180, 180, 190), True, max(1, int(1.8 * D.k)))


def _capsule(D, o):
    """Vaisseau générique : cône gris clair, module cylindrique, tuyère."""
    D.poly([(50, 8), (68, 38), (32, 38)], (225, 228, 235))
    D.ell(45, 22, 55, 32, C["ciel"])
    D.rect(30, 38, 70, 74, (200, 205, 215), 2)
    D.line([(30, 50), (70, 50)], N, 2); D.line([(30, 62), (70, 62)], N, 2)
    D.poly([(40, 74), (60, 74), (66, 90), (34, 90)], (120, 125, 135))
    D.poly([(42, 90), (58, 90), (50, 99)], C["orange"], False)


def _astronaute(D, o):
    """Astronaute générique : combinaison blanche, casque à visière dorée."""
    D.rect(30, 46, 70, 92, (245, 245, 248), 10)
    D.rect(16, 50, 32, 80, (245, 245, 248), 8); D.rect(68, 50, 84, 80, (245, 245, 248), 8)
    D.rect(38, 58, 62, 72, C["bleu"], 3)
    D.ell(28, 6, 72, 50, (245, 245, 248))
    D.ell(35, 15, 65, 42, (230, 170, 60))
    D.arc((40, 19, 58, 36), 200, 260, (255, 240, 200), 3)


def _hublot(D, o):
    """Hublot rond avec la Terre dedans."""
    D.ell(4, 4, 96, 96, (150, 155, 165))
    D.ell(14, 14, 86, 86, (15, 20, 45))
    for x, y in ((24, 30), (70, 22), (78, 60), (30, 74)):
        D.ell(x - 1.5, y - 1.5, x + 1.5, y + 1.5, W_, False)
    for a in range(0, 360, 45):
        import math as _m
        x, y = 50 + 43 * _m.cos(_m.radians(a)), 50 + 43 * _m.sin(_m.radians(a))
        D.ell(x - 2.5, y - 2.5, x + 2.5, y + 2.5, (90, 95, 105), False)
    D.ell(34, 34, 66, 66, (40, 110, 215))
    D.poly([(44, 40), (54, 38), (58, 48), (52, 60), (47, 52)], (120, 175, 80), False)


def _photos(D, o):
    """Pile de photos (tirages) avec une petite Terre."""
    for i, (dx, dy) in enumerate(((-10, 8), (-4, 4), (2, 0))):
        D.rect(18 + dx, 18 + dy, 78 + dx, 82 + dy, W_, 2)
    D.rect(24, 24, 74, 68, (15, 20, 45), 1)
    D.ell(38, 33, 60, 55, (40, 110, 215))
    D.poly([(46, 37), (52, 36), (55, 44), (50, 52), (47, 46)], (120, 175, 80), False)


def _frontiere(D, o):
    """Panneau frontière barré (pas de frontière)."""
    D.line([(10, 70), (90, 70)], N, 4)
    for x in range(14, 90, 14):
        D.line([(x, 70), (x, 50)], N, 3.5)
    D.line([(10, 54), (90, 54)], (200, 60, 60), 4)
    D.ell(28, 8, 72, 52, W_); D.line([(36, 16), (64, 44)], (220, 50, 50), 6)
    D.line([(10, 70), (90, 70)], N, 4)


DESSINS.update(terre=_terre, lune=_lune, capsule=_capsule, astronaute=_astronaute, hublot=_hublot,
               photos=_photos, frontiere=_frontiere)
NOMS = sorted(DESSINS)


# ---------- ajoutés le 2026-12-07 (actu sport auto, Formule 1) ----------
def _voiture_f1(D, o):
    """Monoplace vue de profil, couleur au choix, numéro sur le capot (num)."""
    c = o.get("couleur", C["bleu"])
    D.rect(4, 40, 16, 58, c, 2)                       # aileron arrière
    D.poly([(10, 58), (30, 48), (52, 42), (62, 44), (86, 54), (96, 58), (96, 64), (10, 66)], c)
    D.poly([(44, 46), (52, 36), (60, 36), (62, 44)], (60, 65, 80))  # arceau / pilote
    D.ell(50, 34, 60, 44, o.get("casque", C["jaune"]))
    D.rect(84, 60, 98, 66, c, 1)                      # aileron avant
    D.line([(30, 54), (80, 56)], W_, 2.5)
    if o.get("num"):
        D.text(72, 59, str(o["num"]), 9, W_)
    for x in (24, 78):
        D.ell(x - 12, 52, x + 12, 76, (35, 35, 40))
        D.ell(x - 5, 59, x + 5, 69, (150, 155, 165))


def _casque(D, o):
    """Casque de pilote, couleur au choix, visière sombre."""
    c = o.get("couleur", C["bleu"])
    D.poly([(18, 70), (14, 46), (24, 22), (50, 12), (76, 20), (88, 44), (88, 70), (60, 80), (30, 80)], c)
    D.poly([(34, 40), (84, 38), (88, 56), (40, 58)], (40, 50, 70))
    D.line([(40, 44), (78, 43)], (150, 190, 255), 2.5)
    D.line([(20, 66), (86, 66)], W_, 3)


def _damier(D, o):
    """Drapeau à damier (arrivée)."""
    D.line([(12, 4), (12, 96)], N, 4)
    D.rect(14, 10, 90, 62, W_, 1)
    for i in range(6):
        for j in range(4):
            if (i + j) % 2 == 0:
                D.rect(14 + i * 12.7, 10 + j * 13, 14 + (i + 1) * 12.7, 10 + (j + 1) * 13, N, 0, False)
    D.rect(14, 10, 90, 62, None, 1)


def _pneu(D, o):
    """Pneu de course vu de face, bande de couleur (jaune = medium, rouge = tendre)."""
    D.ell(8, 8, 92, 92, (35, 35, 40))
    D.ell(22, 22, 78, 78, o.get("couleur", C["jaune"]), False)
    D.ell(28, 28, 72, 72, (35, 35, 40), False)
    D.ell(36, 36, 64, 64, (170, 175, 185))
    D.ell(46, 46, 54, 54, (90, 95, 105))


def _feux(D, o):
    """Feux de départ : 5 feux rouges (allumes = nombre allumé)."""
    n = o.get("allumes", 5)
    D.rect(4, 30, 96, 64, (40, 40, 45), 6)
    for i in range(5):
        x = 13 + i * 18
        D.ell(x - 7, 40, x + 7, 54, (235, 50, 50) if i < n else (90, 30, 30))
    D.line([(50, 30), (50, 8)], N, 4)


def _circuit(D, o):
    """Tracé de circuit stylisé vu de dessus, ligne de départ à damier."""
    pts = [(14, 70), (14, 34), (28, 18), (52, 24), (60, 40), (80, 22), (90, 36), (86, 66), (60, 84), (26, 86)]
    D.line(pts + [pts[0]], N, 13)
    D.line(pts + [pts[0]], (120, 125, 135), 8)
    D.line(pts + [pts[0]], W_, 1.2)
    for j in range(3):
        D.rect(9 + j * 3.4, 50, 12.4 + j * 3.4, 53, N if j % 2 == 0 else W_, 0, False)


def _grille(D, o):
    """Grille de départ vue de dessus : cases en quinconce, la 1re en orange (pole)."""
    D.rect(18, 2, 82, 98, (120, 125, 135), 4)
    for k in range(4):
        x = 26 if k % 2 == 0 else 54
        y = 8 + k * 22
        D.rect(x, y, x + 20, y + 16, C["orange"] if k == 0 else W_, 2)
        D.text(x + 10, y + 9, str(k + 1), 10)


def _mur_pneus(D, o):
    """Mur de pneus (protection au bord de la piste)."""
    for r, y in enumerate((62, 44, 26)):
        for i in range(5 - r % 2):
            x = 10 + i * 18 + (9 if r % 2 else 0)
            D.ell(x, y, x + 18, y + 18, (35, 35, 40))
            D.ell(x + 5, y + 5, x + 13, y + 13, C["rouge"] if (i + r) % 2 else W_, False)


def _route_soleil(D, o):
    """Désert avec gratte-ciel et soleil couchant (golfe, Abou Dabi)."""
    D.rect(4, 10, 96, 90, (255, 200, 130), 8)
    D.ell(56, 22, 84, 50, (255, 140, 60), False)
    for x, h in ((14, 34), (26, 48), (40, 30)):
        D.rect(x, 74 - h, x + 10, 74, (90, 80, 120), 1)
    D.poly([(4, 74), (96, 70), (96, 90), (4, 90)], (230, 190, 120))
    D.line([(4, 82), (96, 80)], (120, 125, 135), 4)


DESSINS.update(voiture_f1=_voiture_f1, casque=_casque, damier=_damier, pneu=_pneu, feux=_feux,
               circuit=_circuit, grille=_grille, mur_pneus=_mur_pneus, route_soleil=_route_soleil)
NOMS = sorted(DESSINS)


# ---------- ajoutés le 2026-12-08 (histoire, Lyon et les lumignons) ----------
OR = (240, 190, 50)
NUIT = (30, 40, 90)


def _flamme(D, x, y, s=1.0):
    D.poly([(x, y - 12 * s), (x + 5 * s, y - 2 * s), (x, y + 3 * s), (x - 5 * s, y - 2 * s)], C["orange"])
    D.poly([(x, y - 7 * s), (x + 2.5 * s, y - 1 * s), (x, y + 1.5 * s), (x - 2.5 * s, y - 1 * s)], C["jaune"], False)


def _pluie(D, o):
    """Nuage gris avec des gouttes de pluie."""
    for i, x in enumerate((24, 38, 52, 66, 80)):
        y = 60 + (i % 2) * 8
        D.line([(x, y), (x - 6, y + 22)], C["bleu"], 5)
    D.ell(14, 24, 48, 56, (150, 160, 175)); D.ell(34, 10, 74, 50, (150, 160, 175))
    D.ell(56, 24, 88, 56, (150, 160, 175)); D.rect(22, 36, 80, 56, (150, 160, 175), 10, False)
    D.line([(20, 56), (82, 56)], N, 3.2)


def _bougie(D, o):
    """Bougie blanche allumée."""
    D.rect(36, 36, 64, 92, W_, 4)
    D.line([(50, 36), (50, 28)], N, 3)
    _flamme(D, 50, 24, 1.6)


def _verre(D, o):
    """Petit verre cannelé coloré, vide."""
    col = o.get("couleur", C["rouge"])
    D.poly([(26, 30), (74, 30), (68, 92), (32, 92)], col)
    for x in (38, 50, 62):
        D.line([(x, 34), (x - (x - 50) * 0.1, 88)], tuple(min(255, c + 60) for c in col), 3)


def _lumignon(D, o):
    """Lumignon : bougie dans un petit verre coloré, avec une lueur."""
    col = o.get("couleur", C["rouge"])
    D.ell(14, 6, 86, 78, (255, 220, 120, 90), False)
    D.poly([(26, 44), (74, 44), (68, 94), (32, 94)], col)
    for x in (38, 50, 62):
        D.line([(x, 48), (x - (x - 50) * 0.1, 90)], tuple(min(255, c + 60) for c in col), 3)
    D.rect(36, 40, 64, 50, W_, 3)
    D.line([(50, 40), (50, 34)], N, 3)
    _flamme(D, 50, 30, 1.5)


def _fenetre_lumignon(D, o):
    """Fenêtre la nuit avec un lumignon sur le rebord."""
    col = o.get("couleur", C["rouge"])
    D.rect(14, 6, 86, 80, (240, 225, 200), 4)
    D.rect(22, 12, 78, 72, NUIT, 2)
    D.ell(30, 30, 70, 72, (255, 200, 90, 120), False)
    D.line([(50, 12), (50, 72)], (240, 225, 200), 4); D.line([(22, 40), (78, 40)], (240, 225, 200), 4)
    D.rect(8, 78, 92, 88, (200, 170, 130), 2)
    D.poly([(40, 62), (60, 62), (57, 78), (43, 78)], col)
    D.line([(50, 62), (50, 57)], N, 2.5)
    _flamme(D, 50, 54, 1.0)


def _ville_nuit(D, o):
    """Ville la nuit : immeubles aux fenêtres éclairées, petites flammes, étoiles."""
    D.rect(2, 6, 98, 94, NUIT, 8)
    for x, y in ((14, 16), (40, 12), (66, 20), (86, 14), (26, 28)):
        D.ell(x - 1.5, y - 1.5, x + 1.5, y + 1.5, W_, False)
    for x0, h, c in ((6, 50, (90, 70, 110)), (24, 62, (110, 90, 130)), (46, 44, (90, 70, 110)),
                     (64, 58, (110, 90, 130)), (82, 40, (90, 70, 110))):
        D.rect(x0, 92 - h, x0 + 16, 92, c, 1)
        for yy in range(int(96 - h), 88, 9):
            for xx in (x0 + 3, x0 + 9):
                D.rect(xx, yy, xx + 4, yy + 5, C["jaune"], 0, False)
    D.rect(2, 88, 98, 94, (60, 50, 70), 2, False)


def _colline_chapelle(D, o):
    """Colline verte avec une petite chapelle et un clocher surmonté d'une
    statue dorée (pas de basilique : elle n'existait pas en 1852)."""
    if o.get("nuit"):
        D.rect(2, 2, 98, 98, NUIT, 8)
        D.ell(52, 0, 92, 40, (255, 210, 90, 110), False)
    D.poly([(2, 96), (14, 66), (34, 52), (60, 50), (82, 60), (98, 80), (98, 96)], (110, 175, 90))
    D.rect(40, 36, 64, 54, (245, 235, 215), 2)
    D.poly([(38, 38), (52, 28), (66, 38)], (200, 110, 80))
    D.rect(66, 22, 76, 54, (245, 235, 215), 1)
    D.poly([(65, 23), (71, 16), (77, 23)], (200, 110, 80))
    D.ell(68.5, 3, 73.5, 8, OR); D.poly([(71, 7), (74, 16), (68, 16)], OR)
    if o.get("nuit"):
        for x, y in ((46, 44), (56, 44), (70, 30)):
            D.rect(x, y, x + 4, y + 5, C["jaune"], 0, False)


def _statue_doree(D, o):
    """Statue dorée stylisée sur un socle (forme simple, aucun visage)."""
    D.ell(38, 4, 88, 54, (255, 230, 130, 80), False)
    D.rect(36, 82, 64, 96, (200, 195, 185), 2)
    D.poly([(50, 24), (64, 34), (68, 82), (32, 82), (36, 34)], OR)
    D.ell(42, 8, 58, 24, OR)
    D.line([(38, 40), (24, 30)], N, 7); D.line([(38, 40), (24, 30)], OR, 4)
    D.line([(62, 40), (76, 30)], N, 7); D.line([(62, 40), (76, 30)], OR, 4)
    D.line([(44, 46), (56, 46)], (200, 150, 30), 2.5); D.line([(42, 62), (58, 62)], (200, 150, 30), 2.5)


def _crue(D, o):
    """Rivière en crue : vagues au-dessus des quais, maison les pieds dans l'eau."""
    D.rect(56, 28, 88, 66, (245, 225, 200), 2); D.poly([(52, 30), (72, 12), (92, 30)], (200, 110, 80))
    D.rect(66, 46, 76, 66, (140, 100, 70), 1)
    D.rect(2, 56, 98, 96, (70, 140, 215), 6)
    for y in (62, 74, 86):
        pts = [(x, y + 3 * math.sin(x / 6)) for x in range(6, 95, 3)]
        D.line(pts, W_, 3)


def _citoyen(D, o):
    """Silhouette neutre en habit du 19e siècle (chapeau haut-de-forme ou bonnet)."""
    col = o.get("couleur", (90, 100, 130))
    D.poly([(22, 96), (26, 56), (38, 46), (62, 46), (74, 56), (78, 96)], col)
    D.ell(36, 16, 64, 44, (240, 210, 180))
    if o.get("bonnet"):
        D.poly([(34, 26), (50, 6), (66, 26)], col)
    else:
        D.rect(38, 2, 62, 20, N, 2); D.rect(30, 18, 70, 23, N, 2)


DESSINS.update(pluie=_pluie, bougie=_bougie, verre=_verre, lumignon=_lumignon, fenetre_lumignon=_fenetre_lumignon,
               ville_nuit=_ville_nuit, colline_chapelle=_colline_chapelle, statue_doree=_statue_doree, crue=_crue,
               citoyen=_citoyen)
NOMS = sorted(DESSINS)


# ---------- ajoutés le 2026-12-08 (actu dinosaures) ----------
def _raptor(D, o):
    """Petit dinosaure à plumes, de profil vers la droite (style plat, original).
    couleur, masque=True (bandeau de voleur sur les yeux)."""
    col = o.get("couleur", (200, 120, 60))
    fonce = tuple(max(0, c - 60) for c in col)
    clair = tuple(min(255, c + 70) for c in col)
    # queue en plumes
    D.poly([(40, 46), (14, 40), (2, 34), (4, 44), (2, 52), (16, 52), (40, 58)], fonce)
    # pattes
    for x0, x1 in ((46, 42), (56, 60)):
        D.line([(x0, 60), (x1, 76), (x1 + 4, 90)], N, 7); D.line([(x0, 60), (x1, 76), (x1 + 4, 90)], (235, 180, 70), 4)
        D.line([(x1 + 4, 90), (x1 + 12, 91)], N, 4); D.line([(x1 + 2, 84), (x1 - 3, 80)], N, 3.5)
    # corps
    D.ell(28, 36, 68, 64, col)
    D.ell(42, 48, 64, 62, clair, False)
    # cou et tête
    D.poly([(56, 42), (66, 24), (76, 26), (68, 48)], col)
    D.ell(60, 12, 84, 32, col)
    D.poly([(80, 18), (97, 25), (95, 28), (80, 30)], col)
    D.line([(82, 27), (95, 27)], N, 2)
    # crête de plumes
    for x, y in ((62, 14), (66, 10), (58, 20)):
        D.poly([(x, y + 4), (x - 6, y - 4), (x + 4, y)], fonce)
    if o.get("masque"):
        D.rect(62, 16, 84, 24, N, 3, False)
        D.ell(70, 17, 76, 23, W_, False)
    else:
        D.ell(70, 17, 77, 24, W_); D.ell(72, 19, 76, 23, N, False)
    # bras en plumes
    D.poly([(60, 46), (74, 56), (70, 60), (58, 54)], fonce)
    D.line([(73, 57), (77, 61)], N, 3)


def _dinde(D, o):
    """Dinde ronde avec sa roue de plumes."""
    for i, c in enumerate([(200, 80, 50), (230, 150, 60), (150, 90, 50), (230, 150, 60), (200, 80, 50)]):
        a = math.radians(200 + i * 35)
        x, y = 44 + 34 * math.cos(a), 46 + 34 * math.sin(a)
        D.ell(x - 13, y - 17, x + 13, y + 17, c)
    D.line([(44, 72), (40, 90)], (235, 160, 60), 4); D.line([(54, 72), (58, 90)], (235, 160, 60), 4)
    D.ell(26, 36, 72, 80, (130, 80, 50))
    D.ell(62, 22, 84, 44, (170, 120, 90))
    D.poly([(84, 30), (94, 34), (84, 37)], (255, 200, 60))
    D.ell(76, 36, 84, 52, C["rouge"])
    D.ell(72, 27, 77, 32, N, False)


def _crane_dino(D, o):
    """Crâne de petit dinosaure carnivore, de profil, avec ses ouvertures.
    marque=True entoure en orange les petits trous des nerfs et les jointures."""
    os_ = (245, 235, 210)
    D.poly([(6, 40), (30, 22), (62, 20), (94, 34), (96, 44), (70, 52), (40, 62), (12, 60)], os_)
    D.ell(16, 30, 36, 50, (90, 70, 60))       # orbite
    D.poly([(42, 32), (58, 30), (60, 44), (44, 48)], (90, 70, 60))  # fenêtre
    D.ell(68, 34, 80, 42, (90, 70, 60))       # narine
    D.poly([(14, 64), (40, 64), (80, 56), (92, 50), (90, 56), (60, 70), (20, 74)], os_)  # mâchoire
    for x in range(44, 92, 7):
        D.poly([(x, 50 - (x - 44) * 0.2), (x + 3, 57 - (x - 44) * 0.2), (x + 6, 50 - (x - 44) * 0.2)], W_)
    if o.get("marque"):
        for x, y in ((62, 26), (84, 38)):
            D.ell(x - 3, y - 3, x + 3, y + 3, N, False)
        D.line([(38, 24), (40, 60)], (120, 90, 70), 2)
        for x, y, r in ((62, 26, 7), (84, 38, 7), (39, 42, 8)):
            D.arc((x - r, y - r, x + r, y + r), 0, 360, C["orange"], 3)


def _fossile(D, o):
    """Dalle de roche avec un squelette de petit dinosaure."""
    D.rect(4, 16, 96, 86, (200, 175, 140), 10)
    for x, y in ((14, 24), (80, 76), (20, 74), (86, 26)):
        D.ell(x - 3, y - 2, x + 3, y + 2, (170, 145, 110), False)
    bone = (250, 245, 230)
    D.line([(16, 46), (34, 52), (56, 50), (70, 42)], bone, 4)
    for x in range(36, 58, 5):
        D.line([(x, 50), (x + 2, 62)], bone, 2.5)
    D.ell(68, 32, 86, 46, bone); D.ell(74, 36, 79, 41, (200, 175, 140), False)
    D.line([(42, 58), (40, 72), (46, 80)], bone, 3.5); D.line([(52, 58), (56, 72), (62, 80)], bone, 3.5)
    D.arc((58, 72, 70, 84), 180, 300, bone, 3)


def _desert(D, o):
    """Désert de dunes sous le soleil."""
    D.rect(4, 14, 96, 88, (255, 235, 190), 8)
    D.ell(66, 20, 86, 40, C["jaune"])
    d1 = [(4, 88), (4, 62)] + [(x, 66 - 16 * math.sin(math.pi * (x - 4) / 60)) for x in range(4, 66, 4)] + [(64, 88)]
    D.poly(d1, (235, 190, 110), False)
    d2 = [(36, 88)] + [(x, 74 - 18 * math.sin(math.pi * (x - 36) / 70)) for x in range(36, 97, 4)] + [(96, 74), (96, 88)]
    D.poly(d2, (220, 165, 90), False)
    D.rect(4, 14, 96, 88, None, 8)


def _os(D, o):
    D.line([(24, 76), (76, 24)], N, 16); D.line([(24, 76), (76, 24)], (250, 245, 230), 11)
    for x, y in ((16, 74), (26, 84), (74, 16), (84, 26)):
        D.ell(x - 10, y - 10, x + 10, y + 10, (250, 245, 230))


def _felin(D, o):
    """Tête de grand félin : type lion, tigre ou leopard."""
    t = o.get("type", "lion")
    if t == "lion":
        for i in range(12):
            a = i * math.pi / 6
            x, y = 50 + 34 * math.cos(a), 52 + 34 * math.sin(a)
            D.ell(x - 14, y - 14, x + 14, y + 14, (190, 100, 40))
    base = (240, 170, 70) if t != "leopard" else (245, 200, 100)
    if t == "tigre":
        base = (245, 140, 40)
    D.ell(20, 18, 36, 36, base); D.ell(64, 18, 80, 36, base)
    D.ell(22, 22, 78, 82, base)
    if t == "tigre":
        for x0, y0, x1, y1 in ((50, 24, 50, 36), (30, 40, 40, 44), (70, 40, 60, 44), (28, 56, 38, 58), (72, 56, 62, 58)):
            D.line([(x0, y0), (x1, y1)], N, 4)
    if t == "leopard":
        for x, y in ((34, 34), (64, 32), (50, 28), (30, 66), (70, 66), (40, 46), (62, 48)):
            D.ell(x - 3, y - 3, x + 3, y + 3, (120, 80, 40), False)
    D.ell(36, 44, 44, 54, N, False); D.ell(56, 44, 64, 54, N, False)
    D.ell(42, 58, 58, 74, (255, 235, 200), False)
    D.poly([(46, 60), (54, 60), (50, 66)], (120, 60, 50))


def _sauropode(D, o):
    """Grand dinosaure à long cou (silhouette générique)."""
    col = o.get("couleur", (110, 170, 110))
    D.poly([(8, 70), (24, 62), (40, 60), (36, 66)], col)
    for x in (34, 44, 60, 70):
        D.rect(x, 66, x + 8, 92, col, 3)
    D.ell(28, 44, 82, 76, col)
    D.poly([(70, 52), (80, 20), (88, 18), (82, 56)], col)
    D.ell(78, 8, 96, 22, col)
    D.ell(88, 12, 92, 16, N, False)


DESSINS.update(raptor=_raptor, dinde=_dinde, crane_dino=_crane_dino, fossile=_fossile, desert=_desert, os=_os,
               felin=_felin, sauropode=_sauropode)
NOMS = sorted(DESSINS)


# ---- ajoutés le 9/12 (histoire : la souris d'Engelbart) ----
def _curseur(D, o):
    """Flèche de pointeur d'ordinateur."""
    D.poly([(30, 10), (30, 80), (46, 64), (58, 90), (70, 84), (58, 60), (80, 58)], W_)


def _souris_bois(D, o):
    """Première souris : boîte en bois vue de dessus, un bouton rouge, fil en queue.
    roues=True : vue de dessous avec deux roulettes à angle droit."""
    bois, fonce = (205, 150, 90), (150, 100, 55)
    D.line([(50, 22), (50, 12), (62, 6), (80, 8), (94, 4)], N, 7)
    D.line([(50, 22), (50, 12), (62, 6), (80, 8), (94, 4)], (90, 90, 95), 4)
    D.rect(20, 20, 80, 92, bois, 8)
    for y in (34, 50, 66, 80):
        D.line([(26, y), (74, y + 2)], fonce, 1.6)
    if o.get("roues"):
        D.rect(26, 40, 74, 50, (60, 60, 65), 3)
        D.ell(40, 36, 60, 54, (190, 190, 200))
        D.rect(44, 54, 56, 86, (60, 60, 65), 3)
        D.ell(40, 60, 60, 80, (190, 190, 200))
    else:
        D.rect(58, 24, 74, 34, (220, 60, 60), 3)


def _souris_moderne(D, o):
    col = o.get("couleur", (240, 240, 245))
    D.line([(50, 18), (50, 8), (66, 4), (90, 6)], N, 6)
    D.ell(24, 16, 76, 94, col)
    D.line([(50, 18), (50, 46)], N, 3)
    D.line([(24, 46), (76, 46)], N, 2.5)
    D.rect(46, 24, 54, 38, (120, 125, 135), 4)


def _console_1968(D, o):
    """Poste de travail des années 1960 : écran rond-carré à texte vert sur un meuble."""
    D.rect(8, 60, 92, 92, (150, 160, 170), 4)
    D.rect(16, 8, 84, 62, (190, 195, 200), 8)
    D.rect(22, 14, 78, 56, (20, 40, 30), 6)
    for i, y in enumerate((22, 30, 38, 46)):
        D.line([(28, y), (28 + (40 if i % 2 == 0 else 30), y)], (110, 255, 140), 2.6)
    D.rect(20, 70, 66, 84, (225, 225, 220), 3)
    for x in range(24, 64, 6):
        D.line([(x, 75), (x + 3, 75)], N, 2); D.line([(x, 80), (x + 3, 80)], N, 2)
    D.rect(72, 68, 86, 86, (205, 150, 90), 4)


def _ecran_fenetres(D, o):
    """Écran avec plusieurs fenêtres et un pointeur."""
    D.rect(6, 10, 94, 78, (60, 65, 75), 6)
    D.rect(12, 16, 88, 72, (200, 230, 255), 3)
    for (x0, y0, x1, y1, c) in ((16, 20, 54, 50, (255, 255, 255)), (40, 34, 84, 68, (255, 245, 210))):
        D.rect(x0, y0, x1, y1, c, 2)
        D.rect(x0, y0, x1, y0 + 6, (255, 138, 31), 2)
        for y in range(y0 + 12, y1 - 3, 6):
            D.line([(x0 + 4, y), (x1 - 6, y)], (150, 150, 160), 1.8)
    D.rect(40, 78, 60, 88, (60, 65, 75), 0)
    D.rect(28, 86, 72, 94, (60, 65, 75), 3)
    D.poly([(62, 44), (62, 62), (66, 58), (70, 66), (73, 64), (69, 57), (75, 57)], W_)


def _lien(D, o):
    """Texte avec un mot souligné bleu (lien) et une main-curseur."""
    D.rect(6, 22, 94, 72, W_, 6)
    D.line([(14, 36), (40, 36)], (150, 150, 160), 4)
    D.line([(46, 36), (84, 36)], (40, 100, 230), 5)
    D.line([(46, 42), (84, 42)], (40, 100, 230), 2.5)
    D.line([(14, 56), (70, 56)], (150, 150, 160), 4)
    D.poly([(60, 44), (60, 74), (67, 67), (73, 80), (79, 77), (73, 65), (82, 64)], W_)


def _camera_video(D, o):
    D.rect(10, 34, 66, 74, (70, 75, 85), 6)
    D.poly([(66, 46), (90, 34), (90, 74), (66, 62)], (70, 75, 85))
    D.ell(16, 18, 34, 36, (70, 75, 85)); D.ell(36, 18, 54, 36, (70, 75, 85))
    D.ell(20, 44, 32, 56, (235, 72, 72), False)


def _appel_video(D, o):
    """Écran partagé en deux avec deux silhouettes neutres."""
    D.rect(4, 12, 96, 84, (60, 65, 75), 6)
    for x0, c in ((10, (200, 230, 255)), (52, (255, 230, 200))):
        D.rect(x0, 18, x0 + 38, 78, c, 3)
        D.ell(x0 + 11, 30, x0 + 27, 46, (130, 135, 150), False)
        D.d.pieslice(D.p(x0 + 4, 48, x0 + 34, 84), 180, 360, fill=(130, 135, 150))
    D.ell(84, 20, 92, 28, (235, 72, 72), False)


def _public(D, o):
    """Foule vue de dos (têtes et épaules)."""
    cols = [(110, 120, 140), (150, 110, 90), (90, 110, 150), (130, 130, 110), (120, 90, 120)]
    k = 0
    for rang, (y, r) in enumerate(((50, 9), (66, 10), (84, 11))):
        for x in range(10 + rang * 4, 96, 2 * r + 4):
            c = cols[k % len(cols)]; k += 1
            D.d.pieslice(D.p(x - r - 3, y, x + r + 3, y + 2 * r + 6), 180, 360, fill=c, outline=N, width=D.lw)
            D.ell(x - r * 0.6, y - r * 1.1, x + r * 0.6, y + r * 0.2, c)


def _ordinateur(D, o):
    """Ordinateur de bureau générique : écran, unité centrale, clavier."""
    col = o.get("couleur", (225, 220, 205))
    D.rect(12, 8, 76, 58, col, 6)
    D.rect(18, 14, 70, 50, (200, 230, 255), 3)
    D.ell(36, 22, 52, 38, (255, 205, 60))
    D.rect(36, 58, 52, 66, col, 0)
    D.rect(80, 20, 96, 74, col, 4)
    D.line([(84, 30), (92, 30)], N, 2.5)
    D.rect(6, 70, 74, 84, col, 3)
    for x in range(12, 70, 7):
        D.line([(x, 77), (x + 3, 77)], N, 2)


def _brevet(D, o):
    """Document officiel avec un sceau."""
    D.rect(18, 6, 82, 94, W_, 3)
    D.text(50, 18, "BREVET", 11)
    for y in (32, 42, 52, 62):
        D.line([(26, y), (74, y)], (150, 150, 160), 2.5)
    D.ell(52, 66, 76, 90, (235, 72, 72))
    D.ell(58, 72, 70, 84, (255, 205, 60), False)


def _pieces(D, o):
    """Pile de pièces barrée (pas d'argent)."""
    for i, y in enumerate((72, 62, 52, 42)):
        D.ell(24, y, 76, y + 16, (255, 205, 60))
    if o.get("barre", True):
        D.line([(14, 90), (86, 14)], (235, 72, 72), 9)


def _bambou_cadeau(D, o):
    D.rect(20, 50, 80, 92, (235, 72, 72), 4)
    D.rect(44, 50, 56, 92, (255, 205, 60), 0)
    for x in (34, 50, 66):
        D.rect(x - 4, 8, x + 4, 52, (122, 190, 80), 3)
        D.line([(x - 4, 26), (x + 4, 26)], N, 2.5)


DESSINS.update(curseur=_curseur, souris_bois=_souris_bois, souris_moderne=_souris_moderne,
               console_1968=_console_1968, ecran_fenetres=_ecran_fenetres, lien=_lien,
               camera_video=_camera_video, appel_video=_appel_video, public=_public, ordinateur=_ordinateur,
               brevet=_brevet, pieces=_pieces, bambou_cadeau=_bambou_cadeau)
NOMS = sorted(DESSINS)


def _souris_animal(D, o):
    """Petite souris grise de profil, longue queue (animal, style plat original)."""
    g = (175, 175, 185)
    D.line([(22, 66), (10, 60), (6, 46), (14, 36)], N, 6)
    D.line([(22, 66), (10, 60), (6, 46), (14, 36)], (240, 160, 170), 3)
    D.ell(18, 44, 72, 82, g)
    D.poly([(62, 50), (92, 66), (66, 78)], g)
    D.ell(50, 28, 72, 52, g); D.ell(55, 33, 67, 47, (255, 180, 190), False)
    D.ell(76, 58, 82, 64, N, False)
    D.ell(88, 62, 96, 70, (255, 140, 160))
    D.line([(84, 70), (98, 74)], N, 1.6); D.line([(84, 68), (98, 64)], N, 1.6)
    D.rect(30, 78, 38, 88, g, 3); D.rect(56, 78, 64, 88, g, 3)


DESSINS.update(souris_animal=_souris_animal)
NOMS = sorted(DESSINS)


# ---------- ajoutés le 2026-12-09 (actu télescope spatial) ----------
def _telescope_spatial(D, o):
    """Télescope spatial générique (style Roman) : tube blanc vertical ouvert en
    haut, module doré, grand pare-soleil bleu à panneaux en bas."""
    D.poly([(8, 74), (92, 74), (82, 94), (18, 94)], (40, 70, 150))
    for x in (30, 42, 54, 66, 78):
        D.line([(x, 76), (x - 3 if x < 50 else x + 3, 92)], (120, 170, 240), 1.6)
    D.line([(14, 84), (86, 84)], (120, 170, 240), 1.6)
    D.rect(34, 58, 66, 74, (235, 190, 70), 2)
    D.line([(40, 62), (60, 62)], (190, 140, 40), 2); D.line([(40, 68), (60, 68)], (190, 140, 40), 2)
    D.rect(32, 14, 68, 60, (238, 240, 245), 3)
    D.line([(44, 16), (44, 58)], (205, 210, 220), 2.5)
    D.ell(32, 8, 68, 20, (30, 35, 60))
    D.ell(42, 11, 58, 17, (90, 140, 220), False)


def _hubble(D, o):
    """Télescope spatial ancien modèle (style Hubble), tube argent couché et deux
    panneaux solaires."""
    D.line([(50, 30), (50, 70)], N, 3)
    D.rect(30, 6, 70, 26, (50, 90, 190), 2)
    D.rect(30, 74, 70, 94, (50, 90, 190), 2)
    for x in (40, 50, 60):
        D.line([(x, 8), (x, 24)], (130, 175, 240), 1.6); D.line([(x, 76), (x, 92)], (130, 175, 240), 1.6)
    D.rect(14, 36, 80, 64, (200, 205, 215), 6)
    D.rect(14, 36, 30, 64, (170, 175, 185), 4)
    D.poly([(80, 36), (94, 30), (94, 44), (80, 44)], (220, 225, 232))
    D.ell(76, 40, 84, 60, (30, 35, 60))


def _miroir(D, o):
    """Grand miroir doré rond avec reflet."""
    D.ell(8, 8, 92, 92, (225, 170, 50))
    D.ell(16, 16, 84, 84, (255, 210, 90), False)
    D.ell(44, 44, 56, 56, (190, 140, 40))
    D.poly([(26, 34), (40, 22), (46, 26), (30, 40)], (255, 245, 200), False)


def _galaxie(D, o):
    """Galaxie spirale vue de face, sur fond de nuit rond."""
    import math as _m
    D.ell(4, 4, 96, 96, (20, 24, 55))
    for bras in range(2):
        for i in range(34):
            a = bras * _m.pi + i * 0.22
            r = 4 + i * 1.18
            x, y = 50 + r * _m.cos(a), 50 + r * _m.sin(a) * 0.9
            s = 3.6 - i * 0.06
            col = (200, 170, 255) if i % 3 else (140, 210, 255)
            D.ell(x - s, y - s, x + s, y + s, col, False)
    D.ell(40, 40, 60, 60, (255, 240, 190), False)
    D.ell(45, 45, 55, 55, (255, 255, 240), False)


def _nebuleuse(D, o):
    """Nuage de gaz coloré avec quelques étoiles."""
    D.ell(4, 4, 96, 96, (25, 20, 50))
    for (x0, y0, x1, y1, c) in ((14, 30, 62, 72, (235, 100, 170)), (40, 20, 86, 64, (150, 110, 235)),
                                (30, 50, 80, 88, (255, 150, 80)), (24, 24, 56, 50, (90, 180, 240))):
        D.ell(x0, y0, x1, y1, c, False)
    for (x, y) in ((20, 20), (78, 26), (70, 80), (28, 78), (52, 44)):
        D.ell(x - 2, y - 2, x + 2, y + 2, W_, False)


def _champ_etoiles(D, o):
    """Carré de ciel noir rempli d'étoiles (graine fixe)."""
    import random as _r
    g = _r.Random(o.get("graine", 3))
    D.rect(4, 4, 96, 96, (15, 18, 40), 4)
    n = o.get("n", 140)
    for _ in range(n):
        x, y = g.uniform(8, 92), g.uniform(8, 92)
        s = g.choice((0.7, 0.9, 1.1, 1.6))
        c = g.choice(((255, 255, 255), (255, 230, 150), (170, 210, 255), (255, 190, 160)))
        D.ell(x - s, y - s, x + s, y + s, c, False)
    for _ in range(6):
        x, y = g.uniform(14, 86), g.uniform(14, 86)
        D.ell(x - 3, y - 3, x + 3, y + 3, (255, 250, 210), False)


def _ecran_tele(D, o):
    """Télé avec une image d'étoiles qui déborde de l'écran."""
    D.rect(8, 14, 92, 74, (60, 65, 75), 6)
    D.rect(14, 20, 86, 68, (15, 18, 40), 3)
    import random as _r
    g = _r.Random(5)
    for _ in range(60):
        x, y = g.uniform(17, 83), g.uniform(23, 65); s = g.choice((0.7, 1.0, 1.4))
        D.ell(x - s, y - s, x + s, y + s, (255, 255, 230), False)
    D.rect(40, 74, 60, 84, (60, 65, 75), 0)
    D.rect(26, 84, 74, 92, (60, 65, 75), 3)


def _exoplanete(D, o):
    """Étoile jaune avec une planète bleue-verte sur son orbite."""
    D.arc((8, 30, 92, 74), 0, 360, (255, 255, 255), 2.4)
    D.ell(36, 36, 64, 64, C["jaune"])
    D.ell(70, 52, 92, 74, (70, 170, 200))
    D.poly([(76, 58), (84, 56), (86, 64), (78, 68)], (110, 200, 110), False)


def _univers(D, o):
    """Univers rond avec galaxies (points) et flèches vers l'extérieur."""
    import math as _m
    D.ell(18, 18, 82, 82, (25, 28, 70))
    for (x, y, c) in ((40, 36, (200, 170, 255)), (60, 44, (140, 210, 255)), (46, 60, (255, 200, 150)),
                      (62, 64, (200, 170, 255)), (32, 52, (140, 210, 255)), (52, 28, (255, 230, 150))):
        D.ell(x - 3, y - 3, x + 3, y + 3, c, False)
    if o.get("fleches", True):
        for i in range(8):
            a = _m.radians(45 * i + 22)
            x0, y0 = 50 + 34 * _m.cos(a), 50 + 34 * _m.sin(a)
            x1, y1 = 50 + 47 * _m.cos(a), 50 + 47 * _m.sin(a)
            D.line([(x0, y0), (x1, y1)], C["orange"], 5)


def _astronome(D, o):
    """Silhouette neutre d'astronome (femme, chignon, robe simple des années 1960)."""
    col = o.get("couleur", (150, 100, 220))
    D.ell(36, 4, 64, 32, col)
    D.ell(56, 4, 70, 18, col)
    D.poly([(28, 94), (34, 50), (40, 38), (60, 38), (66, 50), (72, 94)], col)
    D.rect(44, 36, 56, 44, col, 2, False)


DESSINS.update(telescope_spatial=_telescope_spatial, hubble=_hubble, miroir=_miroir, galaxie=_galaxie,
               nebuleuse=_nebuleuse, champ_etoiles=_champ_etoiles, ecran_tele=_ecran_tele,
               exoplanete=_exoplanete, univers=_univers, astronome=_astronome)
NOMS = sorted(DESSINS)


# ---------- ajoutés le 2026-12-10 (histoire, mètre) ----------
def regle(longueur, hauteur=90, couleur=(214, 220, 230), graduations=10, texte=None):
    """Règle horizontale RGBA (non carrée) de longueur x hauteur pixels, graduée."""
    k = 2
    im = Image.new("RGBA", (longueur * k, hauteur * k), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    L, H = longueur * k, hauteur * k
    d.rounded_rectangle([3, 3, L - 4, H - 4], radius=10, fill=couleur, outline=N, width=10)
    d.rectangle([14, 14, L - 15, 14 + H // 8], fill=tuple(min(255, c + 30) for c in couleur))
    for i in range(1, graduations):
        x = i * L / graduations
        d.line([(x, H - 8), (x, H - (H * 0.45 if i % 5 == 0 else H * 0.28))], fill=N, width=7)
    if texte:
        f = ImageFont.truetype(FONT, int(H * 0.36))
        d.text((L / 2, H * 0.34), texte, font=f, fill=N, anchor="mm")
    return im.resize((longueur, hauteur), Image.LANCZOS)


def _pinte(D, o):
    """Verre mesureur. remplissage 0..1 = hauteur du liquide (largeur constante)."""
    r = o.get("remplissage", 0.6)
    D.arc((66, 30, 94, 66), -90, 90, N, 9); D.arc((66, 30, 94, 66), -90, 90, (200, 215, 225), 4)
    D.rect(22, 8, 76, 94, (235, 245, 250), 4)
    h = 82 * r
    D.rect(25, 91 - h, 73, 91, o.get("couleur", C["jaune"]), 2, False)
    for y in (26, 42, 58, 74):
        D.line([(22, y), (33, y)], N, 2.4)


def _pied(D, o):
    """Empreinte de pied."""
    c = o.get("couleur", (240, 200, 165))
    D.ell(34, 58, 64, 94, c); D.ell(30, 26, 70, 68, c); D.rect(37, 48, 62, 78, c, 6, False)
    for x, y, r in ((36, 17, 9), (51, 13, 6.5), (62, 17, 5.5), (70, 24, 5), (76, 33, 4.5)):
        D.ell(x - r, y - r, x + r, y + r, c)


def _tissu(D, o):
    """Rouleau de tissu."""
    c = o.get("couleur", C["violet"])
    D.poly([(22, 34), (88, 34), (88, 84), (78, 78), (66, 86), (54, 78), (42, 86), (30, 78), (22, 84)], c)
    D.rect(10, 18, 92, 42, c, 10); D.ell(8, 18, 26, 42, C["creme"]); D.arc((13, 25, 21, 35), 0, 300, N, 2)


def _poids(D, o):
    """Poids de balance en métal."""
    D.ell(38, 8, 62, 32, (0, 0, 0, 0)); D.poly([(22, 88), (32, 30), (68, 30), (78, 88)], (120, 128, 145))
    if o.get("texte"):
        D.text(50, 62, o["texte"], 15, W_)


def _savant(D, o):
    """Silhouette neutre en habit du 18e siècle (tricorne, jabot). couleur = habit."""
    c = o.get("couleur", (70, 110, 180))
    D.poly([(18, 96), (24, 58), (38, 46), (62, 46), (76, 58), (82, 96)], c)
    D.poly([(43, 46), (57, 46), (54, 70), (46, 70)], W_)
    D.ell(35, 16, 65, 46, (240, 210, 180))
    D.poly([(18, 18), (32, 16), (38, 4), (62, 4), (68, 16), (82, 18), (66, 27), (50, 22), (34, 27)], N)


def _triangles(D, o):
    """Chaîne de triangles de mesure (triangulation)."""
    for pts in ([(20, 12), (70, 22), (34, 42)], [(70, 22), (34, 42), (76, 58)], [(34, 42), (76, 58), (28, 78)],
                [(76, 58), (28, 78), (72, 92)]):
        D.poly(pts, (255, 225, 150))
    for x, y in ((20, 12), (70, 22), (34, 42), (76, 58), (28, 78), (72, 92)):
        D.ell(x - 5, y - 5, x + 5, y + 5, C["orange"])


def _loi(D, o):
    """Parchemin titré (LOI) avec sceau."""
    D.rect(16, 8, 84, 92, C["beige"], 3)
    D.text(50, 24, o.get("titre", "LOI"), 18, N)
    for y in (42, 52, 62):
        D.line([(26, y), (74, y)], (150, 120, 80), 2.5)
    D.ell(56, 68, 76, 88, C["rouge"])


def _lingot(D, o):
    D.poly([(14, 74), (24, 40), (76, 40), (86, 74)], (200, 208, 220))
    D.poly([(24, 40), (34, 28), (86, 28), (76, 40)], (235, 240, 246))
    D.poly([(76, 40), (86, 28), (95, 62), (86, 74)], (165, 174, 190))
    D.text(50, 60, o.get("texte", "Pt"), 18, N)


def _feuilles(D, o):
    """Deux feuilles de papier superposées."""
    D.rect(30, 8, 84, 80, (235, 240, 248), 2); D.rect(16, 20, 70, 92, W_, 2)
    for y in (36, 48, 60, 72):
        D.line([(25, y), (61, y)], C["gris"], 2.5)


DESSINS.update(pinte=_pinte, pied=_pied, tissu=_tissu, poids=_poids, savant=_savant, triangles=_triangles, loi=_loi,
               lingot=_lingot, feuilles=_feuilles)
NOMS = sorted(DESSINS)


# ---------- ajoutés le 2026-12-10 (actu serpent) ----------
def _corps_serpent(D, pts, ep, col, rayure=None, taches=None, couleur2=None, sens=(1, 0)):
    """Corps sinueux : pts = centres du tronc (queue vers tête), ep = rayon max."""
    n = len(pts)
    ray = [ep * min(1.0, 0.18 + 2.2 * i / n) for i in range(n)]
    for (x, y), r in zip(pts, ray):
        D.ell(x - r - 1.7, y - r - 1.7, x + r + 1.7, y + r + 1.7, N, False)
    for i, ((x, y), r) in enumerate(zip(pts, ray)):
        c = couleur2 if couleur2 and i > n // 2 else col
        D.ell(x - r, y - r, x + r, y + r, c, False)
    if taches:
        for i in range(n // 10, n - 4, max(1, n // 14)):
            (x, y), r = pts[i], ray[i] * 0.42
            D.ell(x - r, y - r, x + r, y + r, taches, False)
    if rayure:
        D.line(pts[n // 12:], rayure, ep * 0.55)
    # tête, yeux, langue
    x, y = pts[-1]; dx, dy = sens; c = couleur2 or col
    r = ep * 1.55
    lx, ly = x + dx * r * 1.1, y + dy * r * 1.1
    D.line([(lx, ly), (lx + dx * 7, ly + dy * 7)], C["rouge"], 1.8)
    D.line([(lx + dx * 10 - dy * 3, ly + dy * 10 - dx * 3), (lx + dx * 7, ly + dy * 7),
            (lx + dx * 10 + dy * 3, ly + dy * 10 + dx * 3)], C["rouge"], 1.8)
    D.ell(x - r, y - r, x + r, y + r, c)
    for s in (-1, 1):
        ex, ey = x + dx * r * 0.25 - dy * s * r * 0.5, y + dy * r * 0.25 + dx * s * r * 0.5
        e = r * 0.3
        D.ell(ex - e, ey - e, ex + e, ey + e, W_, False); D.ell(ex - e * .55, ey - e * .55, ex + e * .55, ey + e * .55, N, False)


def _serpent(D, o):
    """Serpent vu de dessus. couleur, couleur2 (moitié avant), rayure (couleur ou
    None), taches (couleur ou None), ombre=True (silhouette mystère)."""
    pts = [(6 + 70 * i / 160, 50 + 15 * math.sin(i / 160 * 2 * math.pi * 1.6)) for i in range(161)]
    if o.get("ombre"):
        for i, (x, y) in enumerate(pts):
            r = 7.5 * min(1, .18 + 2.2 * i / 161)
            D.ell(x - r, y - r, x + r, y + r, (60, 64, 78), False)
        x, y = pts[-1]; D.ell(x - 10, y - 10, x + 10, y + 10, (60, 64, 78), False)
        D.text(x, y, "?", 15, W_)
        return
    _corps_serpent(D, pts, 7, o.get("couleur", (120, 130, 80)), o.get("rayure"), o.get("taches"), o.get("couleur2"))


def _bocal(D, o):
    """Bocal de collection. contenu : serpent (défaut), ombre, bambou, vide."""
    ct = o.get("contenu", "serpent")
    D.rect(22, 20, 78, 95, (225, 240, 246), 10)
    D.rect(25.5, 32, 74.5, 91.5, (250, 232, 178) if ct != "bambou" else (225, 245, 220), 8, False)
    pts = [(50 + 15 * math.sin(i / 120 * 2 * math.pi * 1.7), 85 - 40 * i / 120) for i in range(121)]
    if ct == "serpent":
        _corps_serpent(D, pts, 5, o.get("couleur", (120, 130, 80)), o.get("rayure", (255, 240, 170)), sens=(0, -1))
    elif ct == "ombre":
        for x, y in pts:
            D.ell(x - 5, y - 5, x + 5, y + 5, (60, 64, 78), False)
        D.ell(41, 36, 59, 54, (60, 64, 78), False); D.text(50, 45, "?", 13, W_)
    elif ct == "bambou":
        for x in (34, 45, 56):
            D.rect(x, 34, x + 9, 90, C["vert"], 3)
            for y in (50, 68):
                D.line([(x, y), (x + 9, y)], N, 2)
    D.line([(70.5, 27), (70.5, 40)], (255, 255, 255), 3)
    D.rect(18, 8, 82, 23, o.get("bouchon", C["brun"]), 4)


def _etagere(D, o):
    """Étagère de bocaux de collection."""
    D.rect(4, 4, 96, 96, (150, 105, 70), 3)
    g = [(120, 130, 80), (200, 120, 80), (110, 150, 190), (170, 110, 170)]
    for li, y in enumerate((10, 53)):
        D.rect(9, y, 91, y + 37, (95, 65, 45), 1, False)
        for k in range(4):
            x = 11 + k * 20
            D.rect(x, y + 8, x + 16, y + 36, (245, 232, 190), 3)
            D.rect(x - .5, y + 3, x + 16.5, y + 10, C["gris"], 2)
            D.line([(x + 8 + 3.5 * math.sin(j / 3), y + 15 + j) for j in range(18)], g[(k + li) % 4], 4)


def _montagne(D, o):
    """Haute montagne enneigée. etoile=True pose une étoile au sommet."""
    h = 34 if o.get("etoile") else 12
    D.poly([(4, 92), (30, h + 34), (42, h + 44), (60, 92)], (120, 140, 120))
    D.poly([(18, 92), (56, h), (96, 92)], (105, 125, 160))
    D.poly([(56, h), (70, h + 27), (62, h + 22), (55, h + 31), (48, h + 22), (41.5, h + 30)], W_)
    if o.get("etoile"):
        p = []
        for i in range(10):
            r = 17 if i % 2 == 0 else 7.5
            a = -math.pi / 2 + i * math.pi / 5
            p.append((56 + r * math.cos(a), 19 + r * math.sin(a)))
        D.poly(p, C["jaune"])


def _foret_nuages(D, o):
    """Forêt de montagne noyée dans les nuages."""
    D.rect(4, 6, 96, 94, (190, 220, 235), 5)
    D.poly([(6, 92), (6, 60), (30, 32), (52, 52), (74, 24), (94, 50), (94, 92)], (130, 165, 150), False)
    for x, y, s in ((18, 58, 1), (36, 50, 1.15), (55, 60, 1), (74, 48, 1.2), (87, 64, .9)):
        D.rect(x - 2, y + 14 * s, x + 2, y + 30 * s, C["brun"], 0)
        D.ell(x - 10 * s, y - 8 * s, x + 10 * s, y + 18 * s, (60, 145, 85))
    for y, x0, x1 in ((40, 8, 46), (30, 56, 92), (78, 7, 60), (86, 38, 93), (64, 60, 93)):
        D.d.rounded_rectangle(D.p(x0, y - 5, x1, y + 6), radius=5.5 * D.k, fill=(255, 255, 255, 235))


def _drapeau_mexique(D, o):
    """Drapeau simplifié : trois bandes et un rond brun à la place des armoiries."""
    D.line([(12, 8), (12, 96)], N, 4)
    D.rect(13, 16, 93, 64, W_, 0)
    D.rect(13, 16, 40, 64, (0, 120, 80), 0); D.rect(66, 16, 93, 64, (205, 40, 55), 0)
    D.ell(47, 34, 59, 46, (165, 120, 70), False)


def _carte_mexique(D, o):
    """Carte simplifiée du Mexique. point=True marque l'est (Veracruz)."""
    D.rect(4, 12, 96, 88, C["ciel"], 4)
    D.poly([(14, 22), (34, 24), (48, 30), (60, 38), (62, 54), (68, 64), (76, 66), (79, 56), (90, 54), (88, 66), (80, 76),
            (72, 80), (56, 72), (42, 62), (34, 48), (26, 34)], C["vert"])
    D.poly([(11, 23), (15, 24), (27, 50), (23, 50)], C["vert"])
    if o.get("point"):
        D.ell(59, 55, 71, 67, C["orange"])


def _ecailles(D, o):
    """Gros plan d'écailles."""
    D.ell(6, 6, 94, 94, (150, 165, 95))
    for r in range(6):
        for c in range(6):
            x, y = 16 + c * 14 + (r % 2) * 7, 20 + r * 12
            if (x - 50) ** 2 + (y - 50) ** 2 < 34 ** 2:
                D.poly([(x, y - 8), (x + 7, y), (x, y + 8), (x - 7, y)], (175, 190, 110) if c != 2 else (255, 240, 170))


DESSINS.update(serpent=_serpent, bocal=_bocal, etagere=_etagere, montagne=_montagne, foret_nuages=_foret_nuages,
               drapeau_mexique=_drapeau_mexique, carte_mexique=_carte_mexique, ecailles=_ecailles)
NOMS = sorted(DESSINS)


# ---------- ajoutés le 2026-12-11 (gaz hilarant, anesthésie) ----------
def _dent(D, o):
    """Grosse molaire blanche. douleur=True ajoute des éclairs, sourire=True un visage content."""
    D.poly([(22, 22), (34, 12), (50, 18), (66, 12), (78, 22), (80, 44), (72, 62), (68, 90), (58, 92), (54, 70),
            (46, 70), (42, 92), (32, 90), (28, 62), (20, 44)], W_)
    D.line([(36, 26), (40, 34)], (210, 215, 225), 3)
    if o.get("sourire"):
        D.ell(36, 36, 42, 44, N); D.ell(58, 36, 64, 44, N); D.arc((38, 40, 62, 58), 20, 160, N, 3)
    if o.get("douleur"):
        for (x, y) in ((4, 14), (84, 10), (86, 52)):
            D.poly([(x, y), (x + 10, y + 2), (x + 6, y + 9), (x + 14, y + 13), (x + 2, y + 11), (x + 5, y + 5)], C["jaune"])


def _sac_gaz(D, o):
    """Sac de gaz en tissu (ballon) avec tuyau et embout en bois."""
    D.ell(10, 8, 66, 64, o.get("couleur", (150, 200, 235)))
    D.arc((18, 16, 50, 48), 200, 260, W_, 4)
    D.rect(32, 60, 44, 70, C["brun"], 2)
    D.line([(38, 70), (44, 84), (62, 88), (80, 82)], N, 7); D.line([(38, 70), (44, 84), (62, 88), (80, 82)], (120, 120, 120), 4)
    D.rect(78, 76, 94, 88, C["brun"], 3)
    D.text(38, 36, "GAZ", 13, N)


def _pince(D, o):
    """Pince de dentiste (davier) qui tient une dent si dent=True."""
    D.line([(18, 92), (44, 50), (52, 22)], N, 9); D.line([(18, 92), (44, 50), (52, 22)], C["gris"], 6)
    D.line([(40, 94), (50, 52), (60, 24)], N, 9); D.line([(40, 94), (50, 52), (60, 24)], C["gris"], 6)
    D.ell(42, 44, 54, 56, C["gris"])
    if o.get("dent"):
        D.poly([(44, 4), (54, 0), (66, 4), (68, 16), (62, 26), (58, 22), (54, 26), (48, 16)], W_)


def _scene(D, o):
    """Scène de spectacle avec rideaux rouges et projecteur."""
    D.rect(4, 6, 96, 94, (60, 40, 70), 3)
    D.rect(8, 70, 92, 90, (190, 130, 70), 1)
    D.poly([(4, 6), (30, 6), (22, 40), (14, 70), (4, 70)], (205, 40, 55))
    D.poly([(96, 6), (70, 6), (78, 40), (86, 70), (96, 70)], (205, 40, 55))
    D.rect(4, 6, 96, 16, (170, 25, 40), 1)
    D.poly([(40, 16), (60, 16), (72, 70), (28, 70)], (255, 240, 170, 120), False)


def _affiche(D, o):
    """Affiche ancienne de spectacle (texte en option : titre)."""
    D.rect(14, 4, 86, 96, (245, 225, 175), 2)
    D.rect(20, 10, 80, 90, (245, 225, 175), 1)
    t = o.get("titre", "GAZ")
    D.text(50, 26, t, 15 if len(t) < 6 else 11, (180, 40, 40))
    D.line([(26, 38), (74, 38)], N, 2)
    D.text(50, 52, "HA HA", 13, N)
    for y in (66, 74, 82):
        D.line([(28, y), (72, y)], (150, 120, 80), 2.5)


def _monsieur(D, o):
    """Silhouette neutre d'homme vers 1840 : haut-de-forme, redingote. couleur = redingote."""
    c = o.get("couleur", (60, 70, 110))
    D.poly([(18, 96), (24, 58), (38, 46), (62, 46), (76, 58), (82, 96)], c)
    D.poly([(44, 46), (56, 46), (53, 62), (47, 62)], W_)
    D.ell(35, 18, 65, 48, (240, 210, 180))
    D.rect(36, 2, 64, 20, N, 1); D.rect(28, 17, 72, 22, N, 1)


def _fauteuil(D, o):
    """Fauteuil de dentiste ancien (bois et velours)."""
    D.rect(26, 8, 52, 56, (170, 40, 60), 6)
    D.rect(22, 50, 78, 64, (170, 40, 60), 5)
    D.rect(60, 40, 82, 48, C["brun"], 3)
    D.line([(30, 64), (26, 94)], N, 6); D.line([(70, 64), (74, 94)], N, 6)
    D.line([(30, 64), (26, 94)], C["brun"], 4); D.line([(70, 64), (74, 94)], C["brun"], 4)


def _flacon_ether(D, o):
    """Flacon de verre ancien avec étiquette (texte)."""
    D.rect(42, 4, 58, 16, C["brun"], 2)
    D.poly([(40, 16), (60, 16), (60, 30), (80, 46), (80, 92), (20, 92), (20, 46), (40, 30)], (200, 230, 245))
    D.poly([(24, 62), (76, 62), (76, 88), (24, 88)], (230, 245, 255), False)
    D.rect(28, 50, 72, 74, (250, 245, 225), 2)
    D.text(50, 63, o.get("texte", "ÉTHER"), 10 if len(o.get("texte", "ÉTHER")) > 4 else 12, N)


def _eclair(D, o):
    """Éclair jaune de douleur."""
    D.poly([(56, 4), (22, 54), (46, 54), (34, 96), (80, 38), (54, 38), (70, 4)], o.get("couleur", C["jaune"]))


def _masque_gaz(D, o):
    """Masque médical moderne (inhalation) relié à un tuyau, pour aujourd'hui."""
    D.poly([(30, 20), (70, 20), (82, 54), (50, 72), (18, 54)], (200, 235, 230))
    D.poly([(36, 28), (64, 28), (72, 52), (50, 64), (28, 52)], (230, 250, 248), False)
    D.line([(50, 72), (50, 84), (70, 92), (92, 90)], N, 8); D.line([(50, 72), (50, 84), (70, 92), (92, 90)], (120, 190, 220), 5)
    D.line([(18, 40), (4, 34)], N, 3); D.line([(82, 40), (96, 34)], N, 3)


def _lampe_bloc(D, o):
    """Lampe de bloc opératoire moderne."""
    D.line([(50, 4), (50, 30)], N, 6)
    D.ell(10, 26, 90, 66, (225, 230, 240))
    for cx, cy in ((32, 42), (50, 50), (68, 42), (40, 56), (60, 56)):
        D.ell(cx - 7, cy - 7, cx + 7, cy + 7, (255, 245, 180))
    D.poly([(22, 66), (78, 66), (94, 96), (6, 96)], (255, 250, 200, 110), False)


def _epingle(D, o):
    """Épingle à tête ronde."""
    D.line([(20, 84), (66, 30)], N, 5); D.line([(20, 84), (66, 30)], C["gris"], 3)
    D.ell(60, 12, 84, 36, C["rouge"])


def _rire(D, o):
    """Bulle « HA HA ! »."""
    D.ell(4, 10, 96, 74, C["jaune"]); D.poly([(30, 66), (22, 94), (50, 70)], C["jaune"])
    D.ell(8, 14, 92, 70, C["jaune"], False)
    D.text(50, 44, "HA HA !", 19, N)


DESSINS.update(dent=_dent, sac_gaz=_sac_gaz, pince=_pince, scene=_scene, affiche=_affiche, monsieur=_monsieur,
               fauteuil=_fauteuil, flacon_ether=_flacon_ether, eclair=_eclair, masque_gaz=_masque_gaz,
               lampe_bloc=_lampe_bloc, epingle=_epingle, rire=_rire)
NOMS = sorted(DESSINS)


# ---------- ajoutés le 2026-12-12 (Marconi, radio transatlantique) ----------
def _cerf_volant(D, o):
    """Cerf-volant en losange avec queue et long fil qui descend (antenne)."""
    D.line([(56, 50), (40, 70), (22, 82), (8, 98)], N, 2.2)
    D.line([(56, 50), (66, 64), (62, 74), (72, 84)], N, 2)
    for x, y in ((64, 66), (64, 76), (70, 82)):
        D.poly([(x - 3, y - 3), (x + 3, y - 3), (x, y + 3)], C["rouge"], False)
    D.poly([(56, 4), (84, 28), (56, 52), (30, 28)], C["jaune"])
    D.poly([(56, 4), (84, 28), (56, 28)], C["orange"], False)
    D.poly([(56, 28), (30, 28), (56, 52)], C["orange"], False)
    D.poly([(56, 4), (84, 28), (56, 52), (30, 28)], None)
    D.line([(56, 4), (56, 52)], N, 2); D.line([(30, 28), (84, 28)], N, 2)


def _pylone(D, o):
    """Station radio de 1901 : deux mâts reliés par un éventail de fils, petite cabane."""
    for x in (16, 84):
        D.poly([(x - 5, 96), (x - 1, 6), (x + 1, 6), (x + 5, 96)], C["brun"])
    for i in range(9):
        D.line([(17 + i * 8.4, 10), (50, 70)], (90, 60, 40), 1.4)
    D.line([(16, 10), (84, 10)], N, 2.5)
    D.rect(34, 68, 66, 96, C["creme"], 2)
    D.poly([(30, 70), (50, 56), (70, 70)], C["rouge"])
    D.rect(45, 80, 55, 96, C["brun"], 1)
    if o.get("ondes", True):
        for r in (8, 14):
            D.arc((50 - r, 30 - r, 50 + r, 30 + r), 200, 340, C["orange"], 3)


def _poste_radio(D, o):
    """Poste de radio ancien en bois avec haut-parleur et boutons."""
    D.rect(10, 22, 90, 90, C["brun"], 10)
    D.rect(18, 30, 82, 62, (240, 220, 170), 22)
    for x in range(24, 80, 7):
        D.line([(x, 34), (x, 58)], (170, 130, 80), 2)
    D.ell(24, 68, 40, 84, C["creme"]); D.ell(60, 68, 76, 84, C["creme"])
    D.rect(44, 72, 56, 80, N, 1, False)
    D.line([(30, 22), (20, 4)], N, 2.5); D.ell(17, 1, 23, 7, C["orange"])


def _drapeau_italie(D, o):
    D.line([(12, 8), (12, 96)], N, 4)
    D.rect(14, 12, 38, 62, (40, 160, 80), 1)
    D.rect(38, 12, 62, 62, W_, 1)
    D.rect(62, 12, 86, 62, (220, 50, 60), 1)
    D.rect(14, 12, 86, 62, None, 1)


def _morse_s(D, o):
    """Carte avec la lettre S et ses trois points en morse."""
    D.rect(4, 18, 96, 82, W_, 8)
    D.text(22, 54, "S", 40, C["rouge"])
    D.text(42, 52, "=", 24, N)
    for x in (60, 74, 88):
        D.ell(x - 5, 45, x + 5, 55, N)


def _oreille(D, o):
    """Oreille stylisée qui écoute (avec petites ondes)."""
    D.ell(28, 10, 72, 90, (240, 210, 180))
    D.arc((36, 22, 64, 70), 180, 20, N, 4)
    D.arc((42, 34, 58, 58), 200, 360, N, 3)
    for r in (10, 18):
        D.arc((10 - r, 50 - r, 10 + r, 50 + r), 300, 60, C["orange"], 3)


def _gresillement(D, o):
    """Ligne de bruit en zigzag (grésillements, parasites)."""
    pts = [(4, 50)]
    import random as _r
    g = _r.Random(3)
    for i in range(1, 24):
        pts.append((4 + i * 4, 50 + g.choice([-1, 1]) * g.randint(8, 30)))
    D.line(pts, N, 6); D.line(pts, o.get("couleur", C["jaune"]), 3.5)


def _ronfle(D, o):
    """Bulle « ZZZ ! » de ronflement."""
    D.ell(4, 10, 96, 74, C["ciel"]); D.poly([(30, 66), (22, 94), (50, 70)], C["ciel"])
    D.ell(8, 14, 92, 70, C["ciel"], False)
    D.text(50, 44, "ZZZ !", 22, N)


DESSINS.update(cerf_volant=_cerf_volant, pylone=_pylone, poste_radio=_poste_radio, drapeau_italie=_drapeau_italie,
               morse_s=_morse_s, oreille=_oreille, gresillement=_gresillement, ronfle=_ronfle)
NOMS = sorted(DESSINS)


# ---------- ajoutés le 2026-12-12 (actu BepiColombo, Mercure) ----------
def _mercure(D, o):
    """Mercure : planète grise couverte de cratères (côté nuit à droite si ombre=True)."""
    D.ell(6, 6, 94, 94, (165, 160, 155))
    for x, y, r in ((30, 30, 10), (62, 24, 6), (50, 56, 13), (76, 58, 7), (24, 64, 6), (40, 82, 5), (70, 82, 5),
                    (18, 44, 4), (84, 38, 4)):
        D.ell(x - r, y - r, x + r, y + r, (130, 125, 122), True, max(1, int(1.6 * D.k)))
        D.ell(x - r + 2, y - r + 2, x + r - 3, y + r - 3, (115, 110, 108), False)
    if o.get("ombre", True):
        D.d.chord(D.p(6, 6, 94, 94), -70, 70, fill=(60, 58, 70, 120))
    D.ell(6, 6, 94, 94, None)


def _panneau(D, x0, y0, x1, y1, n=4):
    D.rect(x0, y0, x1, y1, (40, 70, 150), 1)
    for i in range(1, n):
        x = x0 + (x1 - x0) * i / n
        D.line([(x, y0), (x, y1)], (120, 170, 240), 1.4)
    D.line([(x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)], (120, 170, 240), 1.4)


def _mpo(D, o):
    """Orbiteur européen MPO : boîte argentée, radiateur blanc, long panneau solaire, antenne."""
    D.line([(54, 50), (92, 50)], N, 3); _panneau(D, 64, 38, 96, 62, 3)
    D.rect(18, 30, 56, 72, (200, 205, 215), 3)
    D.rect(24, 36, 50, 66, (245, 245, 250), 2)
    D.ell(4, 10, 30, 36, (230, 230, 235)); D.line([(17, 23), (24, 34)], N, 3)


def _mio(D, o):
    """Orbiteur japonais Mio : tambour octogonal couvert de cellules solaires, mâts."""
    pts = [(50 + 30 * math.cos(math.radians(22.5 + 45 * i)), 50 + 18 * math.sin(math.radians(22.5 + 45 * i)))
           for i in range(8)]
    D.rect(22, 40, 78, 70, (40, 70, 150), 3)
    for x in (30, 38, 46, 54, 62, 70):
        D.line([(x, 42), (x, 68)], (120, 170, 240), 1.4)
    D.ell(22, 30, 78, 50, (200, 205, 215))
    D.ell(22, 62, 78, 80, (40, 70, 150))
    D.rect(22, 40, 78, 70, None, 3) if False else None
    D.line([(50, 32), (50, 6)], N, 2.5); D.ell(46, 2, 54, 10, C["rouge"])
    D.line([(22, 55), (4, 55)], N, 2.5); D.line([(78, 55), (96, 55)], N, 2.5)
    if o.get("tourne"):
        D.arc((10, 22, 90, 92), 200, 340, C["orange"], 4)
        D.poly([(84, 40), (94, 48), (82, 52)], C["orange"])


def _sonde_bepi(D, o):
    """BepiColombo empilée : module de transfert avec 2 grands panneaux, MPO et Mio dessus."""
    _panneau(D, 2, 60, 34, 74, 4); _panneau(D, 66, 60, 98, 74, 4)
    D.rect(34, 56, 66, 80, (200, 205, 215), 3)
    D.poly([(42, 80), (58, 80), (54, 90), (46, 90)], C["gris"])
    D.rect(36, 30, 64, 56, (245, 245, 250), 3)
    D.ell(38, 8, 62, 18, (200, 205, 215)); D.rect(38, 13, 62, 30, (40, 70, 150), 2)
    if o.get("feu"):
        D.poly([(46, 90), (54, 90), (50, 99)], C["orange"])


def _toupie(D, o):
    """Toupie qui tourne, avec traits de mouvement."""
    D.poly([(50, 96), (16, 52), (84, 52)], C["rouge"])
    D.ell(14, 40, 86, 62, C["jaune"])
    D.rect(44, 14, 56, 46, C["bleu"], 2)
    for y in (30, 70):
        D.arc((2, y - 10, 30, y + 10), 100, 260, C["orange"], 3)
        D.arc((70, y - 10, 98, y + 10), -80, 80, C["orange"], 3)


def _toboggan(D, o):
    """Toboggan : pente courbe avec une petite bille qui file en bas."""
    D.line([(10, 8), (10, 94)], N, 4); D.line([(18, 8), (18, 30)], N, 4)
    for y in (16, 24):
        D.line([(10, y), (18, y)], N, 3)
    pts = [(14, 30)] + [(14 + i * 4, 30 + 60 * (i / 20) ** 1.6) for i in range(1, 21)]
    D.line(pts, N, 12); D.line(pts, C["orange"], 8)
    D.ell(80, 74, 96, 90, C["bleu"])
    for y in (78, 86):
        D.line([(62, y), (76, y)], C["gris"], 3)


def _champ_magnetique(D, o):
    """Planète avec lignes de champ magnétique en boucles (bouclier invisible)."""
    for r in (18, 30, 42):
        D.arc((50 - r - 18, 50 - r, 50, 50 + r), 90, 270, C["violet"], 3)
        D.arc((50, 50 - r, 50 + r + 18, 50 + r), -90, 90, C["violet"], 3)
    D.ell(32, 32, 68, 68, (165, 160, 155))
    D.ell(40, 40, 48, 48, (130, 125, 122), False)
    D.ell(52, 52, 60, 60, (130, 125, 122), False)


def _vent_solaire(D, o):
    """Particules du vent solaire : flèches jaunes horizontales."""
    for y in (20, 40, 60, 80):
        D.line([(6, y), (76, y)], N, 6); D.line([(6, y), (76, y)], C["jaune"], 3.5)
        D.poly([(74, y - 7), (90, y), (74, y + 7)], C["jaune"])


def _carte_relief(D, o):
    """Carte d'une surface avec quadrillage et cratères (cartographier)."""
    D.rect(6, 14, 94, 86, (190, 185, 175), 3)
    for x in (28, 50, 72):
        D.line([(x, 16), (x, 84)], (120, 120, 130), 1.5)
    for y in (38, 62):
        D.line([(8, y), (92, y)], (120, 120, 130), 1.5)
    for x, y, r in ((24, 30, 7), (62, 50, 10), (40, 70, 6), (80, 74, 5)):
        D.ell(x - r, y - r, x + r, y + r, (150, 145, 140), True, max(1, int(1.5 * D.k)))


def _coeur_fer(D, o):
    """Coupe d'une planète : croûte grise, gros noyau de fer orange (l'intérieur)."""
    D.ell(6, 6, 94, 94, (165, 160, 155))
    D.ell(18, 18, 82, 82, (110, 105, 100))
    D.ell(26, 26, 74, 74, C["orange"])
    D.d.pieslice(D.p(6, 6, 94, 94), -90, 0, fill=(0, 0, 0, 0))
    D.text(42, 58, "Fe", 18, N)


def _vertige(D, o):
    """Spirales de tournis (étourdi)."""
    for cx, cy in ((30, 50), (70, 50)):
        D.arc((cx - 18, cy - 18, cx + 18, cy + 18), 0, 270, C["violet"], 4)
        D.arc((cx - 10, cy - 10, cx + 10, cy + 10), 90, 360, C["violet"], 4)
        D.ell(cx - 3, cy - 3, cx + 3, cy + 3, C["violet"], False)


DESSINS.update(mercure=_mercure, mpo=_mpo, mio=_mio, sonde_bepi=_sonde_bepi, toupie=_toupie, toboggan=_toboggan,
               champ_magnetique=_champ_magnetique, vent_solaire=_vent_solaire, carte_relief=_carte_relief,
               coeur_fer=_coeur_fer, vertige=_vertige)
NOMS = sorted(DESSINS)


# ---------- ajoutés le 2026-12-13 (Bételgeuse, interféromètre de Michelson) ----------
def _observatoire(D, o):
    """Observatoire à coupole, fente ouverte, sur une colline (vers 1920)."""
    D.poly([(2, 96), (20, 76), (80, 76), (98, 96)], (110, 150, 95))
    D.rect(24, 52, 76, 82, (235, 235, 240), 2)
    D.d.pieslice(D.p(22, 22, 78, 82), 180, 360, fill=(215, 220, 230), outline=N, width=D.lw)
    D.poly([(46, 24), (56, 24), (56, 52), (46, 52)], (40, 45, 70))
    D.line([(51, 36), (64, 14)], N, 7); D.line([(51, 36), (64, 14)], C["gris"], 4)
    D.rect(44, 66, 56, 82, C["brun"], 2)


def _telescope_ancien(D, o):
    """Grand télescope en treillis sur monture (type grand réflecteur 1920)."""
    D.rect(30, 82, 70, 94, C["gris"], 2)
    D.poly([(40, 82), (60, 82), (56, 62), (44, 62)], (120, 125, 135))
    D.poly([(22, 70), (36, 78), (82, 18), (68, 10)], (60, 70, 90))
    for i in range(1, 6):
        x0, y0 = 29 + i * 7.5, 74 - i * 10
        D.line([(x0 - 4, y0 - 2), (x0 + 6, y0 + 2)], C["gris"], 2)
    D.ell(64, 4, 86, 22, (40, 45, 70))
    D.ell(46, 54, 58, 66, C["orange"])
    if o.get("poutre"):
        D.line([(48, 2), (100, 40)], N, 9); D.line([(48, 2), (100, 40)], C["jaune"], 5)
        for x, y in ((52, 5), (94, 36)):
            D.ell(x - 5, y - 5, x + 5, y + 5, C["ciel"])


def _poutre_miroirs(D, o):
    """Poutre de l'interféromètre : barre longue avec 2 miroirs aux bouts
    (ecart 0..1 les rapproche), faisceaux vers le centre."""
    e = o.get("ecart", 1.0)
    D.rect(4, 44, 96, 56, C["jaune"], 2)
    for k in range(9):
        D.line([(10 + k * 10, 46), (10 + k * 10, 54)], (200, 150, 30), 1.5)
    xa, xb = 50 - 40 * e, 50 + 40 * e
    for x in (xa, xb):
        D.poly([(x - 7, 26), (x + 7, 26), (x + 7, 44), (x - 7, 44)], C["ciel"])
        D.line([(x, 8), (x, 26)], C["jaune"], 3)
    D.poly([(44, 58), (56, 58), (54, 72), (46, 72)], C["gris"])
    D.line([(xa, 36), (50, 64)], C["jaune"], 2); D.line([(xb, 36), (50, 64)], C["jaune"], 2)


def _franges(D, o):
    """Rayures de lumière (franges d'interférence). nettes=False : effacées."""
    nettes = o.get("nettes", True)
    D.ell(6, 6, 94, 94, (20, 20, 35))
    from PIL import Image as _I, ImageDraw as _ID
    cal = _I.new("RGBA", D.im.size, (0, 0, 0, 0)); cd = _ID.Draw(cal)
    for i in range(10):
        x = 6 + i * 9
        if nettes:
            col = (255, 230, 120) if i % 2 == 0 else (40, 35, 60)
        else:
            col = (150, 135, 95)
        cd.rectangle(D.p(x, 6, x + 9, 94), fill=col)
    m = _I.new("L", D.im.size, 0); _ID.Draw(m).ellipse(D.p(6, 6, 94, 94), fill=255)
    cal.putalpha(_I.composite(cal.split()[-1], m, m))
    D.im.alpha_composite(cal)
    D.d.ellipse(D.p(2, 2, 98, 98), outline=N, width=int(8 * D.k))
    D.ell(6, 6, 94, 94, None)


def _etoile_geante(D, o):
    """Étoile géante rouge (supergéante) avec halo, surface tachetée."""
    for r, a in ((48, 60), (44, 110)):
        D.d.ellipse(D.p(50 - r, 50 - r, 50 + r, 50 + r), fill=(255, 120, 60, a))
    D.ell(12, 12, 88, 88, (235, 85, 50))
    for x, y, r in ((34, 36, 9), (60, 30, 6), (62, 60, 11), (36, 66, 7)):
        D.ell(x - r, y - r, x + r, y + r, (255, 150, 80), False)


def _orion(D, o):
    """Constellation d'Orion stylisée, Bételgeuse en rouge en haut à gauche."""
    D.rect(2, 2, 98, 98, (25, 30, 60), 6)
    pts = {"b": (28, 22), "g": (70, 26), "c1": (42, 52), "c2": (50, 54), "c3": (58, 56), "s": (32, 84), "r": (74, 82)}
    for a, b in (("b", "c1"), ("g", "c3"), ("c1", "s"), ("c3", "r"), ("b", "g")):
        D.line([pts[a], pts[b]], (120, 140, 200), 1.6)
    for k, (x, y) in pts.items():
        r = 7 if k == "b" else 4
        col = (255, 110, 60) if k == "b" else (230, 240, 255)
        D.ell(x - r, y - r, x + r, y + r, col, k == "b")


def _systeme_mars(D, o):
    """Soleil au centre et orbites de Mercure à Mars ; geante=True dessine
    Bételgeuse à la place du Soleil, qui couvre presque l'orbite de Mars."""
    D.rect(2, 2, 98, 98, (20, 24, 50), 6)
    orb = [(10, C["gris"]), (16, C["orange"]), (24, C["bleu"]), (38, C["rouge"])]
    if o.get("geante"):
        D.d.ellipse(D.p(14, 14, 86, 86), fill=(235, 85, 50, 230))
    for r, col in orb:
        D.arc((50 - r, 50 - r, 50 + r, 50 + r), 0, 360, (170, 180, 210), 1.2)
        D.ell(50 + r - 3, 47, 50 + r + 3, 53, col, True, max(1, int(1.2 * D.k)))
    if not o.get("geante"):
        D.ell(46, 46, 54, 54, C["jaune"], False)


def _dome_vlt(D, o):
    """Quatre grands télescopes modernes (bâtiments cylindriques) sur un plateau désertique."""
    D.poly([(0, 92), (0, 70), (100, 70), (100, 92)], (205, 150, 100), False)
    for i, x in enumerate((6, 30, 54, 78)):
        D.rect(x, 50, x + 18, 76, (225, 228, 235), 2)
        D.d.pieslice(D.p(x, 40, x + 18, 60), 180, 360, fill=(200, 205, 215), outline=N, width=D.lw)
    D.line([(15, 58), (87, 58)], C["jaune"], 1.6)
    D.line([(10, 86), (92, 86)], C["jaune"], 2.5)


def _nuage_poussiere(D, o):
    """Nuage de poussière brun qui voile une étoile."""
    D.ell(30, 30, 70, 70, (235, 85, 50))
    for x, y, r in ((30, 44, 18), (50, 36, 20), (70, 48, 18), (44, 60, 18), (62, 62, 16)):
        D.d.ellipse(D.p(x - r, y - r, x + r, y + r), fill=(140, 105, 80, 200))


def _tige_bambou(D, o):
    """Tige de bambou verticale avec une règle (Kuroro mesure son bambou)."""
    D.rect(40, 6, 56, 94, (110, 185, 80), 3)
    for y in (28, 52, 76):
        D.line([(40, y), (56, y)], (60, 120, 50), 3)
    D.poly([(56, 30), (76, 22), (70, 32)], (90, 170, 70))
    D.rect(62, 10, 74, 94, C["jaune"], 1)
    for y in range(16, 92, 8):
        D.line([(62, y), (68, y)], N, 1.4)


def _rapporteur(D, o):
    """Angle minuscule : deux traits partant de l'œil vers les bords d'un disque (taille apparente)."""
    D.ell(4, 42, 18, 58, W_)
    D.ell(9, 47, 13, 53, N, False)
    D.ell(74, 30, 94, 70, (235, 85, 50))
    D.line([(16, 50), (84, 30)], C["orange"], 2.5); D.line([(16, 50), (84, 70)], C["orange"], 2.5)
    D.arc((24, 40, 40, 60), -16, 16, N, 2.5)


DESSINS.update(observatoire=_observatoire, telescope_ancien=_telescope_ancien, poutre_miroirs=_poutre_miroirs,
               franges=_franges, etoile_geante=_etoile_geante, orion=_orion, systeme_mars=_systeme_mars,
               dome_vlt=_dome_vlt, nuage_poussiere=_nuage_poussiere, tige_bambou=_tige_bambou,
               rapporteur=_rapporteur)
NOMS = sorted(DESSINS)


# ---------- ajoutés le 2026-12-13 (actu Géminides, étoiles filantes) ----------
def _etoile_filante(D, o):
    """Étoile filante : traînée en diagonale (du haut droit vers le bas gauche) et tête brillante.
    couleur : couleur de la traînée."""
    col = o.get("couleur", (255, 185, 50))
    for i in range(14):
        p = i / 13
        x0, y0 = 92 - p * 64, 8 + p * 64
        w = 2 + p * 9
        a = int(40 + 215 * p)
        D.d.line([(x0 * D.k, y0 * D.k), ((x0 - 6) * D.k, (y0 + 6) * D.k)], fill=col + (a,), width=max(1, int(w * D.k)))
    D.ell(16, 64, 36, 84, (255, 252, 230))
    D.line([(26, 58), (26, 90)], (255, 252, 230), 2); D.line([(10, 74), (42, 74)], (255, 252, 230), 2)


def _pluie_filantes(D, o):
    """Ciel de nuit traversé de plusieurs étoiles filantes, toutes venant du même point (radiant)."""
    import random as _r
    g = _r.Random(o.get("graine", 5))
    D.rect(2, 2, 98, 98, (18, 22, 52), 8)
    for _ in range(40):
        x, y = g.uniform(6, 94), g.uniform(6, 94)
        D.ell(x - 0.8, y - 0.8, x + 0.8, y + 0.8, W_, False)
    rx, ry = 72, 24
    for ang, L0, L1 in ((200, 10, 40), (215, 14, 50), (235, 8, 36), (250, 18, 56), (185, 16, 46), (265, 12, 40),
                        (170, 10, 30), (225, 30, 66)):
        a = math.radians(ang)
        x0, y0 = rx + L0 * math.cos(a), ry - L0 * math.sin(a)
        x1, y1 = rx + L1 * math.cos(a), ry - L1 * math.sin(a)
        for i in range(8):
            p0, p1 = i / 8, (i + 1) / 8
            D.d.line([((x0 + (x1 - x0) * p0) * D.k, (y0 + (y1 - y0) * p0) * D.k),
                      ((x0 + (x1 - x0) * p1) * D.k, (y0 + (y1 - y0) * p1) * D.k)],
                     fill=(255, 235, 150, int(60 + 195 * p1)), width=max(1, int((0.8 + 2 * p1) * D.k)))
        D.ell(x1 - 1.6, y1 - 1.6, x1 + 1.6, y1 + 1.6, (255, 252, 230), False)
    if o.get("radiant", True):
        D.ell(rx - 3, ry - 3, rx + 3, ry + 3, C["orange"], False)


def _asteroide(D, o):
    """Astéroïde rocheux en forme de patate, gris-brun, avec cratères. traine=True ajoute une traînée de poussière."""
    if o.get("traine"):
        for i in range(30):
            x = 6 + i * 1.2; y = 70 + math.sin(i * 0.7) * 6
            D.d.ellipse(D.p(x - 1.4, y - 1.4, x + 1.4, y + 1.4), fill=(200, 180, 150, 90 + i * 5))
    D.poly([(30, 28), (52, 18), (76, 26), (88, 46), (82, 70), (60, 82), (36, 78), (20, 62), (18, 42)], (150, 135, 120))
    for x, y, r in ((44, 38, 7), (66, 40, 5), (56, 62, 8), (34, 60, 4), (74, 60, 4)):
        D.ell(x - r, y - r, x + r, y + r, (115, 100, 90), True, max(1, int(1.6 * D.k)))


def _comete(D, o):
    """Comète : noyau glacé et longue queue bleue claire vers la droite. seche=True : queue presque absente."""
    if not o.get("seche"):
        D.poly([(30, 40), (96, 18), (96, 82), (30, 60)], (170, 215, 255, 0), False)
        for i in range(10):
            p = i / 9
            D.d.polygon([(30 * D.k, 42 * D.k), ((40 + p * 56) * D.k, (40 - p * 22) * D.k),
                         ((40 + p * 56) * D.k, (60 + p * 22) * D.k), (30 * D.k, 58 * D.k)],
                        fill=(170, 215, 255, 26))
    else:
        for x, y in ((48, 44), (54, 52), (60, 46)):
            D.d.ellipse(D.p(x - 2, y - 2, x + 2, y + 2), fill=(190, 190, 190, 120))
    D.ell(14, 36, 42, 64, (220, 235, 250))
    D.ell(20, 42, 28, 50, W_, False)


def _gemeaux(D, o):
    """Constellation des Gémeaux stylisée sur ciel nuit, Castor (orange) et Pollux (jaune) en haut."""
    D.rect(2, 2, 98, 98, (22, 26, 60), 8)
    pts = {"ca": (34, 18), "po": (62, 22), "a1": (30, 46), "a2": (26, 76), "b1": (60, 50), "b2": (68, 80),
           "m1": (16, 60), "m2": (82, 62)}
    for a, b in (("ca", "a1"), ("a1", "a2"), ("po", "b1"), ("b1", "b2"), ("a1", "m1"), ("b1", "m2"), ("ca", "po")):
        D.line([pts[a], pts[b]], (120, 140, 210), 1.6)
    for k, (x, y) in pts.items():
        r = 6 if k in ("ca", "po") else 3
        col = C["orange"] if k == "ca" else (C["jaune"] if k == "po" else (230, 240, 255))
        D.ell(x - r, y - r, x + r, y + r, col, k in ("ca", "po"))


def _orbite_poussiere(D, o):
    """Soleil au centre, orbite de la Terre (cercle) et trainée de poussières allongée qui la croise.
    terre=True dessine la Terre au croisement."""
    D.rect(2, 2, 98, 98, (20, 24, 52), 8)
    D.arc((22, 22, 78, 78), 0, 360, (140, 170, 230), 1.4)
    import random as _r
    g = _r.Random(7)
    for i in range(170):
        a = g.uniform(0, 2 * math.pi)
        x = 50 + 44 * math.cos(a) - 14; y = 50 + 14 * math.sin(a) + 6
        x, y = 50 + (x - 50) * 0.94 - (y - 50) * 0.34, 50 + (x - 50) * 0.34 + (y - 50) * 0.94
        x += g.uniform(-1.6, 1.6); y += g.uniform(-1.6, 1.6)
        D.d.ellipse(D.p(x - 0.9, y - 0.9, x + 0.9, y + 0.9), fill=(230, 200, 150, 220))
    D.ell(43, 43, 57, 57, C["jaune"])
    if o.get("terre", True):
        D.ell(70, 66, 82, 78, (70, 140, 235))


def _grain_feu(D, o):
    """Grain de poussière qui brûle dans l'air : boule orange avec flammes et traînée."""
    for i in range(10):
        p = i / 9
        x = 90 - p * 52; y = 12 + p * 52
        D.d.ellipse(D.p(x - 3 - p * 8, y - 3 - p * 8, x + 3 + p * 8, y + 3 + p * 8), fill=(255, 150 + int(70 * (1 - p)), 40, int(40 + 120 * p)))
    D.ell(26, 54, 50, 78, (255, 120, 40))
    D.ell(32, 60, 44, 72, (255, 230, 120), False)
    D.ell(36, 64, 40, 68, (120, 100, 90), False)


def _horizon_est(D, o):
    """Paysage de nuit : collines, étoiles, flèche « EST » et constellation basse à gauche."""
    D.rect(2, 2, 98, 98, (24, 30, 70), 8)
    for x, y in ((14, 14), (30, 26), (50, 12), (70, 22), (88, 10), (80, 36), (40, 40), (60, 34)):
        D.ell(x - 1.2, y - 1.2, x + 1.2, y + 1.2, W_, False)
    D.poly([(2, 70), (24, 58), (46, 66), (70, 54), (98, 64), (98, 98), (2, 98)], (30, 70, 50))
    D.rect(36, 74, 64, 90, W_, 4)
    D.text(50, 83, "EST", 12, N)
    D.line([(50, 70), (50, 46)], C["orange"], 4)
    D.poly([(42, 50), (50, 38), (58, 50)], C["orange"], False)


def _lune_couchante(D, o):
    """Croissant de Lune qui descend derrière une colline, ciel nuit."""
    D.rect(2, 2, 98, 98, (24, 30, 70), 8)
    D.ell(40, 46, 72, 78, (240, 235, 200), False)
    D.ell(48, 42, 80, 74, (24, 30, 70), False)
    D.poly([(2, 72), (30, 62), (60, 70), (98, 60), (98, 98), (2, 98)], (30, 70, 50))
    D.line([(62, 30), (62, 50)], C["orange"], 3.5)
    D.poly([(56, 46), (62, 56), (68, 46)], C["orange"], False)


def _campagne_nuit(D, o):
    """Campagne de nuit sans lumières : beaucoup d'étoiles, collines sombres, un arbre."""
    import random as _r
    g = _r.Random(11)
    D.rect(2, 2, 98, 98, (14, 18, 44), 8)
    for _ in range(90):
        x, y = g.uniform(6, 94), g.uniform(6, 66)
        s = g.choice((0.6, 0.8, 1.2))
        D.ell(x - s, y - s, x + s, y + s, W_, False)
    D.poly([(2, 76), (28, 66), (56, 74), (98, 64), (98, 98), (2, 98)], (25, 55, 40))
    D.rect(72, 56, 76, 72, C["brun"], 1)
    D.ell(64, 42, 84, 62, (40, 100, 60))


def _compteur_heure(D, o):
    """Gros badge « /h » (par heure) : cadran simple avec une flèche circulaire."""
    D.ell(8, 8, 92, 92, W_)
    D.arc((20, 20, 80, 80), -80, 230, C["orange"], 6)
    D.poly([(46, 14), (58, 21), (46, 28)], C["orange"], False)
    D.text(50, 54, "1 h", 26, N)


DESSINS.update(etoile_filante=_etoile_filante, pluie_filantes=_pluie_filantes, asteroide=_asteroide,
               comete=_comete, gemeaux=_gemeaux, orbite_poussiere=_orbite_poussiere, grain_feu=_grain_feu,
               horizon_est=_horizon_est, lune_couchante=_lune_couchante, campagne_nuit=_campagne_nuit,
               compteur_heure=_compteur_heure)
NOMS = sorted(DESSINS)


# ---------- ajoutés le 2026-12-14 (Amundsen, pôle Sud) ----------
def _chien(D, o):
    """Chien de traîneau (husky stylisé, gris et blanc) de profil, harnais rouge."""
    g = o.get("couleur", (120, 128, 140))
    D.ell(22, 38, 74, 70, g)                       # corps
    D.ell(32, 54, 66, 68, W_, False)               # ventre clair
    for x in (28, 42, 54, 66):
        D.rect(x - 6, 60, x + 6, 86, g, 4)         # pattes
        D.rect(x - 7, 82, x + 7, 90, N, 3, False)  # pieds
    D.poly([(24, 46), (10, 28), (20, 30), (30, 44)], g)  # queue relevée
    D.ell(60, 22, 90, 50, g)                       # tête
    D.ell(70, 34, 94, 50, W_)                      # museau
    D.ell(88, 38, 95, 44, N, False)                # truffe
    D.poly([(62, 26), (64, 8), (74, 22)], g); D.poly([(76, 22), (84, 8), (86, 26)], g)  # oreilles
    D.ell(72, 28, 78, 34, N, False)                # œil
    D.line([(60, 42), (56, 64)], C["rouge"], 5)


def _traineau(D, o):
    """Traîneau en bois chargé de caisses, patins courbés."""
    D.line([(6, 80), (84, 80), (94, 66)], N, 5)
    for x in (22, 46, 70):
        D.line([(x, 80), (x, 64)], N, 4)
    D.rect(12, 56, 82, 66, C["brun"], 2)
    D.rect(18, 36, 44, 56, (215, 170, 110), 2); D.rect(46, 30, 76, 56, (230, 190, 130), 2)
    D.line([(18, 46), (44, 46)], N, 2); D.line([(46, 42), (76, 42)], N, 2)


def _skis(D, o):
    """Paire de skis croisés avec deux bâtons."""
    D.poly([(14, 86), (74, 10), (82, 16), (22, 92)], C["rouge"])
    D.poly([(86, 86), (26, 10), (18, 16), (78, 92)], C["bleu"])
    D.line([(30, 94), (50, 6)], N, 3); D.line([(70, 94), (50, 6)], N, 3)
    D.ell(26, 82, 36, 92, W_); D.ell(64, 82, 74, 92, W_)


def _tente_polaire(D, o):
    """Tente conique sur la neige, avec drapeau norvégien au sommet (Polheim)."""
    D.poly([(4, 90), (96, 90), (96, 84), (4, 84)], (235, 245, 255), False)
    D.poly([(12, 88), (50, 30), (88, 88)], (215, 200, 165))
    D.poly([(42, 88), (50, 62), (58, 88)], (120, 100, 70))
    D.line([(30, 88), (50, 30)], (170, 150, 110), 2); D.line([(70, 88), (50, 30)], (170, 150, 110), 2)
    D.line([(50, 30), (50, 4)], N, 3)
    if o.get("drapeau", True):
        _mini_norvege(D, 51, 5, 30, 20)


def _mini_norvege(D, x, y, w, h):
    rouge, bleu = (200, 30, 50), (0, 40, 104)
    D.rect(x, y, x + w, y + h, rouge, 1)
    cx = x + w * 0.36
    D.d.rectangle(D.p(cx - w * 0.12, y, cx + w * 0.12, y + h), fill=W_)
    D.d.rectangle(D.p(x, y + h * 0.38, x + w, y + h * 0.62), fill=W_)
    D.d.rectangle(D.p(cx - w * 0.06, y, cx + w * 0.06, y + h), fill=bleu)
    D.d.rectangle(D.p(x, y + h * 0.44, x + w, y + h * 0.56), fill=bleu)
    D.rect(x, y, x + w, y + h, None, 1)


def _drapeau_norvege(D, o):
    D.line([(12, 8), (12, 96)], N, 4)
    _mini_norvege(D, 14, 12, 72, 50)


def _drapeau_uk(D, o):
    """Drapeau du Royaume-Uni (Union Jack simplifié)."""
    D.line([(12, 8), (12, 96)], N, 4)
    x0, y0, x1, y1 = 14, 12, 86, 62
    bleu, rouge = (1, 33, 105), (200, 16, 46)
    D.rect(x0, y0, x1, y1, bleu, 1)
    D.line([(x0, y0), (x1, y1)], W_, 9); D.line([(x0, y1), (x1, y0)], W_, 9)
    D.line([(x0, y0), (x1, y1)], rouge, 3); D.line([(x0, y1), (x1, y0)], rouge, 3)
    D.d.rectangle(D.p(44, y0, 56, y1), fill=W_); D.d.rectangle(D.p(x0, 31, x1, 43), fill=W_)
    D.d.rectangle(D.p(47, y0, 53, y1), fill=rouge); D.d.rectangle(D.p(x0, 34, x1, 40), fill=rouge)
    D.rect(x0, y0, x1, y1, None, 1)


def _explorateur(D, o):
    """Silhouette neutre d'explorateur polaire : anorak à capuche bordée de fourrure.
    couleur = anorak."""
    c = o.get("couleur", C["bleu"])
    D.poly([(20, 96), (24, 56), (36, 46), (64, 46), (76, 56), (80, 96)], c)
    D.line([(50, 50), (50, 94)], N, 2.5)
    D.ell(28, 10, 72, 54, (235, 225, 205))          # fourrure de la capuche
    D.ell(36, 18, 64, 48, c)                         # capuche
    D.ell(41, 24, 59, 44, (240, 210, 180))          # visage (sans traits)
    D.rect(22, 86, 46, 96, N, 3); D.rect(54, 86, 78, 96, N, 3)


def _parka(D, o):
    """Vêtement en fourrure (anorak en peau, bordures claires)."""
    c = o.get("couleur", (160, 115, 75))
    D.poly([(14, 40), (34, 18), (66, 18), (86, 40), (78, 50), (70, 44), (70, 92), (30, 92), (30, 44), (22, 50)], c)
    D.ell(34, 8, 66, 34, (240, 230, 210))
    D.ell(40, 12, 60, 30, (110, 75, 45))
    D.rect(28, 84, 72, 94, (240, 230, 210), 3)
    for y in (52, 64, 76):
        D.line([(38, y), (62, y)], (120, 80, 50), 2)


def _carte_antarctique(D, o):
    """Continent Antarctique vu de dessus (blanc sur océan), pôle Sud au centre."""
    D.ell(4, 4, 96, 96, (70, 140, 215))
    pts = [(30, 18), (48, 14), (60, 20), (74, 22), (84, 36), (86, 52), (80, 68), (66, 80), (50, 84),
           (36, 80), (24, 70), (16, 56), (18, 42), (10, 30), (6, 24), (14, 22), (22, 26)]
    D.poly(pts, (245, 250, 255))
    D.poly([(40, 78), (56, 74), (60, 84), (44, 88)], (200, 225, 245), False)
    if o.get("point", True):
        D.ell(45, 45, 55, 55, C["orange"])
    if o.get("routes"):
        D.line([(48, 76), (50, 50)], C["bleu"], 3); D.line([(44, 80), (50, 50)], C["rouge"], 3)


def _poteau_pole(D, o):
    """Poteau rayé du pôle Sud avec une boule miroir, sur la neige."""
    D.ell(10, 80, 90, 96, (235, 245, 255))
    for i in range(8):
        y = 26 + i * 7
        D.d.rectangle(D.p(44, y, 56, y + 7), fill=C["rouge"] if i % 2 == 0 else W_)
    D.rect(44, 26, 56, 84, None, 1)
    D.ell(36, 6, 64, 34, (200, 210, 225)); D.arc((40, 10, 56, 26), 200, 260, W_, 3)


def _manchot(D, o):
    D.ell(24, 20, 76, 94, N)
    D.ell(34, 34, 66, 90, W_, False)
    D.ell(32, 8, 68, 44, N)
    D.ell(40, 22, 46, 28, W_, False); D.ell(54, 22, 60, 28, W_, False)
    D.poly([(46, 30), (54, 30), (50, 38)], C["orange"])
    D.ell(30, 88, 48, 96, C["orange"]); D.ell(52, 88, 70, 96, C["orange"])
    D.ell(36, 26, 42, 34, (255, 200, 60), False)


def _base_polaire(D, o):
    """Base scientifique moderne sur pilotis, sur la neige, avec antenne."""
    D.ell(4, 78, 96, 96, (235, 245, 255))
    for x in (18, 36, 64, 82):
        D.rect(x - 3, 60, x + 3, 86, (110, 115, 125), 1)
    D.rect(8, 34, 92, 62, (200, 205, 215), 4)
    for x in (16, 32, 48, 64, 80):
        D.rect(x - 4, 42, x + 4, 52, (90, 160, 230), 1)
    D.line([(80, 34), (80, 8)], N, 3); D.ell(74, 4, 86, 14, C["orange"])
    D.poly([(20, 34), (34, 20), (48, 34)], (170, 175, 190))


def _couronne(D, o):
    D.poly([(12, 74), (16, 30), (32, 52), (50, 22), (68, 52), (84, 30), (88, 74)], (255, 200, 50))
    D.rect(12, 70, 88, 84, (240, 180, 40), 2)
    for x, c in ((30, C["rouge"]), (50, C["bleu"]), (70, C["vert"])):
        D.ell(x - 5, 72, x + 5, 82, c, False)


def _lettre(D, o):
    """Feuille pliée avec sceau rouge (lettre)."""
    D.rect(14, 10, 86, 90, (252, 248, 235), 3)
    for y in (26, 36, 46, 56):
        D.line([(24, y), (76, y)], (150, 140, 120), 2.5)
    D.ell(56, 64, 78, 86, C["rouge"])


def _neige(D, o):
    """Paysage de glace : collines blanches, ciel pâle, flocons."""
    D.rect(2, 2, 98, 98, (200, 225, 245), 8)
    D.poly([(2, 70), (26, 52), (48, 64), (72, 46), (98, 60), (98, 98), (2, 98)], (250, 252, 255))
    for x, y in ((20, 20), (50, 14), (80, 26), (34, 38), (66, 34)):
        D.ell(x - 2.5, y - 2.5, x + 2.5, y + 2.5, W_, False)


DESSINS.update(chien=_chien, traineau=_traineau, skis=_skis, tente_polaire=_tente_polaire,
               drapeau_norvege=_drapeau_norvege, drapeau_uk=_drapeau_uk, explorateur=_explorateur, parka=_parka,
               carte_antarctique=_carte_antarctique, poteau_pole=_poteau_pole, manchot=_manchot,
               base_polaire=_base_polaire, couronne=_couronne, lettre=_lettre, neige=_neige)
NOMS = sorted(DESSINS)


# ---------- ajoutés le 2026-12-14 (actu cross-country) ----------
def _coureur(D, o):
    """Coureur neutre de profil en pleine course (silhouette sans visage),
    maillot `couleur`, short sombre, dossard blanc avec `num`."""
    c = o.get("couleur", C["bleu"]); peau = (235, 195, 155)
    D.line([(46, 64), (30, 78), (18, 76)], N, 10); D.line([(46, 64), (30, 78), (18, 76)], peau, 6)   # jambe arrière
    D.line([(50, 64), (66, 76), (62, 94)], N, 10); D.line([(50, 64), (66, 76), (62, 94)], peau, 6)   # jambe avant
    D.rect(56, 90, 72, 96, N, 2); D.rect(12, 72, 24, 80, N, 2)                                         # chaussures
    D.line([(56, 34), (40, 46), (32, 40)], N, 9); D.line([(56, 34), (40, 46), (32, 40)], peau, 5)    # bras arrière
    D.poly([(44, 30), (62, 28), (60, 60), (42, 62)], c)                                                 # maillot
    D.rect(44, 58, 60, 68, (40, 45, 60), 2)                                                             # short
    D.rect(47, 38, 59, 48, W_, 1); D.text(53, 44, str(o.get("num", "")), 7)
    D.line([(56, 34), (72, 44), (80, 36)], N, 9); D.line([(56, 34), (72, 44), (80, 36)], peau, 5)    # bras avant
    D.ell(50, 8, 68, 27, peau)                                                                          # tête


def _drapeau_espagne(D, o):
    D.line([(12, 8), (12, 96)], N, 4)
    D.rect(14, 12, 86, 62, (200, 30, 45), 1)
    D.rect(14, 24.5, 86, 49.5, (255, 196, 0), 1, False)
    D.rect(14, 12, 86, 62, None, 1)


def _drapeau_serbie(D, o):
    D.line([(12, 8), (12, 96)], N, 4)
    D.rect(14, 12, 86, 29, (198, 54, 60), 1, False)
    D.rect(14, 29, 86, 45, (12, 64, 118), 1, False)
    D.rect(14, 45, 86, 62, W_, 1, False)
    D.rect(14, 12, 86, 62, None, 1)


def _boue(D, o):
    """Parcours de cross : herbe, flaques de boue, fanions de balisage."""
    D.rect(4, 44, 96, 92, (120, 180, 90), 8)
    for b in ((10, 56, 44, 70), (50, 66, 90, 82), (20, 76, 50, 88)):
        D.ell(*b, (120, 80, 45)); D.ell(b[0] + 6, b[1] + 3, b[2] - 10, b[3] - 6, (150, 105, 60), False)
    for x in (16, 50, 84):
        D.line([(x, 46), (x, 18)], N, 3); D.poly([(x, 18), (x + 12, 23), (x, 28)], C["orange"])
    for x in (30, 66, 78):
        D.line([(x, 52), (x + 2, 46)], (60, 130, 50), 2.5)


def _ligne_arrivee(D, o):
    """Arche d'arrivée avec banderole ARRIVÉE et ligne au sol."""
    D.rect(8, 14, 18, 92, C["gris"], 2); D.rect(82, 14, 92, 92, C["gris"], 2)
    D.rect(6, 10, 94, 32, C["orange"], 4); D.text(50, 22, "ARRIVÉE", 11, W_)
    for i in range(8):
        D.rect(18 + i * 8, 84, 26 + i * 8, 92, N if i % 2 == 0 else W_, 0)


def _photo_finish(D, o):
    """Photo-finish : bande de photo avec deux coureurs au coude-à-coude sur la ligne."""
    D.rect(4, 12, 96, 88, (245, 240, 225), 4)
    for x in range(8, 96, 10):
        D.rect(x, 14, x + 5, 19, N, 1, False); D.rect(x, 81, x + 5, 86, N, 1, False)
    D.line([(58, 22), (58, 80)], C["rouge"], 3)
    for dx, c in ((-6, C["bleu"]), (2, C["rouge"])):
        D.ell(40 + dx, 26, 52 + dx, 38, (235, 195, 155))
        D.poly([(38 + dx, 38), (56 + dx, 38), (54 + dx, 62), (40 + dx, 62)], c)
        D.line([(44 + dx, 62), (40 + dx, 78)], N, 4); D.line([(50 + dx, 62), (56 + dx, 78)], N, 4)
    D.ell(52, 24, 60, 32, W_, False); D.line([(56, 26), (56, 30)], N, 1.5)


def _stethoscope(D, o):
    D.arc((22, 8, 78, 64), 0, 180, N, 6)
    D.line([(22, 36), (22, 14)], N, 6); D.line([(78, 36), (78, 14)], N, 6)
    D.line([(50, 64), (50, 74)], N, 6)
    D.ell(36, 70, 64, 96, C["gris"]); D.ell(42, 76, 58, 90, (210, 215, 225))
    D.ell(16, 6, 28, 16, C["gris"]); D.ell(72, 6, 84, 16, C["gris"])


def _lit_hopital(D, o):
    """Lit d'hôpital avec croix rouge (opération), sans personne."""
    D.rect(8, 48, 92, 66, W_, 4); D.rect(8, 40, 30, 52, (200, 225, 245), 6)
    D.line([(10, 66), (10, 90)], N, 4); D.line([(90, 66), (90, 90)], N, 4)
    D.line([(10, 30), (10, 66)], N, 4)
    D.rect(56, 10, 86, 40, W_, 4)
    D.poly([(66, 14), (76, 14), (76, 21), (83, 21), (83, 30), (76, 30), (76, 36), (66, 36), (66, 30), (59, 30), (59, 21), (66, 21)], C["rouge"], False)


def _carte_europe(D, o):
    """Europe très simplifiée (taches de terres), point orange sur Belgrade
    par défaut (point=(x, y) pour un autre lieu, point=None pour aucun)."""
    D.rect(4, 8, 96, 92, (150, 200, 240), 8)
    terre = (130, 190, 100)
    D.poly([(30, 30), (50, 22), (70, 24), (92, 20), (94, 60), (78, 70), (66, 64), (60, 80), (52, 70), (44, 72), (40, 60), (30, 62), (22, 74), (12, 70), (14, 56), (26, 52), (24, 40)], terre)
    D.poly([(14, 22), (22, 18), (24, 32), (16, 36)], terre)            # îles
    D.poly([(40, 8), (56, 10), (60, 20), (46, 22)], terre)             # Scandinavie
    p = o.get("point", (60, 52))
    if p:
        D.ell(p[0] - 5, p[1] - 5, p[0] + 5, p[1] + 5, C["orange"])


def _deux_coureurs(D, o):
    """Deux coureurs côte à côte, épaule contre épaule (bleu devant, rouge derrière)."""
    for dx, c in ((10, C["rouge"]), (-6, C["bleu"])):
        s = 0.62
        def T(x, y): return (20 + dx + x * s, 18 + y * s)
        peau = (235, 195, 155)
        D.line([T(46, 64), T(30, 78), T(18, 76)], N, 7); D.line([T(50, 64), T(66, 76), T(62, 94)], N, 7)
        D.poly([T(44, 30), T(62, 28), T(60, 60), T(42, 62)], c)
        D.line([T(56, 34), T(72, 44), T(80, 36)], N, 6)
        x0, y0 = T(50, 8); x1, y1 = T(68, 27)
        D.ell(x0, y0, x1, y1, peau)


DESSINS.update(coureur=_coureur, drapeau_espagne=_drapeau_espagne, drapeau_serbie=_drapeau_serbie, boue=_boue,
               ligne_arrivee=_ligne_arrivee, photo_finish=_photo_finish, stethoscope=_stethoscope,
               lit_hopital=_lit_hopital, carte_europe=_carte_europe, deux_coureurs=_deux_coureurs)
NOMS = sorted(DESSINS)


# ---------- ajoutés le 2026-12-15 (retour des cendres de Napoléon, 1840) ----------
def _empereur(D, o):
    """Silhouette neutre d'officier vers 1810 : chapeau bicorne posé en travers,
    manteau gris, gilet blanc. Pas de visage (comme les autres silhouettes)."""
    c = o.get("couleur", (120, 125, 140))
    D.poly([(16, 96), (22, 58), (36, 46), (64, 46), (78, 58), (84, 96)], c)
    D.poly([(42, 46), (58, 46), (56, 80), (44, 80)], W_)
    D.line([(36, 50), (30, 94)], N, 2.5); D.line([(64, 50), (70, 94)], N, 2.5)
    D.ell(36, 20, 64, 48, (240, 210, 180))
    D.poly([(14, 24), (30, 10), (50, 6), (70, 10), (86, 24), (66, 22), (50, 26), (34, 22)], N)
    D.ell(46, 11, 54, 19, (40, 80, 200), False); D.ell(48, 13, 52, 17, (230, 60, 60), False)


def _roi(D, o):
    """Silhouette neutre de roi vers 1840 : redingote, petite couronne dorée."""
    c = o.get("couleur", (70, 80, 140))
    D.poly([(18, 96), (24, 58), (38, 46), (62, 46), (76, 58), (82, 96)], c)
    D.poly([(44, 46), (56, 46), (53, 62), (47, 62)], W_)
    D.line([(30, 58), (70, 92)], (220, 50, 60), 5)
    D.ell(35, 20, 65, 50, (240, 210, 180))
    D.poly([(34, 22), (36, 6), (43, 14), (50, 4), (57, 14), (64, 6), (66, 22)], C["jaune"])


def _fregate(D, o):
    """Grand voilier de guerre à trois mâts, coque sombre avec bande blanche,
    sabords, drapeau français en haut du mât."""
    D.poly([(6, 64), (94, 64), (84, 86), (16, 86)], (45, 50, 70))
    D.rect(12, 68, 88, 74, W_, 1, False)
    for x in range(18, 86, 10):
        D.rect(x, 69, x + 4, 73, N, 0.5, False)
    for xm, h in ((28, 22), (50, 10), (72, 22)):
        D.line([(xm, 64), (xm, h)], N, 3)
        D.poly([(xm - 12, h + 6), (xm + 12, h + 6), (xm + 14, h + 20), (xm - 14, h + 20)], C["creme"])
        D.poly([(xm - 13, h + 24), (xm + 13, h + 24), (xm + 15, h + 38), (xm - 15, h + 38)], C["creme"])
    D.rect(50, 2, 56, 8, (50, 90, 200), 0.5, False); D.rect(56, 2, 62, 8, W_, 0.5, False)
    D.rect(62, 2, 68, 8, (230, 60, 60), 0.5, False)
    D.rect(50, 2, 68, 8, None, 0.5)
    D.line([(4, 90), (96, 90)], (60, 140, 220), 3)


def _cercueil(D, o):
    """Cercueil de bois vu de dessus (forme hexagonale), croix dorée retirée :
    simple plaque et poignées."""
    c = o.get("couleur", (120, 70, 40))
    D.poly([(36, 6), (64, 6), (76, 30), (68, 94), (32, 94), (24, 30)], c)
    D.poly([(40, 14), (60, 14), (68, 32), (62, 86), (38, 86), (32, 32)], tuple(min(255, v + 30) for v in c), False)
    D.rect(42, 40, 58, 50, C["jaune"], 1)
    for y in (30, 60, 80):
        D.rect(18, y, 24, y + 6, C["gris"], 1); D.rect(76, y, 82, y + 6, C["gris"], 1)


def _ile(D, o):
    """Petite île rocheuse et escarpée au milieu de l'océan (île isolée)."""
    D.ell(4, 58, 96, 96, (70, 140, 230))
    D.poly([(18, 76), (28, 48), (40, 30), (52, 22), (64, 34), (76, 50), (84, 76)], (130, 110, 90))
    D.poly([(40, 32), (52, 24), (62, 34), (50, 40)], (100, 170, 90), False)
    D.line([(14, 82), (86, 82)], W_, 2)
    for x in (12, 70):
        D.arc((x, 64, x + 14, 74), 200, 340, W_, 2)


def _tombe(D, o):
    """Tombe simple : dalle de pierre sans nom, entourée d'une grille, sous un saule."""
    D.line([(20, 88), (20, 30)], C["brun"], 5)
    for i in range(6):
        D.line([(20, 30), (6 + i * 6, 60 + (i % 2) * 8)], (90, 160, 80), 3)
    D.rect(32, 60, 90, 88, (190, 190, 195), 3)
    D.rect(36, 64, 86, 84, (215, 215, 220), 2, False)
    for x in range(30, 94, 8):
        D.line([(x, 92), (x, 54)], N, 2)
    D.line([(28, 54), (94, 54)], N, 2); D.line([(28, 92), (94, 92)], N, 2)


def _invalides(D, o):
    """Grand bâtiment à dôme doré (style église à coupole du 17e siècle) :
    colonnes, coupole dorée côtelée, lanterne et flèche."""
    D.rect(10, 70, 90, 94, C["creme"], 1)
    for x in range(16, 88, 10):
        D.rect(x, 72, x + 4, 92, W_, 0.5)
    D.poly([(10, 70), (50, 58), (90, 70)], C["creme"])
    D.rect(26, 46, 74, 60, C["creme"], 1)
    D.d.pieslice(D.p(26, 18, 74, 74), 180, 360, fill=(240, 190, 60), outline=N, width=D.lw)
    for x in (34, 42, 50, 58, 66):
        D.line([(x, 46), (50 + (x - 50) * 0.3, 20)], (190, 140, 30), 1.8)
    D.rect(45, 10, 55, 20, (240, 190, 60), 1)
    D.line([(50, 10), (50, 2)], N, 2.5)


def _sarcophage(D, o):
    """Grand tombeau de pierre rouge-brun sur un socle vert sombre, couvercle bombé."""
    D.rect(10, 74, 90, 92, (40, 80, 70), 2)
    D.rect(18, 46, 82, 76, (150, 60, 55), 4)
    D.poly([(14, 48), (22, 32), (78, 32), (86, 48)], (170, 75, 65))
    D.ell(42, 52, 58, 68, None)
    for x in (24, 76):
        D.arc((x - 6, 54, x + 6, 70), 90, 270, (110, 40, 35), 3)


def _poupees(D, o):
    """Poupées gigognes (trois tailles), motif simple, visage neutre en point."""
    for x0, s, c in ((4, 1.0, (215, 60, 60)), (44, 0.8, (60, 120, 215)), (74, 0.6, (70, 170, 90))):
        h = 80 * s; w = 34 * s; y0 = 96 - h
        D.ell(x0, y0 + h * 0.36, x0 + w, 96, c)
        D.ell(x0 + w * 0.12, y0, x0 + w * 0.88, y0 + h * 0.5, c)
        D.ell(x0 + w * 0.26, y0 + h * 0.08, x0 + w * 0.74, y0 + h * 0.38, (250, 225, 200))
        D.ell(x0 + w * 0.3, y0 + h * 0.62, x0 + w * 0.7, y0 + h * 0.86, C["jaune"], False)


def _emboites(D, o):
    """Coupe de cercueils emboîtés : quatre contours les uns dans les autres."""
    cols = [(120, 70, 40), (150, 150, 160), (160, 95, 55), (200, 200, 210)]
    for i, c in enumerate(cols):
        m = i * 8
        D.poly([(34 + m * 0.5, 4 + m), (66 - m * 0.5, 4 + m), (80 - m, 30), (70 - m * 0.8, 96 - m),
                (30 + m * 0.8, 96 - m), (20 + m, 30)], c)


def _char_funebre(D, o):
    """Grand char de cérémonie doré tiré par deux chevaux stylisés, cercueil drapé."""
    D.rect(40, 50, 94, 70, (240, 190, 60), 3)
    D.poly([(46, 50), (88, 50), (82, 30), (52, 30)], (110, 60, 150))
    D.rect(56, 22, 78, 30, (240, 190, 60), 2)
    D.ell(46, 64, 62, 80, N); D.ell(76, 64, 92, 80, N)
    D.ell(50, 68, 58, 76, C["gris"], False); D.ell(80, 68, 88, 76, C["gris"], False)
    for x0, c in ((14, (90, 80, 85)), (4, (60, 55, 60))):
        for lx in (x0 + 5, x0 + 9, x0 + 20, x0 + 24):
            D.line([(lx, 56), (lx, 80)], N, 3.5)
        D.ell(x0, 44, x0 + 30, 62, c)
        D.poly([(x0 + 2, 52), (x0 - 2, 34), (x0 + 6, 30), (x0 + 10, 48)], c)
        D.ell(x0 - 8, 28, x0 + 6, 38, c)
        D.ell(x0 - 1, 30, x0 + 2, 33, N, False)
    D.line([(40, 56), (44, 58)], N, 3)


def _fleuve(D, o):
    """Fleuve qui serpente entre deux rives vertes, avec un petit bateau."""
    D.rect(4, 10, 96, 90, (130, 195, 110), 6)
    D.d.line([(x * D.k, y * D.k) for x, y in ((14, 86), (30, 66), (24, 46), (50, 34), (74, 26), (88, 14))],
             fill=(70, 140, 230), width=int(14 * D.k), joint="curve")
    D.poly([(44, 38), (60, 34), (58, 40), (46, 42)], C["brun"])
    D.rect(4, 10, 96, 90, None, 6)


def _foule_froid(D, o):
    """Foule serrée en manteaux, avec écharpes et flocons qui tombent."""
    import random as _r
    g = _r.Random(3)
    for rang, (y, n, s) in enumerate(((22, 6, 13), (42, 5, 15), (62, 4, 18))):
        for i in range(n):
            x = 8 + (84 / max(1, n - 1)) * i + (rang % 2) * 6
            c = g.choice([(70, 80, 120), (110, 70, 60), (80, 110, 90), (90, 90, 100)])
            D.d.pieslice(D.p(x - s * 0.9, y + s * 0.9, x + s * 0.9, y + s * 2.6), 180, 360, fill=c, outline=N,
                         width=D.lw)
            D.ell(x - s * 0.5, y, x + s * 0.5, y + s, (240, 210, 180))
            D.rect(x - s * 0.55, y + s * 0.95, x + s * 0.55, y + s * 1.2, (220, 60, 60), 1, False)
    for x, y in ((12, 8), (40, 4), (70, 10), (88, 30), (26, 34)):
        D.line([(x - 3, y), (x + 3, y)], W_, 2); D.line([(x, y - 3), (x, y + 3)], W_, 2)


DESSINS.update(empereur=_empereur, roi=_roi, fregate=_fregate, cercueil=_cercueil, ile=_ile, tombe=_tombe,
               invalides=_invalides, sarcophage=_sarcophage, poupees=_poupees, emboites=_emboites,
               char_funebre=_char_funebre, fleuve=_fleuve, foule_froid=_foule_froid)
NOMS = sorted(DESSINS)


# ---------- ajoutés le 2026-12-15 (actu : épée viking copiée, Ulfberht) ----------
def _epee(D, o):
    """Épée viking en diagonale : lame d'acier avec gouttière, garde droite,
    poignée enroulée, pommeau à trois lobes. couleur = teinte de la lame,
    cassee=True : lame brisée avec un éclat qui tombe."""
    c = o.get("couleur", (200, 210, 225))
    import math as _m
    a = _m.radians(-45)
    def R(x, y):
        # axe de l'épée : x le long de la lame (0 pointe, 100 pommeau), y en travers
        cx, cy = 50, 50
        u, v = x - 50, y
        return (cx + u * _m.cos(a) - v * _m.sin(a), cy + u * _m.sin(a) + v * _m.cos(a))
    if o.get("cassee"):
        D.poly([R(30, -6), R(70, -6), R(70, 6), R(30, 6), R(36, 0)], c)
        D.poly([R(-2, 0), R(8, -6), R(24, -6), R(30, 2), R(26, 6), R(8, 6)], c)
        D.line([R(34, -3), R(38, 2)], (220, 60, 60), 2)
    else:
        D.poly([R(-2, 0), R(8, -6), R(70, -6), R(70, 6), R(8, 6)], c)
        D.line([R(10, 0), R(68, 0)], tuple(max(0, v - 50) for v in c), 2)
    D.poly([R(70, -18), R(76, -18), R(76, 18), R(70, 18)], (120, 90, 60))
    D.poly([R(76, -4), R(92, -4), R(92, 4), R(76, 4)], (90, 60, 40))
    for x in (79, 83, 87):
        D.line([R(x, -4), R(x + 2, 4)], (60, 40, 25), 1.5)
    D.poly([R(92, -10), R(100, -8), R(102, 0), R(100, 8), R(92, 10)], (200, 160, 70))


def _lame(D, o):
    """Gros plan horizontal d'une lame avec une inscription incrustée.
    texte = l'inscription ; faute=True : lettres brouillées en rouge (sans
    inventer de lettres précises), avec un point d'interrogation."""
    D.poly([(2, 50), (10, 38), (90, 38), (90, 62), (10, 62)], (205, 212, 225))
    D.rect(90, 32, 96, 68, (120, 90, 60), 1)
    t = o.get("texte", "+ULFBERH+T")
    if o.get("faute"):
        for i, x in enumerate(range(18, 86, 9)):
            col = (220, 60, 60) if i in (3, 5) else (70, 75, 90)
            D.d.rounded_rectangle(D.p(x, 44, x + 6, 56), radius=1 * D.k, fill=col)
        D.text(52, 26, "?", 18, (220, 60, 60))
    else:
        D.text(48, 51, t, 11, (70, 75, 90))


def _viking(D, o):
    """Silhouette neutre de guerrier viking : casque rond à nasal (sans cornes),
    tunique, cape, bouclier rond. Pas de visage."""
    c = o.get("couleur", (60, 110, 160))
    D.poly([(18, 96), (24, 56), (38, 46), (62, 46), (76, 56), (82, 96)], c)
    D.poly([(24, 56), (38, 46), (34, 96), (18, 96)], (170, 60, 50))
    D.rect(30, 74, 70, 80, (120, 80, 50), 1)
    D.ell(36, 20, 64, 48, (240, 210, 180))
    D.d.pieslice(D.p(34, 14, 66, 46), 180, 360, fill=(160, 165, 175), outline=N, width=D.lw)
    D.rect(48, 28, 52, 40, (160, 165, 175), 1)
    D.ell(58, 58, 92, 92, (200, 70, 60))
    D.ell(70, 70, 80, 80, (200, 200, 210))
    D.line([(75, 59), (75, 91)], (240, 200, 120), 2); D.line([(59, 75), (91, 75)], (240, 200, 120), 2)


def _drakkar(D, o):
    """Bateau viking : coque longue, proue et poupe recourbées, voile rayée,
    boucliers ronds sur le bord, vagues."""
    D.poly([(6, 40), (12, 62), (24, 72), (76, 72), (88, 62), (94, 40), (84, 58), (16, 58)], (150, 95, 55))
    D.ell(2, 32, 12, 42, (150, 95, 55))
    D.line([(50, 58), (50, 10)], N, 3)
    D.rect(30, 14, 70, 46, (240, 230, 210), 1)
    for x in (34, 46, 58):
        D.rect(x, 14, x + 6, 46, (220, 60, 60), 0, False)
    D.rect(30, 14, 70, 46, None, 1)
    for x in range(22, 82, 12):
        D.ell(x - 5, 56, x + 5, 66, C["jaune"])
    D.arc((4, 74, 30, 88), 200, 340, (60, 140, 220), 3); D.arc((36, 74, 62, 88), 200, 340, (60, 140, 220), 3)
    D.arc((68, 74, 94, 88), 200, 340, (60, 140, 220), 3)


def _drapeau_finlande(D, o):
    D.rect(6, 22, 94, 78, W_, 3)
    D.rect(30, 22, 44, 78, (0, 53, 128), 0, False)
    D.rect(6, 43, 94, 57, (0, 53, 128), 0, False)
    D.rect(6, 22, 94, 78, None, 3)


def _drapeau_allemagne(D, o):
    D.rect(6, 22, 94, 41, N, 0, False)
    D.rect(6, 41, 94, 60, (221, 0, 0), 0, False)
    D.rect(6, 60, 94, 78, (255, 206, 0), 0, False)
    D.rect(6, 22, 94, 78, None, 3)


def _forge(D, o):
    """Atelier de forgeron : enclume, marteau, petit feu de forge, lame rouge."""
    D.poly([(30, 92), (38, 74), (62, 74), (70, 92)], (80, 80, 90))
    D.poly([(14, 56), (84, 56), (78, 64), (64, 66), (62, 74), (38, 74), (36, 66), (24, 64)], (110, 110, 120))
    D.rect(22, 50, 70, 56, (240, 90, 40), 1)
    D.line([(56, 8), (78, 40)], (140, 95, 55), 5)
    D.rect(40, 6, 66, 20, (120, 120, 130), 2)
    for x, h in ((80, 26), (88, 18), (94, 30)):
        D.poly([(x - 6, 50), (x, 50 - h), (x + 6, 50)], C["orange"], False)
    D.poly([(84, 50), (88, 38), (92, 50)], C["jaune"], False)


def _fer(D, o):
    """Morceau de fer brut (loupe de fer) gris foncé, avec reflets et
    petites bulles de scories."""
    D.poly([(14, 60), (22, 36), (44, 24), (70, 28), (88, 46), (84, 70), (60, 82), (30, 80)], (110, 105, 110))
    D.poly([(30, 44), (46, 34), (60, 36)], None, False)
    D.line([(30, 46), (46, 36), (62, 38)], (190, 190, 200), 3)
    for x, y, r in ((40, 60, 4), (58, 56, 3), (68, 66, 4), (30, 66, 3), (54, 70, 2.5)):
        D.ell(x - r, y - r, x + r, y + r, (70, 60, 60), False)


def _carte_finlande(D, o):
    """Finlande très simplifiée (avec la mer autour), point orange au
    sud-ouest (Pöytyä). fleches=True : flèches de la côte vers l'intérieur."""
    D.rect(4, 4, 96, 96, (150, 200, 240), 8)
    pts = [(40, 6), (52, 8), (54, 22), (62, 30), (66, 46), (72, 58), (70, 74), (60, 86), (44, 92), (30, 90),
           (26, 80), (32, 68), (36, 54), (40, 40), (36, 26), (42, 18)]
    D.poly(pts, (130, 190, 100))
    D.poly([(4, 4), (34, 4), (38, 18), (30, 30), (18, 34), (4, 30)], (170, 205, 140))
    if o.get("point", True):
        D.ell(29, 79, 39, 89, C["orange"])
    if o.get("fleches"):
        for (x0, y0, x1, y1) in ((34, 84, 50, 70), (46, 88, 60, 72)):
            D.line([(x0, y0), (x1, y1)], (200, 60, 40), 3)
            D.poly([(x1, y1), (x1 - 6, y1 + 1), (x1 - 1, y1 + 6)], (200, 60, 40), False)


def _tombe_viking(D, o):
    """Tombe viking : butte d'herbe avec des pierres levées autour, et une
    épée posée dans la terre (coupe)."""
    D.rect(4, 56, 96, 94, (150, 110, 75), 4)
    D.d.pieslice(D.p(8, 30, 92, 84), 180, 360, fill=(110, 175, 90), outline=N, width=D.lw)
    for x in (10, 26, 74, 90):
        D.poly([(x - 4, 60), (x - 2, 46), (x + 2, 44), (x + 4, 60)], (170, 170, 175))
    D.line([(24, 76), (76, 76)], (210, 215, 225), 4)
    D.line([(70, 70), (70, 82)], (120, 90, 60), 3)
    D.ell(76, 73, 82, 79, (200, 160, 70), False)


def _sac(D, o):
    """Sac à main générique avec une étiquette de texte (marque inventée)."""
    c = o.get("couleur", (200, 80, 90))
    D.arc((30, 8, 70, 48), 180, 360, N, 5)
    D.rect(14, 28, 86, 92, c, 8)
    D.rect(30, 50, 70, 68, W_, 2)
    D.text(50, 59, o.get("texte", "MARQUE"), 8, N)


def _croix(D, o):
    """Grande croix rouge (faux, erreur)."""
    c = o.get("couleur", (225, 55, 55))
    D.poly([(16, 26), (26, 16), (50, 40), (74, 16), (84, 26), (60, 50), (84, 74), (74, 84), (50, 60),
            (26, 84), (16, 74), (40, 50)], c)


def _ateliers(D, o):
    """Plusieurs petits ateliers (maisons à cheminée qui fume) reliés par un chemin."""
    for x0, y0, s in ((6, 46, 1.0), (54, 30, 0.85), (58, 66, 0.7)):
        w = 38 * s; h = 26 * s
        D.rect(x0, y0, x0 + w, y0 + h, (200, 150, 100), 1)
        D.poly([(x0 - 3, y0), (x0 + w / 2, y0 - 16 * s), (x0 + w + 3, y0)], (170, 70, 50))
        D.rect(x0 + w * 0.65, y0 - 14 * s, x0 + w * 0.8, y0 - 4 * s, (120, 120, 130), 0.5)
        D.ell(x0 + w * 0.6, y0 - 26 * s, x0 + w * 0.9, y0 - 16 * s, (210, 210, 215))
        D.rect(x0 + w * 0.4, y0 + h * 0.45, x0 + w * 0.6, y0 + h, (110, 70, 40), 0.5)
    D.line([(26, 74), (60, 52), (66, 86)], (170, 140, 100), 2.5)


DESSINS.update(epee=_epee, lame=_lame, viking=_viking, drakkar=_drakkar, drapeau_finlande=_drapeau_finlande,
               drapeau_allemagne=_drapeau_allemagne, forge=_forge, fer=_fer, carte_finlande=_carte_finlande,
               tombe_viking=_tombe_viking, sac=_sac, croix=_croix, ateliers=_ateliers)
NOMS = sorted(DESSINS)


# ---------- ajoutés le 2026-12-16 (Boston Tea Party, 1773) ----------
def _caisse_the(D, o):
    """Caisse de thé en bois vue de face (planches, coins renforcés), étiquette THÉ.
    ouverte=True : couvercle soulevé et feuilles de thé qui dépassent."""
    D.rect(10, 34, 90, 92, (190, 135, 80), 3)
    for y in (53, 72):
        D.line([(12, y), (88, y)], (130, 85, 45), 2.5)
    for x0 in (10, 80):
        D.rect(x0, 34, x0 + 10, 92, (150, 100, 55), 1)
    D.rect(30, 50, 70, 70, C["creme"], 2)
    D.text(50, 62, o.get("texte", "THÉ"), 13, N)
    if o.get("ouverte"):
        D.poly([(8, 30), (92, 30), (98, 8), (14, 14)], (205, 150, 95))
        for x, y in ((24, 34), (40, 30), (58, 33), (74, 30)):
            D.ell(x, y - 6, x + 12, y + 2, (70, 120, 60))
    else:
        D.rect(8, 26, 92, 36, (205, 150, 95), 2)


def _tasse_the(D, o):
    """Tasse de thé fumante sur sa soucoupe."""
    D.ell(8, 78, 92, 94, W_)
    D.poly([(20, 40), (78, 40), (72, 78), (26, 78)], o.get("couleur", W_))
    D.ell(20, 34, 78, 46, (160, 95, 45))
    D.arc((70, 46, 94, 70), 270, 90, N, 5)
    D.rect(30, 56, 68, 62, C["orange"], 1, False)
    for x in (36, 50, 62):
        D.arc((x - 6, 8, x + 6, 22), 90, 270, (150, 150, 160), 3)
        D.arc((x - 6, 20, x + 6, 32), 270, 90, (150, 150, 160), 3)


def _theiere(D, o):
    """Théière ronde avec bec et anse."""
    D.poly([(80, 50), (96, 30), (92, 28), (76, 44)], o.get("couleur", C["bleu"]))
    D.arc((2, 38, 26, 72), 90, 270, N, 6)
    D.ell(14, 32, 84, 92, o.get("couleur", C["bleu"]))
    D.rect(34, 24, 64, 34, o.get("couleur", C["bleu"]), 3)
    D.ell(44, 14, 54, 24, C["jaune"])
    D.arc((24, 50, 74, 80), 20, 160, W_, 3)


def _navire_marchand(D, o):
    """Navire marchand du XVIIIe à deux mâts, sans drapeau national, coque brune."""
    D.poly([(6, 62), (94, 62), (82, 86), (18, 86)], (130, 85, 50))
    D.line([(10, 70), (90, 70)], (90, 55, 30), 3)
    for xm, h in ((34, 12), (66, 18)):
        D.line([(xm, 62), (xm, h)], N, 3)
        D.poly([(xm - 14, h + 6), (xm + 14, h + 6), (xm + 16, h + 22), (xm - 16, h + 22)], C["creme"])
        D.poly([(xm - 15, h + 26), (xm + 15, h + 26), (xm + 17, h + 42), (xm - 17, h + 42)], C["creme"])
    D.line([(34, 12), (6, 58)], N, 1.5); D.line([(66, 18), (94, 58)], N, 1.5)
    if o.get("caisses"):
        for x in (40, 52):
            D.rect(x, 52, x + 10, 62, (190, 135, 80), 1)
    D.line([(2, 90), (98, 90)], (60, 140, 220), 3)


def _colon(D, o):
    """Silhouette neutre d'habitant vers 1770 : tricorne, veste longue, foulard blanc. Pas de visage détaillé."""
    c = o.get("couleur", (90, 110, 150))
    D.poly([(18, 96), (24, 58), (38, 46), (62, 46), (76, 58), (82, 96)], c)
    D.poly([(44, 46), (56, 46), (52, 60), (48, 60)], W_)
    for y in (64, 74, 84):
        D.ell(48, y, 52, y + 4, C["jaune"], False)
    D.ell(36, 20, 64, 48, (240, 210, 180))
    D.poly([(28, 24), (50, 8), (72, 24), (50, 18)], N)
    D.poly([(32, 22), (68, 22), (64, 26), (36, 26)], N)


def _deguise(D, o):
    """Habitant déguisé pour ne pas être reconnu : silhouette avec capuche,
    couverture sur les épaules, visage noirci de suie (aucun costume d'un peuple)."""
    c = o.get("couleur", (110, 80, 60))
    D.poly([(16, 96), (22, 56), (36, 44), (64, 44), (78, 56), (84, 96)], c)
    D.line([(20, 70), (80, 70)], C["rouge"], 3); D.line([(18, 80), (82, 80)], C["jaune"], 3)
    D.ell(34, 14, 66, 50, (60, 55, 55))
    D.ell(42, 26, 48, 32, W_, False); D.ell(52, 26, 58, 32, W_, False)
    D.arc((26, 6, 74, 58), 180, 360, c, 8)
    if o.get("hache", False):
        D.line([(82, 40), (90, 80)], C["brun"], 4)
        D.poly([(76, 36), (88, 34), (86, 46)], C["gris"])


def _cadenas(D, o):
    """Cadenas. casse=True : anse ouverte et éclats."""
    c = o.get("couleur", C["jaune"])
    if o.get("casse"):
        D.arc((26, 4, 62, 50), 180, 330, N, 7)
        for a, b in (((72, 20), (82, 14)), ((74, 30), (86, 30)), ((70, 10), (74, 2))):
            D.line([a, b], C["rouge"], 3)
    else:
        D.arc((28, 8, 72, 54), 180, 360, N, 7)
        D.line([(28, 31), (28, 46)], N, 7); D.line([(72, 31), (72, 46)], N, 7)
    D.rect(18, 42, 82, 94, c, 8)
    D.ell(44, 58, 56, 70, N, False); D.rect(47, 66, 53, 80, N, 1, False)


def _etiquette_prix(D, o):
    """Étiquette de prix (forme de ticket avec trou), texte au choix."""
    c = o.get("couleur", C["orange"])
    D.poly([(6, 50), (26, 20), (94, 20), (94, 80), (26, 80)], c)
    D.ell(16, 44, 28, 56, W_)
    D.text(60, 52, o.get("texte", "TAXE"), o.get("taille", 18), W_)


def _urne(D, o):
    """Urne de vote avec bulletin. barre=True : grande croix rouge par-dessus (pas de vote)."""
    D.rect(16, 40, 84, 94, C["ciel"], 4)
    D.rect(36, 40, 64, 46, N, 1, False)
    D.rect(38, 8, 62, 42, W_, 2)
    D.line([(44, 18), (56, 30)], N, 2.5); D.line([(56, 18), (44, 30)], N, 2.5)
    D.text(50, 72, o.get("texte", "VOTE"), 14, N)
    if o.get("barre"):
        D.poly([(10, 20), (20, 10), (50, 40), (80, 10), (90, 20), (60, 50), (90, 80), (80, 90), (50, 60),
                (20, 90), (10, 80), (40, 50)], (225, 55, 55))


def _port_ferme(D, o):
    """Quai du port barré par une grosse chaîne avec cadenas, eau et un navire au loin."""
    D.rect(0, 62, 100, 100, (70, 140, 230), 0, False)
    D.rect(0, 50, 30, 100, (150, 120, 90), 2)
    D.rect(70, 50, 100, 100, (150, 120, 90), 2)
    D.poly([(46, 40), (54, 40), (52, 30), (48, 30)], (130, 85, 50))
    D.line([(50, 30), (50, 14)], N, 2); D.poly([(50, 16), (60, 24), (50, 26)], C["creme"])
    for i in range(9):
        x = 28 + i * 5.5
        D.ell(x, 52 + (i % 2) * 2, x + 8, 60 + (i % 2) * 2, None)
    D.rect(42, 58, 58, 76, C["jaune"], 3)
    D.arc((44, 48, 56, 64), 180, 360, N, 3)
    D.text(50, 90, o.get("texte", "FERMÉ"), 11, W_)


def _vagues(D, o):
    """Mer agitée avec éclaboussures (plouf) et feuilles de thé qui flottent."""
    D.rect(2, 50, 98, 96, (70, 140, 230), 6)
    for y in (60, 72, 84):
        for x in range(6, 92, 18):
            D.arc((x, y - 6, x + 18, y + 6), 200, 340, W_, 2.5)
    D.poly([(40, 50), (34, 22), (44, 38), (50, 10), (56, 38), (66, 22), (60, 50)], (180, 220, 250))
    for x, y in ((18, 66), (70, 76), (30, 88), (82, 62)):
        D.ell(x, y, x + 8, y + 5, (90, 70, 40), False)


def _poing(D, o):
    """Bulle de colère : nuage rouge avec éclair (colère qui monte), sans personne."""
    D.ell(10, 24, 50, 64, C["rouge"]); D.ell(36, 14, 80, 58, C["rouge"]); D.ell(50, 38, 92, 78, C["rouge"])
    D.ell(16, 44, 62, 86, C["rouge"])
    D.poly([(52, 26), (38, 54), (50, 54), (42, 80), (66, 46), (54, 46), (62, 26)], C["jaune"])


def _canon(D, o):
    """Petit canon ancien sur roues (début de guerre), sans fumée violente."""
    D.poly([(14, 40), (80, 26), (84, 40), (20, 58)], (70, 70, 80))
    D.ell(78, 24, 90, 42, (50, 50, 60))
    D.rect(20, 54, 60, 66, C["brun"], 2)
    D.ell(14, 54, 42, 82, C["brun"]); D.ell(24, 64, 32, 72, N, False)
    D.ell(44, 54, 72, 82, C["brun"]); D.ell(54, 64, 62, 72, N, False)


def _carte_boston(D, o):
    """Carte simplifiée de la côte Est de l'Amérique du Nord avec l'océan Atlantique,
    point orange sur Boston, et l'Angleterre à droite si angleterre=True."""
    D.rect(2, 2, 98, 98, (120, 180, 240), 6)
    D.poly([(2, 4), (40, 4), (46, 14), (44, 24), (52, 30), (44, 40), (40, 54), (34, 66), (30, 80), (26, 96), (2, 96)],
           (130, 190, 100))
    D.ell(43, 23, 51, 31, C["orange"])
    if o.get("angleterre", True):
        D.poly([(84, 14), (90, 10), (94, 22), (92, 36), (86, 40), (82, 30)], (130, 190, 100))
        D.ell(85, 28, 91, 34, C["rouge"])
        D.line([(54, 28), (80, 30)], N, 1.5)
    D.text(26, 58, "AMÉRIQUE", 8, N)


DESSINS.update(caisse_the=_caisse_the, tasse_the=_tasse_the, theiere=_theiere, navire_marchand=_navire_marchand,
               colon=_colon, deguise=_deguise, cadenas=_cadenas, etiquette_prix=_etiquette_prix, urne=_urne,
               port_ferme=_port_ferme, vagues=_vagues, colere=_poing, canon=_canon, carte_boston=_carte_boston)
NOMS = sorted(DESSINS)


# ---------- ajoutés le 2026-12-16 (actu nouvelle musaraigne du Colorado) ----------
def _musaraigne(D, o):
    """Musaraigne originale de profil : petit corps brun gris, tête ronde
    prolongée par un long museau pointu, minuscules yeux et oreilles, queue fine.
    couleur = pelage."""
    c = o.get("couleur", (150, 120, 95))
    v = tuple(min(255, x + 55) for x in c)
    f = tuple(max(0, x - 35) for x in c)
    D.line([(22, 68), (10, 66), (4, 58)], N, 5.5); D.line([(22, 68), (10, 66), (4, 58)], (215, 170, 160), 2.5)
    D.rect(30, 76, 37, 87, (215, 170, 160), 3); D.rect(54, 76, 61, 87, (215, 170, 160), 3)
    D.ell(16, 44, 68, 82, c)
    D.ell(24, 64, 60, 81, v, False)
    D.poly([(70, 52), (97, 64), (95, 69), (70, 72)], c)
    D.ell(54, 42, 80, 74, c)
    D.ell(94, 62, 100, 70, (240, 130, 150))
    D.ell(58, 44, 65, 51, f, False)
    D.ell(71, 54, 75, 58, N, False)
    D.line([(90, 70), (99, 76)], N, 1.2); D.line([(90, 66), (99, 61)], N, 1.2)


def _crane_mini(D, o):
    """Petit crâne de musaraigne vu de profil : boîte crânienne ronde, long
    museau, petites dents. etoile=True ajoute un éclat (trouvaille)."""
    os_ = (245, 238, 220)
    D.ell(8, 30, 52, 70, os_)
    D.poly([(40, 36), (94, 52), (94, 58), (42, 66)], os_)
    D.ell(24, 40, 38, 54, (200, 190, 170))
    for x in range(50, 92, 7):
        D.poly([(x, 59), (x + 5, 59), (x + 2.5, 66)], W_)
    D.line([(10, 52), (46, 54)], (190, 180, 160), 1.5)
    if o.get("etoile"):
        p = []
        for i in range(8):
            r = 12 if i % 2 == 0 else 4
            a = i * math.pi / 4
            p.append((82 + r * math.cos(a), 22 + r * math.sin(a)))
        D.poly(p, C["jaune"])


def _carte_usa(D, o):
    """Carte simplifiée des États-Unis (48 États) avec le Colorado en orange
    (colorado=True) et un point sur le Texas (texas=True)."""
    D.rect(2, 14, 98, 86, C["ciel"], 5)
    D.poly([(6, 24), (30, 22), (56, 24), (72, 22), (80, 28), (90, 24), (94, 30), (88, 40), (86, 52), (78, 60),
            (74, 72), (66, 64), (56, 66), (50, 78), (44, 70), (34, 64), (22, 62), (12, 54), (6, 40)], C["vert"])
    if o.get("colorado", True):
        D.rect(32, 36, 46, 48, C["orange"], 0)
    if o.get("texas"):
        D.ell(41, 58, 49, 66, C["rouge"])
    if o.get("point"):
        px, py = o["point"]
        D.ell(px - 5, py - 5, px + 5, py + 5, C["orange"])


def _piege(D, o):
    """Petit piège-boîte en métal pour attraper sans blesser (porte ouverte)."""
    D.poly([(10, 46), (70, 46), (90, 34), (30, 34)], (205, 210, 220))
    D.poly([(10, 46), (70, 46), (70, 78), (10, 78)], (180, 186, 198))
    D.poly([(70, 46), (90, 34), (90, 66), (70, 78)], (150, 156, 170))
    D.poly([(10, 46), (10, 78), (2, 84), (2, 52)], (220, 225, 235))
    D.ell(30, 56, 46, 68, (200, 160, 90))


def _scanner(D, o):
    """Appareil de scanner (micro-scanner) : anneau, plateau, petit écran."""
    D.rect(6, 70, 94, 90, (160, 170, 185), 4)
    D.ell(22, 10, 78, 66, (230, 235, 245)); D.ell(36, 24, 64, 52, (60, 70, 90))
    D.rect(10, 40, 90, 46, (200, 205, 215), 2)
    D.rect(70, 74, 88, 86, C["turquoise"], 2)
    D.arc((30, 18, 70, 58), 200, 340, C["turquoise"], 3)


def _vache(D, o):
    """Vache de troupeau stylisée de profil (pâturage)."""
    D.ell(14, 36, 74, 72, W_)
    D.ell(24, 42, 40, 56, N, False); D.ell(50, 56, 64, 68, N, False)
    D.ell(66, 28, 92, 54, W_); D.ell(78, 44, 96, 58, (255, 180, 190))
    D.ell(76, 34, 81, 39, N, False)
    D.poly([(70, 30), (66, 20), (74, 28)], C["beige"]); D.poly([(84, 28), (90, 20), (88, 30)], C["beige"])
    for x in (20, 32, 56, 66):
        D.rect(x, 68, x + 6, 90, W_, 2)
    D.line([(14, 46), (6, 60)], N, 3)


def _piece(D, o):
    """Petite pièce de monnaie dorée générique (sans motif réel). texte optionnel."""
    D.ell(10, 10, 90, 90, (230, 185, 70)); D.ell(20, 20, 80, 80, (250, 210, 90))
    if o.get("texte"):
        D.text(50, 52, o["texte"], 22, (150, 105, 30))


def _balance(D, o):
    """Balance à deux plateaux, penchée à droite (droite plus lourde) si
    penche=1, à gauche si -1, équilibre si 0."""
    p = o.get("penche", 0)
    D.rect(46, 30, 54, 86, C["brun"], 2); D.rect(30, 84, 70, 94, C["brun"], 3)
    yl, yr = 30 + 8 * p, 30 - 8 * p
    yl, yr = 30 - 8 * p, 30 + 8 * p
    D.line([(10, yl), (90, yr)], N, 4)
    D.ell(46, 24, 54, 32, C["orange"])
    for x, y in ((14, yl), (86, yr)):
        D.line([(x, y), (x - 10, y + 24)], N, 2); D.line([(x, y), (x + 10, y + 24)], N, 2)
        D.d.chord(D.p(x - 14, y + 16, x + 14, y + 34), 0, 180, fill=(200, 205, 215), outline=N, width=D.lw)


def _troupeau(D, o):
    """Prairie de montagne : herbe et clôture (pâturage)."""
    D.rect(4, 30, 96, 94, (130, 190, 100), 5)
    D.poly([(4, 40), (30, 14), (52, 34), (74, 10), (96, 36), (96, 44), (4, 48)], (105, 125, 160), False)
    for x in range(10, 96, 16):
        D.rect(x, 62, x + 4, 86, C["brun"], 1)
    D.line([(8, 68), (94, 68)], C["brun"], 3); D.line([(8, 78), (94, 78)], C["brun"], 3)


DESSINS.update(musaraigne=_musaraigne, crane_mini=_crane_mini, carte_usa=_carte_usa, piege=_piege,
               scanner=_scanner, vache=_vache, piece=_piece, balance=_balance, troupeau=_troupeau)
NOMS = sorted(DESSINS)


# ---------- ajoutés le 2026-12-17 (premier vol des frères Wright, 1903) ----------
TOILE = (246, 236, 210)
BOIS_C = (190, 140, 90)


def _flyer(D, o):
    """Avion de 1903 de type Flyer, vu de trois quarts : deux ailes de toile
    claire reliées par des mâts, gouvernail de profondeur à l'avant, double
    dérive à l'arrière, deux hélices. pilote=True : pilote allongé sur l'aile
    du bas. vol=True : traits de vitesse. rail=True : rail de départ en bois."""
    if o.get("rail"):
        D.poly([(4, 84), (96, 70), (96, 74), (4, 88)], BOIS_C)
    if o.get("vol"):
        for y in (40, 52, 64):
            D.line([(84, y + 4), (98, y + 2)], (120, 170, 220), 2.5)
    # hélices (derrière)
    D.ell(62, 30, 70, 62, (215, 220, 230, 170)); D.ell(76, 28, 84, 58, (215, 220, 230, 170))
    # aile du bas
    D.poly([(8, 56), (74, 46), (90, 52), (24, 62)], TOILE)
    # mâts
    for x0, y0 in ((16, 37), (32, 35), (48, 32), (64, 30), (80, 28)):
        D.line([(x0 + 1, y0 + 4), (x0 + 1, y0 + 22)], BOIS_C, 2.2)
    # pilote allongé
    if o.get("pilote", True):
        D.ell(36, 46, 58, 54, (60, 70, 95)); D.ell(30, 44, 38, 52, (235, 200, 170))
        D.ell(30, 42, 38, 47, N, False)
    # aile du haut
    D.poly([(8, 34), (74, 24), (90, 30), (24, 40)], TOILE)
    for x in (24, 40, 56, 72):
        D.line([(x - 6, 35 - (x - 24) * 0.15), (x + 6, 38 - (x - 24) * 0.15)], (200, 185, 150), 1.2)
    # gouvernail avant (à gauche)
    D.line([(10, 48), (2, 46)], BOIS_C, 2); D.line([(10, 54), (2, 52)], BOIS_C, 2)
    D.poly([(-2, 42), (10, 40), (14, 43), (2, 45)], TOILE)
    D.poly([(-2, 49), (10, 47), (14, 50), (2, 52)], TOILE)
    # double dérive arrière (à droite)
    D.line([(88, 44), (94, 42)], BOIS_C, 2)
    D.rect(92, 30, 96, 50, TOILE, 1); D.rect(96, 29, 100, 49, TOILE, 1)


def _velo(D, o):
    """Bicyclette ancienne (vers 1900), roues égales, cadre rouge, selle."""
    c = o.get("couleur", C["rouge"])
    for cx in (26, 74):
        D.ell(cx - 20, 50, cx + 20, 90, None); D.ell(cx - 3, 67, cx + 3, 73, N, False)
        for a in range(0, 180, 30):
            r = math.radians(a)
            D.line([(cx - 18 * math.cos(r), 70 - 18 * math.sin(r)), (cx + 18 * math.cos(r), 70 + 18 * math.sin(r))],
                   (120, 120, 130), 1)
    D.line([(26, 70), (46, 70), (38, 44), (26, 70)], c, 4.5)
    D.line([(46, 70), (66, 44), (38, 44)], c, 4.5)
    D.line([(66, 44), (74, 70)], c, 4.5)
    D.line([(66, 44), (64, 34), (74, 32)], N, 3.5)
    D.line([(38, 44), (36, 36)], N, 3); D.rect(28, 32, 44, 37, (80, 60, 45), 2)
    D.ell(42, 66, 50, 74, (90, 90, 100))


def _dune(D, o):
    """Dunes de sable au bord de la mer, quelques herbes, ciel clair."""
    D.rect(2, 10, 98, 92, C["ciel"], 6)
    D.ell(66, 16, 84, 34, C["jaune"])
    D.poly([(2, 72), (98, 66), (98, 92), (2, 92)], (80, 150, 210), False)
    D.poly([(2, 72), (20, 46), (40, 40), (60, 54), (78, 44), (98, 58), (98, 82), (2, 86)], (240, 210, 150))
    D.poly([(40, 40), (60, 54), (52, 70), (34, 58)], (222, 188, 125), False)
    for x in (22, 28, 70, 76, 82):
        D.line([(x, 56), (x - 3, 46)], (110, 150, 70), 1.8); D.line([(x, 56), (x + 3, 47)], (110, 150, 70), 1.8)


def _manche_a_air(D, o):
    """Manche à air gonflée par le vent sur un mât, traits de vent."""
    D.line([(16, 92), (16, 14)], (120, 120, 130), 4)
    D.poly([(18, 18), (88, 28), (88, 40), (18, 46)], C["orange"])
    for x in (36, 54, 72):
        D.poly([(x, 20.5 + (x - 18) * 0.143), (x + 9, 22 + (x - 18) * 0.143),
                (x + 9, 44 - (x - 18) * 0.084), (x, 45 - (x - 18) * 0.084)], W_, False)
    for y, x0 in ((60, 30), (72, 44), (84, 24)):
        D.line([(x0, y), (x0 + 50, y)], (110, 170, 230), 3)
        D.arc((x0 + 44, y - 8, x0 + 58, y + 2), 270, 120, (110, 170, 230), 3)


def _helice(D, o):
    """Hélice en bois à deux pales, avec un cercle de rotation."""
    D.ell(8, 8, 92, 92, None, True, 2)
    D.arc((8, 8, 92, 92), 200, 330, C["orange"], 4)
    D.arc((8, 8, 92, 92), 20, 150, C["orange"], 4)
    D.poly([(50, 50), (40, 14), (50, 10), (58, 16)], BOIS_C)
    D.poly([(50, 50), (60, 86), (50, 90), (42, 84)], BOIS_C)
    D.ell(43, 43, 57, 57, (120, 120, 130))


def _moteur(D, o):
    """Petit moteur à essence ancien à quatre cylindres, avec volant."""
    D.rect(14, 48, 76, 82, (130, 135, 150), 4)
    for x in (18, 32, 46, 60):
        D.rect(x, 22, x + 12, 50, (175, 180, 195), 2)
        for y in (28, 34, 40):
            D.line([(x + 1, y), (x + 11, y)], N, 1.5)
    D.ell(70, 40, 96, 90, (90, 95, 110)); D.ell(79, 59, 87, 67, N, False)
    D.rect(20, 82, 34, 90, (90, 95, 110), 2); D.rect(56, 82, 70, 90, (90, 95, 110), 2)
    for x, y in ((8, 20), (4, 34)):
        D.line([(x, y), (x + 8, y - 4)], (150, 150, 160), 2)


def _oiseau(D, o):
    """Oiseau de mer qui plane et penche ses ailes pour tourner."""
    D.poly([(50, 50), (8, 26), (18, 22), (40, 38)], W_)
    D.poly([(50, 50), (90, 62), (86, 70), (62, 60)], (230, 235, 245))
    D.ell(36, 40, 70, 60, W_)
    D.ell(62, 38, 80, 54, W_); D.ell(70, 42, 74, 46, N, False)
    D.poly([(78, 46), (92, 48), (78, 51)], C["orange"])
    D.poly([(36, 50), (22, 56), (36, 56)], W_)
    D.arc((10, 10, 90, 90), 200, 260, C["orange"], 3)


def _aile_tordue(D, o):
    """Aile de toile dont le bout se tord (gauchissement), flèches de torsion."""
    D.poly([(6, 46), (50, 40), (94, 26), (96, 38), (52, 56), (8, 60)], TOILE)
    D.line([(50, 40), (52, 56)], BOIS_C, 2)
    for x in (20, 34, 66, 80):
        D.line([(x, 44 - (x > 50) * (x - 50) * 0.25), (x + 1, 58 - (x > 50) * (x - 50) * 0.38)], (200, 185, 150), 1.2)
    D.arc((72, 6, 98, 32), 180, 330, C["orange"], 4)
    D.poly([(94, 12), (100, 20), (91, 21)], C["orange"], False)
    D.arc((72, 50, 98, 76), 30, 180, C["orange"], 4)
    D.poly([(93, 74), (100, 66), (90, 64)], C["orange"], False)


def _pilote_allonge(D, o):
    """Pilote de 1903 allongé à plat ventre sur l'aile, hanches dans un berceau
    (flèches : il bouge les hanches pour tordre les ailes)."""
    D.poly([(4, 70), (96, 62), (96, 70), (4, 78)], TOILE)
    D.ell(26, 52, 74, 66, (60, 70, 95))
    D.rect(52, 50, 70, 66, BOIS_C, 3)
    D.ell(10, 46, 28, 62, (235, 200, 170)); D.ell(10, 44, 28, 53, N, False)
    D.line([(74, 60), (92, 58)], (60, 70, 95), 5)
    D.line([(56, 40), (46, 40)], C["orange"], 3); D.poly([(46, 36), (40, 40), (46, 44)], C["orange"], False)
    D.line([(66, 40), (76, 40)], C["orange"], 3); D.poly([(76, 36), (82, 40), (76, 44)], C["orange"], False)


def _frere(D, o):
    """Silhouette neutre d'un homme vers 1900 : casquette plate, veste et col
    blanc. couleur = veste."""
    c = o.get("couleur", (90, 100, 130))
    D.poly([(20, 96), (24, 56), (36, 46), (64, 46), (76, 56), (80, 96)], c)
    D.poly([(42, 46), (50, 60), (58, 46)], W_)
    D.ell(34, 14, 66, 46, (235, 205, 175))
    D.poly([(30, 22), (40, 10), (62, 10), (70, 22), (74, 26), (30, 26)], (110, 100, 90))


def _toile(D, o):
    """Petit morceau de toile claire aux bords effilochés (bout d'aile)."""
    D.poly([(16, 24), (84, 18), (88, 78), (20, 84)], TOILE)
    for x in (30, 44, 58, 72):
        D.line([(x, 22 - (x - 16) * 0.08), (x + 2, 82 - (x - 16) * 0.08)], (220, 205, 170), 1.2)
    for i in range(7):
        x = 20 + i * 10
        D.line([(x, 84 - i * 0.9), (x + 1, 91 - i * 0.9)], (200, 185, 150), 1.4)


DESSINS.update(flyer=_flyer, velo=_velo, dune=_dune, manche_a_air=_manche_a_air, helice=_helice,
               moteur=_moteur, oiseau=_oiseau, aile_tordue=_aile_tordue, pilote_allonge=_pilote_allonge,
               frere=_frere, toile=_toile)
NOMS = sorted(DESSINS)


# ---------- ajoutés le 2026-12-17 (actu rat-taupe nu qui respire par la peau) ----------
ROSE_PEAU = (246, 178, 170)


def _rat_taupe(D, o):
    """Rat-taupe nu original de profil : corps rose ridé sans poils, petite tête,
    minuscules yeux, deux grandes incisives qui dépassent, courtes pattes.
    bebe=True : plus petit, plus rond, plus rose. rides=False : sans plis."""
    bebe = o.get("bebe")
    c = (250, 196, 190) if bebe else ROSE_PEAU
    f = tuple(max(0, v - 45) for v in c)
    if bebe:
        D.line([(26, 70), (16, 72)], N, 4.5); D.line([(26, 70), (16, 72)], c, 2)
        D.rect(36, 72, 44, 82, c, 3); D.rect(58, 72, 66, 82, c, 3)
        D.ell(22, 38, 76, 78, c)
        D.ell(60, 36, 90, 66, c)
        D.ell(77, 46, 81, 50, N, False)
        D.ell(86, 52, 93, 58, (235, 120, 130))
        D.rect(84, 58, 89, 66, W_, 1)
    else:
        D.line([(14, 64), (4, 66)], N, 5); D.line([(14, 64), (4, 66)], c, 2.5)
        for x in (22, 38, 58, 72):
            D.rect(x, 70, x + 9, 84, c, 3)
        D.ell(10, 40, 82, 78, c)
        D.ell(66, 38, 96, 70, c)
        D.ell(84, 47, 87, 50, N, False)
        D.ell(92, 54, 99, 60, (235, 120, 130))
        D.rect(88, 60, 93, 72, (255, 250, 225), 1); D.rect(93, 60, 97, 71, (255, 250, 225), 1)
    if o.get("rides", True):
        xs = (34, 44, 54) if bebe else (24, 34, 44, 54, 64)
        for x in xs:
            D.arc((x - 6, 44 if not bebe else 42, x + 6, 74 if not bebe else 72), 250, 290, f, 1.6)
        D.arc((52, 50, 66, 70) if not bebe else (54, 44, 66, 66), 260, 300, f, 1.4)


def _terrier(D, o):
    """Coupe du sol : herbe en haut, terre brune, tunnels creusés et une
    chambre ronde. o2=True ajoute de rares bulles « O2 » (air pauvre)."""
    D.rect(4, 10, 96, 94, (165, 115, 75), 6)
    D.rect(4, 10, 96, 22, (110, 185, 90), 4)
    tun = (225, 190, 150)
    D.line([(20, 22), (24, 40), (40, 52), (66, 52), (80, 66), (90, 66)], N, 12)
    D.line([(20, 22), (24, 40), (40, 52), (66, 52), (80, 66), (90, 66)], tun, 8.5)
    D.ell(30, 60, 56, 84, tun)
    D.line([(40, 52), (42, 62)], N, 12); D.line([(40, 52), (42, 62)], tun, 8.5)
    for x, y in ((12, 34), (60, 34), (86, 40), (16, 80), (70, 84), (84, 82)):
        D.ell(x - 2.5, y - 2, x + 2.5, y + 2, (130, 90, 55), False)
    if o.get("o2"):
        D.ell(60, 45, 70, 55, W_); D.text(65, 51, "O2", 5)


def _respirometre(D, o):
    """Appareil à deux boîtes : la tête du rat-taupe dans la boîte de gauche,
    le corps dans celle de droite, séparées par un collier souple au cou.
    Petits tuyaux et cadrans sur chaque boîte."""
    verre = (210, 235, 250)
    D.rect(4, 28, 44, 82, verre, 6)
    D.rect(44, 22, 96, 88, verre, 6)
    c = ROSE_PEAU
    D.ell(52, 44, 90, 76, c)
    D.ell(18, 44, 46, 70, c)
    D.ell(24, 52, 27, 55, N, False)
    D.ell(13, 58, 19, 63, (235, 120, 130))
    D.rect(16, 63, 20, 70, (255, 250, 225), 1)
    D.rect(40, 40, 50, 74, (255, 205, 60), 3)
    for xx, col in ((24, C["bleu"]), (70, C["orange"])):
        D.line([(xx, 28), (xx, 12)], N, 5); D.line([(xx, 28), (xx, 12)], col, 3)
        D.ell(xx - 8, 2, xx + 8, 16, W_)
        D.line([(xx, 9), (xx + 4, 5)], N, 1.6)


def _peau_coupe(D, o):
    """Coupe de peau fine : surface rose ridée, petits vaisseaux rouges juste
    dessous, bulles « O2 » bleues qui entrent par le haut (fleches=True)."""
    D.rect(4, 40, 96, 92, (250, 200, 190), 6)
    D.line([(6, 44), (18, 38), (30, 46), (42, 38), (54, 46), (66, 38), (78, 46), (94, 40)], N, 3)
    for y, a in ((60, 0), (76, 7)):
        pts = [(6 + i * 4, y + 4 * math.sin(i * 0.8 + a)) for i in range(23)]
        D.line(pts, N, 6); D.line(pts, (220, 60, 70), 3.6)
    if o.get("fleches", True):
        for x in (24, 50, 76):
            D.ell(x - 9, 4, x + 9, 22, (120, 180, 245)); D.text(x, 14, "O2", 6.5, W_)
            D.line([(x, 24), (x, 36)], C["bleu"], 3.2)
            D.poly([(x - 4, 33), (x + 4, 33), (x, 39)], C["bleu"], False)


def _molecule_o2(D, o):
    """Molécule d'oxygène : deux boules bleues collées, écrit « O2 »."""
    D.ell(10, 26, 58, 74, (110, 170, 245)); D.ell(42, 26, 90, 74, (110, 170, 245))
    D.text(50, 54, "O2", 22, W_)


def _drapeau_canada(D, o):
    """Drapeau du Canada simplifié : bandes rouges, feuille d'érable stylisée."""
    D.line([(10, 10), (10, 92)], N, 4)
    D.rect(12, 18, 92, 64, W_, 2)
    D.d.rectangle(D.p(13, 19, 32, 63), fill=(225, 40, 45)); D.d.rectangle(D.p(72, 19, 91, 63), fill=(225, 40, 45))
    pts = [(52, 26), (55, 33), (60, 31), (58, 40), (64, 37), (62, 44), (66, 46), (56, 50), (53, 50), (53, 58),
           (51, 58), (51, 50), (48, 50), (38, 46), (42, 44), (40, 37), (46, 40), (44, 31), (49, 33)]
    D.poly(pts, (225, 40, 45), False)
    D.rect(12, 18, 92, 64, None, 2)


def _carte_afrique(D, o):
    """Afrique simplifiée, la Corne de l'Afrique en orange (est=True)."""
    afr = [(30, 8), (52, 6), (62, 14), (70, 26), (84, 32), (94, 36), (82, 48), (74, 60), (72, 72), (62, 86),
           (52, 94), (46, 84), (42, 66), (36, 54), (24, 50), (10, 44), (8, 30), (18, 16)]
    D.poly(afr, (240, 215, 160))
    if o.get("est", True):
        D.poly([(66, 30), (84, 32), (94, 36), (82, 48), (74, 58), (64, 54), (62, 40)], C["orange"])
    D.poly([(80, 70), (86, 66), (86, 78), (80, 82)], (240, 215, 160))
    for pt in ([o["point"]] if o.get("point") else []) + list(o.get("points", ())):
        # point orange (x, y sur la grille 100) : East London vers (58, 90), Comores vers (77, 66)
        x, y = pt
        D.ell(x - 5, y - 5, x + 5, y + 5, C["orange"])


def _goutte_humide(D, o):
    """Trois gouttes d'eau et un petit nuage : air humide."""
    D.ell(20, 8, 80, 40, (225, 235, 245))
    for x, y in ((30, 52), (52, 62), (72, 50)):
        D.poly([(x, y - 14), (x + 9, y + 4), (x - 9, y + 4)], (110, 175, 245), False)
        D.ell(x - 9, y - 4, x + 9, y + 14, (110, 175, 245))


DESSINS.update(rat_taupe=_rat_taupe, terrier=_terrier, respirometre=_respirometre, peau_coupe=_peau_coupe,
               molecule_o2=_molecule_o2, drapeau_canada=_drapeau_canada, carte_afrique=_carte_afrique,
               goutte_humide=_goutte_humide)
NOMS = sorted(DESSINS)


# ---------- ajoutés le 2026-12-18 (premier record de vitesse auto, 1898) ----------
def _roue_ancienne(D, cx, cy, r, jante=(60, 60, 70)):
    D.ell(cx - r, cy - r, cx + r, cy + r, (40, 40, 45))
    ri = r * 0.72
    D.ell(cx - ri, cy - ri, cx + ri, cy + ri, (235, 225, 200))
    for k in range(8):
        a = k * math.pi / 4
        D.line([(cx, cy), (cx + ri * math.cos(a), cy + ri * math.sin(a))], jante, 1.6)
    D.ell(cx - 3, cy - 3, cx + 3, cy + 3, N)


def _pilote_1898(D, x, y, veste=(90, 100, 130)):
    """Petite silhouette neutre assise (casquette plate, veste), centrée en x, y = haut des épaules."""
    D.poly([(x - 9, y + 16), (x - 8, y + 2), (x - 4, y - 1), (x + 4, y - 1), (x + 8, y + 2), (x + 9, y + 16)], veste)
    D.ell(x - 6, y - 13, x + 6, y - 1, (235, 205, 175))
    D.poly([(x - 8, y - 9), (x - 4, y - 15), (x + 5, y - 15), (x + 9, y - 9)], (110, 100, 90))


def _voiture_1898(D, o):
    """Voiture électrique vers 1898 vue de profil : caisse de calèche haute,
    caisse à batteries, grandes roues à rayons, siège et volant-barre.
    couleur = caisse, pilote=True ajoute une silhouette neutre."""
    c = o.get("couleur", (40, 90, 160))
    # châssis bas (batteries) puis caisse
    D.rect(14, 52, 86, 66, (70, 70, 80), 3)
    D.poly([(18, 52), (22, 36), (50, 36), (54, 44), (84, 44), (86, 52)], c)
    D.rect(56, 46, 82, 52, (255, 210, 80), 2)  # trappe batteries
    D.line([(60, 49), (78, 49)], N, 1.5)
    # siège
    D.rect(22, 26, 36, 38, (150, 60, 50), 3)
    # colonne de direction
    D.line([(46, 36), (52, 24)], N, 3); D.line([(48, 24), (56, 24)], N, 3)
    if o.get("pilote", True):
        _pilote_1898(D, 40, 26, o.get("veste", (90, 100, 130)))
    _roue_ancienne(D, 28, 70, 17)
    _roue_ancienne(D, 74, 72, 15)


def _jamais_contente(D, o):
    """Voiture-record de 1899 en forme d'obus (torpille) sur 4 roues, pilote
    assis au-dessus (silhouette neutre). Métal gris clair."""
    met = (200, 205, 215)
    D.poly([(10, 50), (16, 40), (30, 34), (70, 34), (84, 38), (94, 46), (84, 54), (70, 58), (30, 58), (16, 56)], met)
    D.line([(24, 46), (84, 46)], (160, 165, 180), 2)
    D.line([(40, 36), (40, 56)], (160, 165, 180), 1.5); D.line([(62, 36), (62, 56)], (160, 165, 180), 1.5)
    if o.get("pilote", True):
        _pilote_1898(D, 50, 24, o.get("veste", (190, 50, 50)))
        D.poly([(36, 36), (64, 36), (60, 32), (40, 32)], met)
    _roue_ancienne(D, 24, 70, 13); _roue_ancienne(D, 78, 70, 13)
    D.line([(24, 58), (24, 60)], N, 2); D.line([(78, 58), (78, 60)], N, 2)


def _voiture_reaction(D, o):
    """Voiture-fusée moderne générique (record de vitesse) : long fuseau, deux
    réacteurs, dérive, flamme bleue. Aucune marque."""
    D.poly([(4, 52), (20, 44), (70, 42), (84, 46), (84, 58), (20, 60)], (245, 245, 250))
    D.rect(56, 30, 92, 42, (60, 65, 80), 4); D.rect(56, 58, 92, 70, (60, 65, 80), 4)
    D.poly([(70, 42), (80, 18), (90, 18), (86, 44)], (235, 90, 60))
    D.ell(34, 44, 46, 52, (90, 170, 230))
    if o.get("flamme", True):
        D.poly([(92, 32), (100, 36), (92, 40)], (110, 190, 255), False)
        D.poly([(92, 60), (100, 64), (92, 68)], (110, 190, 255), False)
    D.ell(22, 60, 32, 70, N); D.ell(66, 70, 76, 80, N)


def _batterie(D, o):
    """Batterie : boîte avec bornes + et -, éclair jaune."""
    D.rect(10, 28, 90, 84, (60, 150, 90), 6)
    D.rect(20, 18, 34, 28, C["gris"], 2); D.rect(66, 18, 80, 28, C["gris"], 2)
    D.text(27, 40, "+", 16, W_); D.text(73, 40, "-", 18, W_)
    D.poly([(54, 34), (38, 60), (50, 60), (44, 80), (64, 52), (52, 52), (60, 34)], C["jaune"])


def _drapeau_belgique(D, o):
    """Drapeau belge : bandes verticales noire, jaune, rouge."""
    D.line([(10, 10), (10, 92)], N, 4)
    D.d.rectangle(D.p(12, 18, 39, 64), fill=(30, 30, 30))
    D.d.rectangle(D.p(39, 18, 66, 64), fill=(253, 218, 36))
    D.d.rectangle(D.p(66, 18, 92, 64), fill=(239, 51, 64))
    D.rect(12, 18, 92, 64, None, 2)


def _borne_km(D, o):
    """Borne kilométrique : pierre blanche au chapeau rouge, texte (ex. « 1 km »)."""
    D.poly([(24, 94), (24, 40), (30, 22), (50, 12), (70, 22), (76, 40), (76, 94)], W_)
    D.poly([(24, 40), (30, 22), (50, 12), (70, 22), (76, 40)], (220, 50, 50))
    t = o.get("texte", "1 km")
    D.text(50, 62, t, 18 if len(t) <= 4 else 13, N)


def _compteur(D, o):
    """Compteur de vitesse : cadran demi-cercle, graduations, aiguille sur
    valeur (0 à maxi), texte au centre."""
    v, mx = o.get("valeur", 63), o.get("maxi", 120)
    D.ell(6, 14, 94, 102, (40, 45, 60))
    D.d.rectangle(D.p(0, 66, 100, 100), fill=(0, 0, 0, 0))
    D.line([(8, 64), (92, 64)], N, 3.2)
    for k in range(7):
        a = math.pi + k * math.pi / 6
        D.line([(50 + 36 * math.cos(a), 58 + 36 * math.sin(a)), (50 + 42 * math.cos(a), 58 + 42 * math.sin(a))], W_, 2.5)
    a = math.pi + math.pi * min(1, v / mx)
    D.line([(50, 58), (50 + 34 * math.cos(a), 58 + 34 * math.sin(a))], C["orange"], 5)
    D.ell(45, 53, 55, 63, C["orange"])
    if o.get("texte"):
        D.rect(22, 70, 78, 92, W_, 4)
        D.text(50, 82, o["texte"], 13 if len(o["texte"]) > 6 else 15, N)


def _route_droite(D, o):
    """Route droite et plate vue en perspective, bas-côtés d'herbe, peupliers."""
    D.poly([(0, 40), (100, 40), (100, 100), (0, 100)], (150, 200, 110), False)
    D.poly([(44, 40), (56, 40), (92, 100), (8, 100)], (120, 120, 130))
    for y0, y1 in ((46, 54), (62, 72), (80, 94)):
        D.line([(50, y0), (50, y1)], W_, 1.5 + (y0 - 40) / 20)
    for x, h in ((14, 26), (28, 18), (78, 20), (90, 28)):
        D.ell(x - 5, 40 - h, x + 5, 42, (60, 140, 70))
    D.ell(36, 8, 52, 20, C["jaune"], False)


DESSINS.update(voiture_1898=_voiture_1898, jamais_contente=_jamais_contente, voiture_reaction=_voiture_reaction,
               batterie=_batterie, drapeau_belgique=_drapeau_belgique, borne_km=_borne_km, compteur=_compteur,
               route_droite=_route_droite)
NOMS = sorted(DESSINS)


# ---------- ajoutés le 18/12 (actu galaxie primitive UMP-DLA-1) ----------
def _quasar(D, o):
    """Quasar : disque de matière orange autour d'un cœur très brillant, deux jets bleus."""
    D.ell(4, 4, 96, 96, (18, 20, 48))
    D.poly([(46, 48), (54, 48), (60, 6), (40, 6)], (120, 190, 255), False)
    D.poly([(46, 52), (54, 52), (60, 94), (40, 94)], (120, 190, 255), False)
    D.ell(14, 40, 86, 60, C["orange"])
    D.ell(24, 44, 76, 56, C["jaune"], False)
    D.ell(38, 38, 62, 62, (255, 250, 220), False)
    D.ell(43, 43, 57, 57, W_, False)
    for a in range(8):
        import math as _m
        r0, r1 = 14, 22 + (a % 2) * 6
        ang = _m.radians(a * 45 + 22)
        D.line([(50 + r0 * _m.cos(ang), 50 + r0 * _m.sin(ang)), (50 + r1 * _m.cos(ang), 50 + r1 * _m.sin(ang))], W_, 2.5)


def _trou_noir(D, o):
    """Trou noir géant : sphère noire entourée d'un anneau de matière brillante."""
    D.ell(4, 4, 96, 96, (18, 20, 48))
    D.ell(10, 36, 90, 64, C["orange"])
    D.ell(18, 40, 82, 60, C["jaune"], False)
    D.ell(28, 28, 72, 72, (5, 5, 8))
    D.arc((24, 24, 76, 76), 190, 350, (255, 200, 120), 3)
    D.poly([(14, 50), (28, 46), (28, 54)], C["orange"], False)
    D.poly([(86, 50), (72, 46), (72, 54)], C["orange"], False)


def _spectre(D, o):
    """Bande de lumière arc-en-ciel ; raies=True ajoute des raies sombres (absorption)."""
    cols = [(150, 80, 220), (70, 110, 235), (60, 190, 230), (90, 200, 95), (250, 220, 60), (255, 150, 40), (235, 70, 70)]
    w = 84 / len(cols)
    for i, c in enumerate(cols):
        D.rect(8 + i * w, 34, 8 + (i + 1) * w + 0.5, 66, c, 0, False)
    D.rect(8, 34, 92, 66, None, 3)
    if o.get("raies", True):
        for x in o.get("pos", (22, 37, 58, 71)):
            D.line([(x, 34), (x, 66)], (15, 15, 20), 3.2)


def _atome(D, o):
    """Atome stylisé : boule de couleur avec une lettre (H, He, C, O) et une orbite.
    barre=True le barre d'une croix rouge."""
    c = o.get("couleur", C["bleu"])
    D.arc((6, 30, 94, 70), 0, 360, (90, 90, 110), 2.5)
    D.ell(24, 24, 76, 76, c)
    t = o.get("texte", "H")
    D.text(50, 54, t, 40 if len(t) == 1 else 30, W_)
    D.ell(84, 46, 92, 54, C["jaune"])
    if o.get("barre"):
        D.line([(16, 16), (84, 84)], (225, 55, 55), 9)


def _galaxie_naine(D, o):
    """Petite galaxie irrégulière (naine), nuage bleuté avec quelques étoiles."""
    import random as _r
    g = _r.Random(o.get("graine", 5))
    D.ell(4, 4, 96, 96, (18, 20, 48))
    D.ell(22, 30, 80, 72, (90, 120, 200), False)
    D.ell(30, 24, 70, 62, (120, 160, 230), False)
    D.ell(38, 36, 64, 60, (170, 200, 250), False)
    for _ in range(o.get("n", 22)):
        x, y = g.uniform(26, 76), g.uniform(28, 70)
        s = g.choice((1.0, 1.4, 2.0))
        D.ell(x - s, y - s, x + s, y + s, (255, 255, 235), False)


def _nuage_gaz(D, o):
    """Nuage de gaz léger ; pur=True le dessine bleu clair (gaz presque pur)."""
    c = (175, 215, 255) if o.get("pur", True) else (200, 170, 140)
    for x0, y0, x1, y1 in ((10, 40, 54, 80), (34, 26, 80, 70), (50, 44, 92, 82), (20, 30, 52, 58)):
        D.ell(x0, y0, x1, y1, c)
    for x0, y0, x1, y1 in ((14, 44, 50, 76), (38, 30, 76, 66), (54, 48, 88, 78), (24, 34, 48, 54)):
        D.ell(x0, y0, x1, y1, c, False)
    for x, y in ((30, 58), (60, 52), (72, 66)):
        D.ell(x - 4, y - 4, x + 4, y + 4, W_, False)


def _big_bang(D, o):
    """Éclat du tout début de l'univers (étoile de lumière sur fond sombre)."""
    import math as _m
    D.ell(4, 4, 96, 96, (30, 20, 60))
    for r, c in ((44, C["orange"]), (32, C["jaune"]), (18, (255, 250, 230))):
        pts = []
        for i in range(24):
            rr = r if i % 2 == 0 else r * 0.55
            a = i * _m.pi / 12
            pts.append((50 + rr * _m.cos(a), 50 + rr * _m.sin(a)))
        D.poly(pts, c, r == 44)


def _phare(D, o):
    """Phare rayé rouge et blanc avec faisceau lumineux."""
    D.poly([(56, 22), (98, 4), (98, 40)], (255, 240, 150), False)
    D.poly([(38, 30), (62, 30), (68, 90), (32, 90)], W_)
    for y0, y1 in ((42, 54), (66, 78)):
        x0a, x1a = 38 - (y0 - 30) * 0.1, 62 + (y0 - 30) * 0.1
        x0b, x1b = 38 - (y1 - 30) * 0.1, 62 + (y1 - 30) * 0.1
        D.poly([(x0a, y0), (x1a, y0), (x1b, y1), (x0b, y1)], C["rouge"], False)
    D.rect(36, 16, 64, 30, C["jaune"], 2)
    D.poly([(34, 16), (66, 16), (50, 6)], C["rouge"])
    D.rect(26, 88, 74, 96, C["gris"], 2)


def _drapeau_chili(D, o):
    """Drapeau du Chili."""
    D.line([(12, 10), (12, 94)], N, 4)
    D.rect(14, 18, 90, 70, W_, 2)
    D.rect(14, 44, 90, 70, (215, 40, 50), 0, False)
    D.rect(14, 18, 40, 44, (30, 70, 170), 0, False)
    D.rect(14, 18, 90, 70, None, 2)
    import math as _m
    pts = []
    for i in range(10):
        r = 9 if i % 2 == 0 else 4
        a = -_m.pi / 2 + i * _m.pi / 5
        pts.append((27 + r * _m.cos(a), 31 + r * _m.sin(a)))
    D.poly(pts, W_, False)


DESSINS.update(quasar=_quasar, trou_noir=_trou_noir, spectre=_spectre, atome=_atome, galaxie_naine=_galaxie_naine,
               nuage_gaz=_nuage_gaz, big_bang=_big_bang, phare=_phare, drapeau_chili=_drapeau_chili)
NOMS = sorted(DESSINS)


# ---------- ajoutés le 2026-12-19 (Un chant de Noël, Dickens, 1843) ----------
def _fantome(D, o):
    """Petit fantôme gentil (drap flottant). couleur = teinte du drap."""
    c = o.get("couleur", (245, 248, 255))
    D.poly([(22, 46), (24, 30), (34, 14), (50, 8), (66, 14), (76, 30), (78, 46), (80, 88), (70, 80), (60, 92),
            (50, 82), (40, 92), (30, 80), (20, 88)], c)
    D.ell(36, 30, 46, 44, N, False); D.ell(54, 30, 64, 44, N, False)
    D.ell(39, 32, 42, 36, W_, False); D.ell(57, 32, 60, 36, W_, False)
    D.ell(45, 50, 55, 58, N, False)


def _sapin(D, o):
    """Sapin de Noël décoré avec une étoile."""
    D.rect(44, 80, 56, 94, C["brun"], 1)
    vert = (50, 150, 80)
    D.poly([(50, 14), (78, 46), (64, 46), (86, 72), (66, 72), (90, 84), (10, 84), (34, 72), (14, 72), (36, 46),
            (22, 46)], vert)
    for x, y, c in [(40, 52, C["rouge"]), (60, 60, C["jaune"]), (34, 76, C["bleu"]), (56, 78, C["rouge"]),
                    (70, 74, C["jaune"]), (48, 38, C["bleu"])]:
        D.ell(x - 4, y - 4, x + 4, y + 4, c)
    pts = []
    for i in range(10):
        r = 11 if i % 2 == 0 else 5
        a = -math.pi / 2 + i * math.pi / 5
        pts.append((50 + r * math.cos(a), 12 + r * math.sin(a)))
    D.poly(pts, C["jaune"])


def _cadeau(D, o):
    """Paquet cadeau avec ruban. couleur = papier."""
    c = o.get("couleur", C["rouge"])
    D.rect(16, 40, 84, 90, c, 3)
    D.rect(12, 30, 88, 44, c, 3)
    D.rect(44, 30, 56, 90, C["jaune"], 0)
    D.rect(16, 40, 84, 90, None, 3); D.rect(12, 30, 88, 44, None, 3)
    D.ell(30, 12, 50, 32, C["jaune"]); D.ell(50, 12, 70, 32, C["jaune"])


def _enfant(D, o):
    """Silhouette neutre d'enfant du 19e siècle avec casquette. couleur = veste."""
    c = o.get("couleur", (120, 100, 80))
    D.poly([(30, 96), (32, 66), (40, 58), (60, 58), (68, 66), (70, 96)], c)
    D.ell(36, 30, 64, 58, (240, 210, 180))
    D.poly([(34, 36), (38, 26), (62, 26), (66, 36)], (80, 80, 90))
    D.rect(30, 33, 72, 38, (80, 80, 90), 1)


def _livre_titre(D, o):
    """Livre fermé vu de face, couverture colorée avec un titre court sur 1 à 3
    lignes (titre="Un chant|de Noël"), houx en bas. couleur = couverture."""
    c = o.get("couleur", (190, 40, 50))
    D.rect(18, 8, 86, 92, c, 4)
    D.rect(18, 8, 28, 92, tuple(max(0, v - 50) for v in c), 2)
    D.rect(34, 16, 80, 84, None, 3)
    lignes = o.get("titre", "Un chant|de Noël").split("|")
    y0 = 40 - (len(lignes) - 1) * 6
    for i, l in enumerate(lignes):
        D.text(57, y0 + i * 13, l, 9 if max(len(x) for x in lignes) > 7 else 11, C["jaune"])
    D.ell(46, 66, 58, 74, (40, 130, 70)); D.ell(56, 66, 68, 74, (40, 130, 70))
    D.ell(54, 70, 60, 76, C["rouge"])
    if o.get("copie"):
        D.text(57, 82, "COPIE", 9, W_)


def _reverbere(D, o):
    """Réverbère à gaz ancien."""
    D.rect(46, 34, 54, 92, (60, 60, 70), 1)
    D.rect(36, 88, 64, 96, (60, 60, 70), 1)
    D.poly([(34, 14), (66, 14), (60, 36), (40, 36)], (255, 225, 120))
    D.poly([(30, 14), (70, 14), (50, 4)], (60, 60, 70))
    D.line([(54, 46), (70, 46)], N, 3)


def _presse(D, o):
    """Presse d'imprimerie ancienne avec une feuille imprimée."""
    D.rect(18, 10, 82, 22, (120, 80, 50), 2)
    D.rect(20, 22, 30, 88, (120, 80, 50), 1); D.rect(70, 22, 80, 88, (120, 80, 50), 1)
    D.rect(46, 22, 54, 44, C["gris"], 1)
    D.rect(30, 44, 70, 56, C["gris"], 2)
    D.line([(50, 30), (90, 22)], N, 4); D.ell(86, 16, 96, 26, C["rouge"])
    D.rect(12, 72, 88, 82, (120, 80, 50), 2)
    D.rect(30, 62, 70, 72, W_, 1)
    for x in (36, 46, 56):
        D.line([(x, 66), (x + 8, 66)], C["gris"], 2)


def _coffre(D, o):
    """Coffre en bois. vide=True : ouvert et vide avec une toile d'araignée ;
    sinon plein de pièces d'or."""
    bois = (150, 95, 55)
    if o.get("vide"):
        D.poly([(14, 22), (86, 22), (80, 46), (20, 46)], (110, 70, 40))
        D.rect(14, 46, 86, 90, bois, 3)
        D.line([(20, 50), (36, 66)], (200, 200, 210), 1.5); D.line([(36, 50), (20, 66)], (200, 200, 210), 1.5)
        D.line([(28, 50), (28, 66)], (200, 200, 210), 1.5)
    else:
        for x, y in [(28, 40), (40, 34), (52, 38), (64, 34), (74, 40), (34, 30), (58, 28), (46, 26)]:
            D.ell(x - 9, y - 6, x + 9, y + 6, C["jaune"])
        D.rect(14, 44, 86, 90, bois, 3)
    D.rect(14, 60, 86, 66, (90, 60, 35), 0)
    D.rect(44, 54, 56, 70, C["jaune"], 2)


def _graphe_baisse(D, o):
    """Petit graphique de ventes qui baisse (barres et flèche rouge)."""
    D.rect(8, 10, 92, 92, W_, 4)
    for i, h in enumerate((60, 46, 32, 18)):
        D.rect(18 + i * 18, 84 - h, 30 + i * 18, 84, C["bleu"], 1)
    D.line([(16, 22), (84, 58)], C["rouge"], 5)
    D.poly([(88, 62), (74, 62), (84, 50)], C["rouge"], False)


def _pellicule(D, o):
    """Bobine de film."""
    D.ell(10, 10, 90, 90, (70, 75, 90))
    for a in range(0, 360, 60):
        x = 50 + 24 * math.cos(math.radians(a)); y = 50 + 24 * math.sin(math.radians(a))
        D.ell(x - 9, y - 9, x + 9, y + 9, (230, 230, 235))
    D.ell(43, 43, 57, 57, (230, 230, 235))


def _maison_noel(D, o):
    """Maison éclairée avec couronne de Noël sur la porte et de la neige."""
    D.rect(16, 44, 84, 92, (200, 90, 70), 2)
    D.poly([(10, 46), (50, 12), (90, 46)], (120, 60, 50))
    D.poly([(10, 46), (50, 12), (90, 46), (82, 46), (50, 20), (18, 46)], W_, False)
    D.rect(24, 54, 40, 70, (255, 220, 110), 1); D.rect(60, 54, 76, 70, (255, 220, 110), 1)
    D.rect(42, 66, 58, 92, (110, 70, 40), 1)
    D.ell(44, 70, 56, 82, (40, 130, 70)); D.ell(47, 73, 53, 79, (110, 70, 40), False)


DESSINS.update(fantome=_fantome, sapin=_sapin, cadeau=_cadeau, enfant=_enfant, livre_titre=_livre_titre,
               reverbere=_reverbere, presse=_presse, coffre=_coffre, graphe_baisse=_graphe_baisse,
               pellicule=_pellicule, maison_noel=_maison_noel)
NOMS = sorted(DESSINS)


# ---------- ajoutés le 2026-12-19 (actu jumelles pandas de Beauval) ----------
def _panda(D, o):
    """Panda géant générique assis (sans foulard, différent de Kuroro).
    bambou=True : tient une tige. petit=True : plus rond (jeune). noeud=couleur : petit noeud sur l'oreille."""
    B = (250, 250, 250); K = (35, 35, 40)
    D.ell(22, 44, 78, 96, B)                       # corps
    D.ell(14, 56, 34, 82, K); D.ell(66, 56, 86, 82, K)   # bras
    D.ell(22, 82, 42, 98, K); D.ell(58, 82, 78, 98, K)   # pieds
    D.ell(36, 62, 64, 90, (240, 240, 240), False)
    hy = 4 if o.get("petit") else 0
    D.ell(18 + hy, 10 + hy, 36, 28 + hy, K); D.ell(64, 10 + hy, 82 - hy, 28 + hy, K)   # oreilles
    D.ell(22, 14, 78, 60, B)                       # tête
    D.ell(32, 30, 46, 46, K); D.ell(54, 30, 68, 46, K)   # taches
    D.ell(37, 34, 43, 40, W_, False); D.ell(59, 34, 65, 40, W_, False)
    D.ell(46, 44, 54, 50, K)
    D.arc((44, 46, 50, 54), 20, 160, K, 2.4); D.arc((50, 46, 56, 54), 20, 160, K, 2.4)
    D.ell(28, 44, 34, 50, (255, 190, 200), False); D.ell(66, 44, 72, 50, (255, 190, 200), False)
    if o.get("noeud"):
        c = o.get("noeud")
        c = C.get(c, c) if isinstance(c, str) else c
        D.poly([(70, 8), (80, 14), (70, 20)], c); D.poly([(90, 8), (80, 14), (90, 20)], c)
        D.ell(77, 11, 83, 17, c)
    if o.get("bambou"):
        D.rect(78, 30, 86, 92, C["vert"], 3)
        D.line([(77, 50), (87, 50)], (50, 110, 50), 3); D.line([(77, 72), (87, 72)], (50, 110, 50), 3)
        D.poly([(86, 34), (98, 22), (88, 40)], C["vert"])
        D.ell(70, 60, 88, 76, K)


def _bebe_panda(D, o):
    """Bébé panda nouveau-né, tout petit, rose avec un léger duvet (comme à la naissance)."""
    R = (250, 190, 195)
    D.ell(20, 40, 80, 78, R)
    D.ell(64, 34, 90, 60, R)
    D.ell(76, 44, 80, 48, N, False)
    D.ell(26, 70, 36, 82, R); D.ell(56, 70, 66, 82, R)
    D.ell(10, 50, 24, 60, R)
    D.ell(82, 30, 88, 38, (235, 160, 170))


def _camion(D, o):
    """Camion de transport à caisse fermée, sans marque."""
    D.rect(6, 30, 66, 78, o.get("couleur") and C.get(o["couleur"], o["couleur"]) or (235, 235, 240), 3)
    D.poly([(66, 44), (84, 44), (94, 60), (94, 78), (66, 78)], C["bleu"])
    D.poly([(70, 48), (82, 48), (89, 60), (70, 60)], C["ciel"])
    D.ell(14, 70, 32, 88, N); D.ell(19, 75, 27, 83, C["gris"], False)
    D.ell(70, 70, 88, 88, N); D.ell(75, 75, 83, 83, C["gris"], False)
    D.ell(42, 70, 58, 86, N); D.ell(46, 74, 54, 82, C["gris"], False)


def _caisse_panda(D, o):
    """Caisse de transport en bois avec trous d'aération et une fenêtre grillagée."""
    D.rect(8, 18, 92, 88, (205, 150, 95), 3)
    for x in (8, 50, 92):
        D.line([(x, 18), (x, 88)], (140, 95, 55), 3)
    D.rect(26, 34, 74, 66, (60, 60, 70), 2)
    for x in (34, 42, 50, 58, 66):
        D.line([(x, 34), (x, 66)], C["gris"], 2)
    for x in (18, 82):
        for y in (28, 78):
            D.ell(x - 3, y - 3, x + 3, y + 3, N, False)
    if o.get("panda"):
        D.ell(36, 40, 64, 64, (250, 250, 250), False)
        D.ell(40, 46, 47, 53, N, False); D.ell(53, 46, 60, 53, N, False)


def _zoo(D, o):
    """Entrée de zoo générique (arche « ZOO », arbres)."""
    D.ell(2, 40, 26, 70, C["vert"]); D.ell(74, 40, 98, 70, C["vert"])
    D.rect(12, 30, 24, 94, (150, 100, 60), 2); D.rect(76, 30, 88, 94, (150, 100, 60), 2)
    D.rect(8, 14, 92, 34, C["orange"], 6)
    D.text(50, 25, "ZOO", 15, W_)
    for x in range(28, 74, 8):
        D.line([(x, 40), (x, 94)], (90, 90, 100), 3)
    D.line([(24, 40), (76, 40)], (90, 90, 100), 4)


def _coeur(D, o):
    """Coeur (couleur), casse=True : coeur fendu."""
    c = o.get("couleur", "rouge"); c = C.get(c, c) if isinstance(c, str) else c
    D.poly([(50, 90), (12, 50), (10, 30), (22, 14), (40, 14), (50, 26), (60, 14), (78, 14), (90, 30), (88, 50)], c)
    if o.get("casse"):
        D.line([(50, 26), (42, 44), (56, 56), (46, 72), (50, 88)], N, 3.5)


def _repas_bambou(D, o):
    """Assiette de fête : bambou, fruits et petite bougie (repas d'adieu)."""
    D.ell(6, 58, 94, 90, W_)
    D.ell(16, 64, 84, 84, (235, 235, 240), False)
    for i, x in enumerate((26, 40, 54)):
        D.rect(x, 26 + i * 4, x + 9, 74, C["vert"], 3)
    D.ell(62, 56, 78, 72, C["rouge"]); D.ell(70, 62, 86, 78, C["orange"])
    D.rect(66, 30, 72, 56, C["jaune"], 1)
    D.poly([(69, 18), (74, 28), (64, 28)], C["orange"])


def _carte_chine(D, o):
    """Contour simplifié de la Chine, point orange (point=(x, y)) ; Chengdu vers (44, 60)."""
    D.poly([(14, 40), (26, 26), (40, 22), (52, 10), (66, 14), (80, 10), (92, 24), (84, 36), (80, 50), (88, 62),
            (76, 78), (60, 88), (46, 84), (34, 78), (24, 66), (10, 56)], (240, 120, 110))
    if o.get("point"):
        x, y = o.get("point")
        D.ell(x - 6, y - 6, x + 6, y + 6, C["orange"])


def _famille_panda(D, o):
    """Deux grands pandas et un petit (famille), silhouettes simples."""
    B = (250, 250, 250); K = (35, 35, 40)
    for cx, s in ((26, 1.0), (74, 1.0), (50, 0.62)):
        cy = 58 if s == 1 else 74
        r = 18 * s
        D.ell(cx - r, cy - r * 0.4, cx + r, cy + r * 1.8 if cy + r * 1.8 < 98 else 98, B)
        D.ell(cx - r * 0.95, cy - r * 1.55, cx - r * 0.35, cy - r * 0.95, K)
        D.ell(cx + r * 0.35, cy - r * 1.55, cx + r * 0.95, cy - r * 0.95, K)
        D.ell(cx - r, cy - r * 1.3, cx + r, cy + r * 0.4, B)
        D.ell(cx - r * 0.55, cy - r * 0.7, cx - r * 0.15, cy - r * 0.2, K, False)
        D.ell(cx + r * 0.15, cy - r * 0.7, cx + r * 0.55, cy - r * 0.2, K, False)
        D.ell(cx - r * 0.12, cy - r * 0.15, cx + r * 0.12, cy + r * 0.08, K, False)


DESSINS.update(panda=_panda, bebe_panda=_bebe_panda, camion=_camion, caisse_panda=_caisse_panda, zoo=_zoo,
               coeur=_coeur, repas_bambou=_repas_bambou, carte_chine=_carte_chine, famille_panda=_famille_panda)
NOMS = sorted(DESSINS)


# ---------- ajoutés le 2026-12-20 (EBR-I, première électricité nucléaire, 1951) ----------
def _batiment_brique(D, o):
    """Petit bâtiment en briques (années 1950), toit plat. eclaire=True : fenêtres jaunes allumées."""
    br = (190, 90, 60)
    D.rect(8, 34, 92, 90, br, 2)
    for y in range(42, 90, 8):
        D.line([(10, y), (90, y)], (150, 65, 45), 1.4)
    D.rect(4, 28, 96, 36, (120, 120, 130), 1)
    D.rect(66, 10, 76, 30, (150, 70, 50), 1)
    fen = C["jaune"] if o.get("eclaire") else (120, 160, 200)
    for x in (16, 36, 76):
        D.rect(x, 46, x + 12, 60, fen, 1)
    D.rect(52, 62, 66, 90, (110, 80, 60), 1)
    if o.get("eclaire"):
        for x in (22, 42, 82):
            D.line([(x, 40), (x, 34)], C["jaune"], 2)


def _reacteur(D, o):
    """Réacteur expérimental générique : grande cuve grise, cœur jaune-orange visible, tuyaux."""
    D.rect(26, 14, 74, 90, (150, 160, 175), 10)
    D.rect(20, 8, 80, 20, (120, 130, 145), 4)
    D.ell(36, 38, 64, 66, C["orange"])
    D.ell(42, 44, 58, 60, C["jaune"], False)
    D.rect(4, 70, 26, 78, (110, 120, 135), 2); D.rect(74, 30, 96, 38, (110, 120, 135), 2)
    for y in (26, 80):
        D.line([(30, y), (70, y)], (100, 105, 120), 2)


def _ampoules(D, o):
    """Fil détendu avec 4 ampoules. allumees=True : jaunes avec rayons."""
    n = o.get("n", 4)
    on = o.get("allumees", True)
    D.line([(4, 22), (30, 30), (50, 32), (70, 30), (96, 22)], N, 2.4)
    xs = [12 + i * 76 / max(1, n - 1) for i in range(n)]
    for x in xs:
        y0 = 22 + 10 * math.sin(math.pi * (x - 4) / 92)
        D.line([(x, y0), (x, 44)], N, 2)
        D.rect(x - 4, 42, x + 4, 50, C["gris"], 1)
        if on:
            for a in range(0, 360, 45):
                r0, r1 = 14, 20
                ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
                D.line([(x + r0 * ca, 60 + r0 * sa), (x + r1 * ca, 60 + r1 * sa)], C["orange"], 2.2)
            D.ell(x - 9, 48, x + 9, 70, C["jaune"])
        else:
            D.ell(x - 9, 48, x + 9, 70, (225, 228, 235))


def _interrupteur(D, o):
    """Grand interrupteur à levier sur un panneau. on=True : levier en haut, voyant vert."""
    D.rect(18, 8, 82, 92, (90, 100, 115), 6)
    D.rect(30, 30, 70, 76, (60, 65, 75), 4)
    on = o.get("on", True)
    D.ell(42, 48, 58, 64, C["gris"])
    if on:
        D.line([(50, 56), (50, 20)], N, 9); D.line([(50, 56), (50, 22)], C["rouge"], 6)
        D.ell(44, 12, 56, 24, C["rouge"])
    else:
        D.line([(50, 56), (50, 90)], N, 9); D.line([(50, 56), (50, 88)], C["rouge"], 6)
        D.ell(44, 84, 56, 96, C["rouge"])
    D.ell(62, 14, 74, 26, C["vert"] if on else (80, 60, 60))


def _noyau(D, o):
    """Noyau d'atome (boules) ; casse=True : deux morceaux qui s'écartent, petits neutrons et chaleur."""
    import random as _r
    g = _r.Random(3)

    def boule(cx, cy, r):
        for _ in range(int(r * 0.9)):
            a = g.uniform(0, 2 * math.pi); d = g.uniform(0, r - 6)
            x, y = cx + d * math.cos(a), cy + d * math.sin(a)
            D.ell(x - 6, y - 6, x + 6, y + 6, C["rouge"] if g.random() < 0.5 else C["bleu"], True, max(1, int(1.2 * D.k)))

    if not o.get("casse"):
        boule(50, 50, 34)
    else:
        boule(26, 50, 22); boule(74, 50, 22)
        for x, y in ((50, 16), (50, 84), (54, 50)):
            D.ell(x - 4, y - 4, x + 4, y + 4, C["gris"])
        for x0 in (8, 92):
            D.arc((x0 - 8, 8, x0 + 8, 24), 0, 360, C["orange"], 2)
        D.poly([(46, 30), (40, 44), (48, 44), (42, 58), (58, 40), (50, 40), (54, 30)], C["jaune"])


def _generateur(D, o):
    """Machine qui fait du courant : turbine (hélice) dans un carter, câble et éclair."""
    D.rect(8, 30, 66, 80, (120, 130, 150), 8)
    D.ell(16, 34, 58, 76, (200, 205, 215))
    for a in range(0, 360, 60):
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        D.poly([(37, 55), (37 + 18 * ca - 6 * sa, 55 + 18 * sa + 6 * ca), (37 + 18 * ca + 6 * sa, 55 + 18 * sa - 6 * ca)], C["bleu"])
    D.ell(32, 50, 42, 60, N)
    D.line([(66, 56), (80, 56)], N, 4)
    D.poly([(84, 30), (72, 58), (82, 58), (76, 84), (96, 50), (86, 50), (92, 30)], C["jaune"])


def _centrale(D, o):
    """Centrale nucléaire générique : tour de refroidissement avec vapeur blanche et bâtiment à dôme."""
    D.ell(6, 2, 40, 22, (245, 245, 250)); D.ell(20, 0, 54, 18, (245, 245, 250))
    D.poly([(14, 22), (44, 22), (40, 50), (48, 90), (10, 90), (18, 50)], (200, 205, 215))
    D.line([(16, 70), (44, 70)], (170, 175, 185), 2)
    D.rect(54, 56, 96, 90, (170, 180, 195), 2)
    D.ell(58, 38, 92, 72, (225, 230, 240))
    D.rect(54, 66, 96, 90, (170, 180, 195), 2)
    D.line([(4, 92), (98, 92)], N, 3)


def _mur_craie(D, o):
    """Mur clair avec des signatures à la craie (gribouillis illisibles, pas de vrais noms).
    patte=True ajoute une empreinte de patte noire."""
    D.rect(4, 8, 96, 92, (95, 110, 100), 3)
    import random as _r
    g = _r.Random(11)
    for i in range(7):
        y = 20 + i * 10
        x = g.uniform(10, 40)
        pts = []
        for k in range(10):
            pts.append((x + k * g.uniform(3, 5), y + g.uniform(-3, 3)))
        D.line(pts, (245, 245, 240), 1.8)
    if o.get("patte"):
        D.ell(58, 48, 86, 78, N, False)
        for x, y in ((56, 42), (66, 34), (78, 34), (88, 42)):
            D.ell(x - 5, y - 5, x + 5, y + 5, N, False)


def _craie(D, o):
    """Bâton de craie blanche avec une trace."""
    D.poly([(20, 70), (70, 20), (84, 34), (34, 84)], (250, 250, 245))
    D.poly([(70, 20), (78, 12), (92, 26), (84, 34)], (225, 225, 220))
    D.line([(8, 92), (30, 88), (50, 92), (70, 88)], (200, 200, 195), 3)


def _combustible(D, o):
    """Barre de combustible : tube métallique avec pastilles orange visibles."""
    D.rect(36, 6, 64, 94, (180, 185, 195), 6)
    for y in range(14, 88, 12):
        D.rect(40, y, 60, y + 10, C["orange"], 2)


def _equipe(D, o):
    """Trois savants en blouse blanche (silhouettes neutres, années 1950)."""
    for cx, cy, s in ((24, 46, 0.62), (76, 46, 0.62), (50, 40, 0.7)):
        D.ell(cx - 14 * s / 0.7, cy - 30 * s / 0.7, cx + 14 * s / 0.7, cy - 2 * s / 0.7, C["gris"])
        D.poly([(cx - 26 * s / 0.7, 96), (cx - 22 * s / 0.7, cy + 8), (cx + 22 * s / 0.7, cy + 8), (cx + 26 * s / 0.7, 96)], W_)
        D.line([(cx, cy + 8), (cx, 96)], C["gris"], 1.6)


def _patte(D, o):
    """Empreinte de patte de panda (noire)."""
    D.ell(26, 42, 74, 90, (35, 35, 40), False)
    for x, y in ((20, 32), (38, 16), (62, 16), (80, 32)):
        D.ell(x - 9, y - 9, x + 9, y + 9, (35, 35, 40), False)


def _camembert(D, o):
    """Camembert : part pct (0..100) en orange, reste en gris."""
    p = o.get("pct", 68)
    D.ell(6, 6, 94, 94, (210, 214, 222))
    D.d.pieslice(D.p(6, 6, 94, 94), -90, -90 + 360 * p / 100, fill=C["orange"], outline=N, width=D.lw)
    D.ell(6, 6, 94, 94, None)


DESSINS.update(batiment_brique=_batiment_brique, reacteur=_reacteur, ampoules=_ampoules, interrupteur=_interrupteur,
               noyau=_noyau, generateur=_generateur, centrale=_centrale, mur_craie=_mur_craie, craie=_craie,
               combustible=_combustible, equipe=_equipe, patte=_patte, camembert=_camembert)
NOMS = sorted(DESSINS)


# ---------- ajoutés le 2026-12-20 (actu fourmis légionnaires qui soignent leurs blessées) ----------
FOURMI = (150, 72, 38)


def _fourmi_corps(D, dx=0, dy=0, s=1.0, c=FOURMI, blessee=False, replie=False, soldat=False, leche=False):
    """Fourmi de profil tournée vers la droite, dans la boîte (dx, dy) à l'échelle s."""
    P = lambda x, y: (dx + x * s, dy + y * s)
    f = tuple(max(0, v - 40) for v in c)
    w = 3.0 * s
    # pattes (3 paires vues de profil)
    for x0, x1 in ((44, 34), (52, 54), (58, 72)):
        D.line([P(x0, 54), P((x0 + x1) / 2, 64), P(x1, 76)], N, w)
    if replie:   # abdomen replié sous le corps (signal d'alerte)
        D.ell(*P(26, 50), *P(52, 78), c)
    else:
        D.ell(*P(6, 36), *P(44, 64), c)
        D.arc((*P(14, 40), *P(36, 60)), 200, 260, (255, 255, 255, 130), 2 * s)
    D.ell(*P(40, 42), *P(48, 52), c)          # pétiole
    D.ell(*P(46, 38), *P(64, 58), c)          # thorax
    D.ell(*P(62, 30), *P(86, 54), c)          # tête
    D.ell(*P(76, 36), *P(80, 40), N, False)   # oeil
    D.line([P(70, 32), P(74, 16), P(86, 10)], N, w * 0.8)  # antenne
    D.line([P(76, 32), P(84, 20), P(96, 18)], N, w * 0.8)
    if soldat:
        D.line([P(84, 46), P(96, 42), P(98, 52), P(92, 56)], N, w * 1.3)
    else:
        D.line([P(84, 48), P(94, 50), P(92, 56)], N, w)
    if replie:   # mâchoires grandes ouvertes
        D.line([P(84, 40), P(96, 30)], N, w); D.line([P(84, 50), P(97, 60)], N, w)
    if blessee:
        bx, by = (30, 58) if replie else (14, 42)
        D.ell(*P(bx, by), *P(bx + 14, by + 12), (220, 40, 50), False)
        D.line([P(bx + 2, by + 2), P(bx + 12, by + 10)], (255, 235, 235), 1.6 * s)
    if leche:
        D.line([P(92, 52), P(99, 56)], (240, 120, 150), 2.4 * s)


def _fourmi(D, o):
    """Fourmi légionnaire originale de profil (brun-rouge). blessee=True : plaie
    rouge sur l'abdomen. replie=True : abdomen replié dessous, mâchoires ouvertes
    (signal). soldat=True : grandes mâchoires en crochet. couleur : teinte."""
    _fourmi_corps(D, 0, 10, 1.0, o.get("couleur", FOURMI), o.get("blessee"), o.get("replie"), o.get("soldat"))


def _soin(D, o):
    """Deux fourmis : la blessée (plaie rouge) et une petite soigneuse qui lèche
    la plaie, petit coeur au-dessus."""
    _fourmi_corps(D, 34, 34, 0.66, FOURMI, blessee=True)
    _fourmi_corps(D, 6, 48, 0.42, (185, 105, 60), leche=True)
    D.poly([(40, 22), (44, 16), (50, 18), (50, 24), (40, 34), (30, 24), (30, 18), (36, 16)], (235, 72, 110))


def _colonne(D, o):
    """Colonne de fourmis en marche sur une branche (raid)."""
    D.line([(2, 80), (98, 70)], (120, 85, 55), 8)
    for i, x in enumerate((-6, 16, 38, 60)):
        _fourmi_corps(D, x, 30 + i * -2.5, 0.36 + 0.0 * i, FOURMI, soldat=(i == 2))
    for i, x in enumerate((4, 28, 50, 72)):
        _fourmi_corps(D, x, 52 - i * 2.5, 0.3, (175, 95, 50))


def _colonie(D, o):
    """Grosse masse ronde de fourmis (bivouac, nid vivant fait de leurs corps)."""
    import random as _r
    g = _r.Random(o.get("graine", 3))
    D.ell(8, 14, 92, 94, (120, 60, 30))
    for _ in range(70):
        x, y = g.uniform(16, 82), g.uniform(22, 86)
        if (x - 50) ** 2 / 40 ** 2 + (y - 54) ** 2 / 38 ** 2 < 1:
            D.ell(x - 4, y - 2.4, x + 4, y + 2.4, (180, 95, 50), False)
            D.ell(x + 3, y - 1.6, x + 6, y + 1.6, (60, 30, 15), False)
    D.ell(8, 14, 92, 94, None)


def _microbe(D, o):
    """Microbe vert générique avec petits poils, yeux méchants."""
    c = o.get("couleur", (120, 200, 90))
    for a in range(0, 360, 30):
        r = math.radians(a)
        D.line([(50 + 30 * math.cos(r), 50 + 30 * math.sin(r)), (50 + 42 * math.cos(r), 50 + 42 * math.sin(r))], N, 3)
    D.ell(18, 18, 82, 82, c)
    D.ell(32, 36, 44, 48, W_); D.ell(56, 36, 68, 48, W_)
    D.ell(36, 40, 42, 46, N, False); D.ell(60, 40, 66, 46, N, False)
    D.line([(30, 32), (44, 38)], N, 3); D.line([(70, 32), (56, 38)], N, 3)
    D.arc((36, 54, 64, 72), 200, 340, N, 3)
    if o.get("barre"):
        D.line([(10, 10), (90, 90)], C["rouge"], 8); D.line([(90, 10), (10, 90)], C["rouge"], 8)


def _goutte_soin(D, o):
    """Gouttelette de produit qui tue les microbes, avec une croix de soin."""
    D.poly([(50, 6), (74, 46), (78, 62), (70, 80), (50, 90), (30, 80), (22, 62), (26, 46)], (120, 200, 240))
    D.rect(42, 50, 58, 78, W_, 2, False); D.rect(36, 56, 64, 72, W_, 2, False)
    D.rect(44, 52, 56, 76, C["rouge"], 1, False); D.rect(38, 58, 62, 70, C["rouge"], 1, False)


def _jungle(D, o):
    """Forêt tropicale : grands arbres ronds, palmier, lianes, fleur."""
    D.rect(4, 70, 96, 96, (70, 140, 70), 4)
    for x, y, r, c in ((22, 34, 20, (40, 130, 70)), (74, 30, 22, (30, 115, 60)), (50, 22, 18, (60, 160, 80))):
        D.rect(x - 4, y + 10, x + 4, 84, (120, 80, 50), 2)
        D.ell(x - r, y - r, x + r, y + r, c)
    D.line([(36, 38), (40, 60), (34, 74)], (40, 110, 50), 2.6); D.line([(62, 40), (60, 58)], (40, 110, 50), 2.6)
    for x in (12, 86):
        D.poly([(x - 8, 84), (x, 66), (x + 8, 84)], (90, 185, 95))
    D.ell(44, 74, 54, 84, C["rose"]); D.ell(47, 77, 51, 81, C["jaune"], False)


def _drapeau_costa_rica(D, o):
    """Drapeau rayé bleu, blanc, rouge, blanc, bleu (sans armoiries)."""
    D.line([(12, 10), (12, 94)], N, 4)
    bandes = [((0, 40, 140), 0, 1), (W_, 1, 2), ((215, 30, 50), 2, 4), (W_, 4, 5), ((0, 40, 140), 5, 6)]
    for col, a, b in bandes:
        D.rect(14, 14 + a * 8.5, 90, 14 + b * 8.5, col, 0, False)
    D.rect(14, 14, 90, 65, None, 2)


def _carte_costa_rica(D, o):
    """Amérique centrale simplifiée, le Costa Rica en orange avec un point."""
    D.rect(4, 4, 96, 96, (170, 215, 245), 6)
    D.poly([(4, 10), (40, 18), (46, 34), (34, 40), (22, 34), (4, 30)], (200, 220, 170))   # Mexique
    D.poly([(34, 40), (46, 34), (56, 44), (62, 54), (54, 58), (44, 52)], (200, 220, 170))  # Am. centrale
    D.poly([(54, 58), (62, 54), (70, 62), (66, 70), (58, 66)], C["orange"])                # Costa Rica
    D.poly([(66, 70), (70, 62), (84, 66), (90, 74), (80, 78)], (200, 220, 170))             # Panama
    D.poly([(80, 78), (90, 74), (96, 80), (96, 96), (78, 96)], (200, 220, 170))             # Am. du Sud
    D.ell(60, 58, 66, 64, C["rouge"])


def _sablier_12h(D, o):
    """Horloge avec deux tours de cadran (12 heures) et un petit soleil/lune."""
    D.ell(10, 10, 90, 90, W_)
    for a in range(0, 360, 30):
        r = math.radians(a)
        D.line([(50 + 34 * math.cos(r), 50 + 34 * math.sin(r)), (50 + 38 * math.cos(r), 50 + 38 * math.sin(r))], N, 2.6)
    D.d.pieslice(D.p(18, 18, 82, 82), -90, 270, fill=(255, 200, 120, 160))
    D.line([(50, 50), (50, 22)], N, 4); D.line([(50, 50), (68, 50)], N, 4)
    D.ell(46, 46, 54, 54, N, False)


def _graphe_croissance(D, o):
    """Deux barres de croissance : avec soins (grande, verte) et sans soins
    (32 % plus basse, grise), sur la même base."""
    D.line([(10, 90), (92, 90)], N, 3)
    D.rect(18, 20, 44, 90, C["vert"], 2)
    D.rect(56, 20 + 70 * 0.32, 82, 90, C["gris"], 2)


DESSINS.update(fourmi=_fourmi, soin=_soin, colonne=_colonne, colonie=_colonie, microbe=_microbe,
               goutte_soin=_goutte_soin, jungle=_jungle, drapeau_costa_rica=_drapeau_costa_rica,
               carte_costa_rica=_carte_costa_rica, horloge_12h=_sablier_12h, graphe_croissance=_graphe_croissance)
NOMS = sorted(DESSINS)


# ---------- ajoutés le 21/12 (premier match de basket, 1891) ----------
OSIER = (205, 150, 85)


def _ballon_rond(D, cx, cy, r):
    """Ballon de basket orange avec ses lignes noires (dessin générique)."""
    D.ell(cx - r, cy - r, cx + r, cy + r, (240, 120, 40))
    D.line([(cx - r, cy), (cx + r, cy)], N, 2.6)
    D.line([(cx, cy - r), (cx, cy + r)], N, 2.6)
    D.arc((cx - r * 1.5, cy - r * 0.95, cx - r * 0.35, cy + r * 0.95), -55, 55, N, 2.6)
    D.arc((cx + r * 0.35, cy - r * 0.95, cx + r * 1.5, cy + r * 0.95), 125, 235, N, 2.6)


def _ballon_basket(D, o):
    """Ballon de basket orange moderne."""
    _ballon_rond(D, 50, 50, 40)


def _ballon_foot(D, o):
    """Ballon de foot ancien en cuir brun, panneaux et lacet."""
    D.ell(10, 10, 90, 90, (175, 115, 60))
    D.arc((10, 30, 90, 110), 200, 340, (110, 70, 35), 2.6)
    D.arc((10, -10, 90, 70), 20, 160, (110, 70, 35), 2.6)
    D.line([(50, 12), (50, 88)], (110, 70, 35), 2.6)
    for y in (36, 44, 52, 60):
        D.line([(44, y), (56, y + 4)], (240, 225, 190), 2.2)
        D.line([(56, y), (44, y + 4)], (240, 225, 190), 2.2)
    D.ell(10, 10, 90, 90, None)


def _peche(D, o):
    """Une pêche (fruit) avec sa feuille."""
    D.ell(16, 24, 84, 90, (255, 170, 110))
    D.d.pieslice(D.p(16, 24, 84, 90), 200, 320, fill=(240, 110, 90))
    D.arc((40, 26, 70, 90), 100, 200, (220, 100, 80), 2.6)
    D.ell(16, 24, 84, 90, None)
    D.line([(50, 26), (52, 12)], (120, 80, 50), 4)
    D.poly([(52, 16), (74, 6), (80, 16), (62, 24)], C["vert"])


def _panier_peche(D, o):
    """Panier à pêches en osier (fond fermé). ballon=True : un ballon dedans.
    bambou=True : des tiges de bambou dedans. peches=True : des pêches."""
    if o.get("ballon"):
        _ballon_rond(D, 50, 36, 22)
    if o.get("bambou"):
        for x, a in ((36, -6), (50, 0), (64, 6)):
            D.rect(x - 4 + a, 4, x + 4 + a, 50, (122, 190, 80), 2)
            D.line([(x - 4 + a, 20), (x + 4 + a, 20)], N, 2)
    if o.get("peches"):
        for x in (34, 52, 68):
            D.ell(x - 12, 30, x + 12, 54, (255, 160, 100))
    D.poly([(12, 40), (88, 40), (78, 92), (22, 92)], OSIER)
    for i in range(1, 6):
        y = 40 + i * 9
        D.line([(12 + i * 1.8, y), (88 - i * 1.8, y)], (150, 100, 50), 2)
    for x in (26, 38, 50, 62, 74):
        D.line([(x, 41), (x + (50 - x) * 0.2, 91)], (150, 100, 50), 2)
    D.rect(8, 34, 92, 44, (225, 175, 110), 3)
    D.poly([(12, 40), (88, 40), (78, 92), (22, 92)], None)


def _panier_moderne(D, o):
    """Panier de basket moderne : planche, cercle orange, filet ouvert."""
    D.rect(14, 6, 86, 50, W_, 3)
    D.rect(36, 22, 64, 44, None, 1)
    D.rect(30, 46, 70, 52, (240, 110, 40), 2)
    for i in range(5):
        x = 32 + i * 9
        D.line([(x, 52), (38 + i * 6, 88)], (120, 120, 130), 2)
    for y, a, b in ((64, 34, 66), (76, 37, 63), (88, 38, 62)):
        D.line([(a, y), (b, y)], (120, 120, 130), 2)
    D.rect(46, 4, 54, 8, C["gris"], 1, False)


def _gymnase(D, o):
    """Gymnase de 1891 vu de face : parquet, balcon avec garde-corps, un panier
    à pêches cloué au balcon de chaque côté, fenêtres hautes."""
    D.rect(2, 4, 98, 96, (235, 215, 185), 3)
    for x in (16, 42, 58, 84):
        D.rect(x - 7, 8, x + 7, 26, (170, 210, 240), 2)
    D.rect(2, 36, 98, 44, (150, 95, 55), 1)
    for x in range(6, 98, 8):
        D.line([(x, 28), (x, 36)], (120, 75, 40), 2)
    D.line([(2, 28), (98, 28)], (120, 75, 40), 2.4)
    D.rect(2, 76, 98, 96, (215, 165, 105), 2)
    for x in range(10, 98, 12):
        D.line([(x, 76), (x - 4, 96)], (180, 130, 80), 1.4)
    for cx in (14, 86):
        D.poly([(cx - 9, 44), (cx + 9, 44), (cx + 7, 58), (cx - 7, 58)], OSIER)
        D.line([(cx - 8, 50), (cx + 8, 50)], (150, 100, 50), 1.6)
    if o.get("ballon", True):
        _ballon_rond(D, 50, 62, 6)


def _equipe9(D, o):
    """Neuf petits joueurs neutres (3 rangs de 3) avec maillot de couleur."""
    c = o.get("couleur", C["rouge"])
    for i in range(3):
        for j in range(3):
            x, y = 20 + j * 30, 10 + i * 30
            D.ell(x - 6, y, x + 6, y + 12, (235, 205, 175))
            D.poly([(x - 10, y + 26), (x - 8, y + 13), (x + 8, y + 13), (x + 10, y + 26)], c)


def _marteau(D, o):
    """Marteau et clou."""
    D.poly([(30, 88), (40, 92), (66, 34), (56, 30)], (170, 115, 70))
    D.poly([(40, 20), (82, 38), (76, 50), (34, 32)], C["gris"])
    D.rect(14, 54, 20, 86, C["gris"], 1)
    D.rect(8, 50, 26, 56, C["gris"], 1)


def _regle_v(D, o):
    """Grande règle verticale graduée avec une flèche double « 3 m »."""
    D.rect(36, 4, 64, 96, (255, 220, 90), 3)
    for i in range(1, 12):
        y = 4 + i * 92 / 12
        D.line([(36, y), (46 if i % 4 else 54, y)], N, 2)


def _joueur(D, o):
    """Joueur neutre vers 1890 (maillot long, pantalon), bras levés."""
    c = o.get("couleur", C["bleu"])
    D.line([(40, 44), (28, 14)], (235, 205, 175), 5); D.line([(60, 44), (72, 14)], (235, 205, 175), 5)
    D.ell(38, 14, 62, 38, (235, 205, 175))
    D.poly([(34, 40), (66, 40), (64, 70), (36, 70)], c)
    D.rect(36, 70, 48, 96, (80, 80, 90), 2); D.rect(52, 70, 64, 96, (80, 80, 90), 2)


def _balcon_recup(D, o):
    """Un homme sur le balcon se penche pour récupérer le ballon dans le panier."""
    D.rect(2, 40, 98, 52, (150, 95, 55), 2)
    for x in range(8, 98, 10):
        D.line([(x, 20), (x, 40)], (120, 75, 40), 2)
    D.line([(2, 20), (98, 20)], (120, 75, 40), 3)
    D.poly([(30, 52), (56, 52), (54, 92), (32, 92)], OSIER)
    for y in (62, 72, 82):
        D.line([(31, y), (55, y)], (150, 100, 50), 2)
    _ballon_rond(D, 43, 50, 11)
    D.ell(66, 4, 84, 22, (235, 205, 175))
    D.poly([(62, 22), (88, 22), (90, 40), (60, 40)], (90, 100, 130))
    D.line([(64, 28), (50, 46)], (235, 205, 175), 5)


def _flambeau(D, o):
    """Flambeau générique (flamme sur une poignée), sans logo."""
    D.poly([(40, 44), (60, 44), (54, 94), (46, 94)], C["gris"])
    D.rect(36, 38, 64, 46, (200, 170, 60), 2)
    D.poly([(50, 4), (66, 26), (62, 38), (38, 38), (34, 26)], C["orange"])
    D.poly([(50, 16), (58, 30), (54, 36), (46, 36), (42, 30)], C["jaune"], False)


DESSINS.update(ballon_basket=_ballon_basket, ballon_foot=_ballon_foot, peche=_peche, panier_peche=_panier_peche,
               panier_moderne=_panier_moderne, gymnase=_gymnase, equipe9=_equipe9, marteau=_marteau,
               regle_v=_regle_v, joueur=_joueur, balcon_recup=_balcon_recup, flambeau=_flambeau)
NOMS = sorted(DESSINS)


# ---------- ajoutés le 2026-12-21 (actu solstice d'hiver) ----------
def _globe_penche(D, x, y, r, angle=23.4, nuit="gauche", axe=True):
    """Petite Terre penchée centrée (x, y), rayon r : océan, continents simples,
    moitié nuit assombrie, axe incliné de `angle` degrés avec pôle Nord en haut."""
    a = math.radians(angle)
    D.ell(x - r, y - r, x + r, y + r, (40, 110, 215))
    ux, uy = math.sin(a), -math.cos(a)  # direction du pôle Nord
    # continents : deux taches qui suivent l'inclinaison
    for (cx, cy, rr) in ((-0.25, -0.35, 0.32), (0.3, 0.25, 0.28), (-0.1, 0.45, 0.2)):
        px = x + r * (cx * math.cos(a) - cy * math.sin(a)); py = y + r * (cx * math.sin(a) + cy * math.cos(a))
        D.ell(px - r * rr, py - r * rr * 0.8, px + r * rr, py + r * rr * 0.8, (110, 180, 85), False)
    # calotte nord
    D.ell(x + ux * r * 0.78 - r * 0.28, y + uy * r * 0.78 - r * 0.2, x + ux * r * 0.78 + r * 0.28,
          y + uy * r * 0.78 + r * 0.2, (250, 252, 255), False)
    if nuit:
        ov = Image.new("RGBA", D.im.size, (0, 0, 0, 0)); dd = ImageDraw.Draw(ov)
        box = D.p(x - r, y - r, x + r, y + r)
        if nuit == "gauche":
            dd.pieslice(box, 90, 270, fill=(10, 15, 50, 150))
        else:
            dd.pieslice(box, 270, 450, fill=(10, 15, 50, 150))
        D.im.alpha_composite(ov)
    # équateur
    D.line([(x - r * math.cos(a), y - r * math.sin(a)), (x + r * math.cos(a), y + r * math.sin(a))],
           (255, 220, 120), 1.6)
    D.ell(x - r, y - r, x + r, y + r, None)
    if axe:
        D.line([(x - ux * r * 1.35, y - uy * r * 1.35), (x + ux * r * 1.35, y + uy * r * 1.35)], N, 2.6)
        D.ell(x + ux * r * 1.35 - 1.8, y + uy * r * 1.35 - 1.8, x + ux * r * 1.35 + 1.8, y + uy * r * 1.35 + 1.8,
              C["rouge"], False)


def _terre_penchee(D, o):
    """Grande Terre penchée (axe incliné d'environ 23,4°), verticale en pointillés,
    arc de l'angle en orange. soleil=True ajoute des rayons venant de gauche et
    la moitié droite dans la nuit : le pôle Nord (penché à droite) est loin du Soleil, c'est décembre."""
    soleil = o.get("soleil", False)
    _globe_penche(D, 50, 54, 32, 23.4, "droite" if soleil else None, True)
    for yy in range(8, 96, 7):
        D.line([(50, yy), (50, yy + 3.5)], (90, 90, 100), 1.6)
    D.arc((38, 6, 62, 30), 270, 293, C["orange"], 3.5)
    D.text(50, 6, "N", 9, C["rouge"])
    if soleil:
        for yy in (30, 44, 58, 72):
            D.line([(2, yy), (12, yy)], C["jaune"], 3)
            D.poly([(14, yy), (10, yy - 2.5), (10, yy + 2.5)], C["jaune"], False)


def _orbite_saisons(D, o):
    """Soleil au centre, orbite vue de biais, Terre penchée à gauche (décembre :
    pôle Nord tourné loin du Soleil) et à droite (juin). Le même axe garde sa direction."""
    D.rect(2, 2, 98, 98, (20, 24, 52), 8)
    D.d.ellipse(D.p(10, 34, 90, 70), outline=(140, 170, 230), width=max(1, int(1.6 * D.k)))
    for i in range(8):
        a = math.radians(45 * i)
        D.line([(50 + 10 * math.cos(a), 52 + 10 * math.sin(a)), (50 + 15 * math.cos(a), 52 + 15 * math.sin(a))],
               C["orange"], 2.6)
    D.ell(41, 43, 59, 61, C["jaune"])
    quoi = o.get("quoi", "les_deux")
    if quoi in ("les_deux", "dec"):
        _globe_penche(D, 14, 52, 9, -23.4, "gauche", True)
    if quoi in ("les_deux", "juin"):
        _globe_penche(D, 86, 52, 9, -23.4, "droite", True)


def _soleil_bas(D, o):
    """Paysage : horizon, chemin du Soleil dans le ciel. hiver=True : arc bas
    (Soleil bas, jour court). ete=True ajoute l'arc haut de l'été en pointillés."""
    D.rect(2, 2, 98, 98, (150, 205, 245), 8)
    if o.get("ete", True):
        for i in range(0, 180, 12):
            D.arc((8, 14, 92, 134), 180 + i, 186 + i, (255, 255, 255), 2.4)
    D.arc((26, 46, 74, 110), 180, 360, C["orange"], 3.2)
    D.ell(44, 40, 56, 52, C["jaune"])
    D.poly([(2, 76), (30, 70), (60, 74), (98, 68), (98, 98), (2, 98)], (110, 170, 90))
    D.rect(2, 76, 98, 98, (110, 170, 90), 6, False)
    D.line([(2, 77), (98, 77)], N, 2.4)


def _horizon_soleil(D, o):
    """Soleil à moitié sur l'horizon. sens='lever' (flèche vers le haut, ciel
    orangé) ou 'coucher' (flèche vers le bas, ciel violet)."""
    lever = o.get("sens", "lever") == "lever"
    D.rect(2, 2, 98, 98, (255, 190, 130) if lever else (150, 110, 190), 8)
    for i in range(8):
        a = math.radians(180 + 22.5 * i + 11)
        D.line([(50 + 26 * math.cos(a), 66 + 26 * math.sin(a)), (50 + 38 * math.cos(a), 66 + 38 * math.sin(a))],
               C["jaune"], 4)
    D.d.pieslice(D.p(30, 46, 70, 86), 180, 360, fill=C["jaune"], outline=N, width=D.lw)
    D.rect(2, 66, 98, 98, (70, 120, 80) if lever else (60, 70, 110), 6)
    D.line([(2, 66), (98, 66)], N, 3)
    if lever:
        D.line([(84, 40), (84, 16)], N, 5); D.poly([(76, 22), (84, 10), (92, 22)], C["orange"])
    else:
        D.line([(84, 12), (84, 36)], N, 5); D.poly([(76, 30), (84, 42), (92, 30)], C["orange"])


def _nuit_lune(D, o):
    """Ciel de nuit : grande Lune en croissant, étoiles, toits d'une ville endormie."""
    import random as _r
    g = _r.Random(3)
    D.rect(2, 2, 98, 98, (18, 22, 60), 8)
    for _ in range(40):
        x, y = g.uniform(6, 94), g.uniform(6, 60)
        s = g.choice((0.7, 1.0, 1.4)); D.ell(x - s, y - s, x + s, y + s, W_, False)
    D.ell(54, 12, 84, 42, (245, 238, 200), False)
    D.ell(46, 8, 76, 38, (18, 22, 60), False)
    for x0, x1, h in ((2, 22, 70), (20, 40, 62), (38, 60, 74), (58, 78, 66), (76, 98, 72)):
        D.rect(x0, h, x1, 98, (40, 45, 80), 2, False)
        D.rect(x0 + 6, h + 8, x0 + 10, h + 13, (255, 220, 120), 1, False)


def _plage(D, o):
    """Été en plein décembre : sable, mer, parasol, Soleil haut."""
    D.rect(2, 2, 98, 98, (130, 205, 250), 8)
    D.ell(64, 8, 86, 30, C["jaune"])
    D.rect(2, 52, 98, 70, (50, 140, 220), 2, False)
    D.poly([(2, 66), (98, 60), (98, 98), (2, 98)], (245, 215, 140))
    D.line([(32, 36), (40, 90)], N, 3)
    D.d.pieslice(D.p(10, 22, 56, 56), 180, 360, fill=C["rouge"], outline=N, width=D.lw)
    D.d.pieslice(D.p(22, 22, 44, 56), 180, 360, fill=W_, outline=N, width=D.lw)


def _distance_soleil(D, o):
    """Soleil à gauche, petite Terre à droite, flèche double entre les deux."""
    D.rect(2, 2, 98, 98, (20, 24, 52), 8)
    D.ell(8, 30, 44, 66, C["jaune"])
    D.ell(78, 42, 92, 56, (40, 110, 215))
    D.line([(50, 49), (72, 49)], C["orange"], 3.5)
    D.poly([(48, 49), (54, 44), (54, 54)], C["orange"], False); D.poly([(74, 49), (68, 44), (68, 54)], C["orange"], False)


def _sol_latin(D, o):
    """Parchemin avec « SOL » et « STITIUM » (latin) et un petit Soleil."""
    D.rect(10, 12, 90, 88, C["beige"], 4)
    D.ell(4, 6, 20, 22, C["beige"]); D.ell(80, 78, 96, 94, C["beige"])
    D.text(50, 40, "SOL", 20, (150, 80, 20))
    D.text(50, 66, "STITIUM", 14, (150, 80, 20))


def _jour_nuit_barre(D, o):
    """Bande de 24 h : partie jour (jaune, Soleil) et nuit (bleu nuit, Lune).
    jour = fraction de jour (0..1)."""
    j = float(o.get("jour", 8.23 / 24))
    D.rect(4, 34, 96, 66, (30, 35, 90), 6)
    x0 = 4 + (92 * (1 - j)) / 2
    D.rect(x0, 34, x0 + 92 * j, 66, C["jaune"], 2)
    D.ell(x0 + 92 * j / 2 - 7, 43, x0 + 92 * j / 2 + 7, 57, C["orange"])
    D.ell(10, 42, 22, 56, (245, 238, 200), False); D.ell(7, 40, 19, 54, (30, 35, 90), False)


DESSINS.update(terre_penchee=_terre_penchee, orbite_saisons=_orbite_saisons, soleil_bas=_soleil_bas,
               horizon_soleil=_horizon_soleil, nuit_lune=_nuit_lune, plage=_plage,
               distance_soleil=_distance_soleil, sol_latin=_sol_latin, jour_nuit_barre=_jour_nuit_barre)
NOMS = sorted(DESSINS)


# ---------- ajoutés le 2026-12-22 (cœlacanthe, poisson « fossile vivant », 1938) ----------
def _nageoire_lobe(D, x, y, dx, dy, c, c2):
    """Nageoire charnue « en patte » : un lobe (moignon) puis un éventail."""
    import math as _m
    L = _m.hypot(dx, dy); ux, uy = dx / L, dy / L; nx, ny = -uy, ux
    bx, by = x + dx * 0.55, y + dy * 0.55
    D.poly([(x + nx * 4, y + ny * 4), (bx + nx * 3, by + ny * 3), (bx - nx * 3, by - ny * 3), (x - nx * 4, y - ny * 4)], c)
    ex, ey = x + dx, y + dy
    D.poly([(bx + nx * 3, by + ny * 3), (ex + nx * 7, ey + ny * 7), (ex + ux * 3, ey + uy * 3),
            (ex - nx * 7, ey - ny * 7), (bx - nx * 3, by - ny * 3)], c2)


def _coelacanthe(D, o):
    """Cœlacanthe de profil (tête à gauche) : corps bleu à taches blanches, grosses
    écailles, nageoires charnues en « pattes », queue à trois lobes.
    socle=True : poisson empaillé sur un socle de bois. fossile=True : empreinte
    dans une dalle de pierre (gris)."""
    fos = o.get("fossile")
    if fos:
        D.rect(2, 14, 98, 88, (200, 180, 150), 10)
        for x, y in ((10, 22), (90, 80), (14, 80), (88, 22), (50, 82)):
            D.ell(x - 3, y - 2, x + 3, y + 2, (170, 150, 120), False)
    c = (150, 135, 110) if fos else o.get("couleur", (40, 85, 175))
    c2 = (120, 105, 85) if fos else (30, 60, 140)
    oy = -6 if o.get("socle") else 0
    # nageoires charnues (sous et sur le corps)
    _nageoire_lobe(D, 30, 62 + oy, -4, 16, c, c2)
    _nageoire_lobe(D, 52, 64 + oy, 2, 16, c, c2)
    _nageoire_lobe(D, 62, 38 + oy, 4, -16, c, c2)
    _nageoire_lobe(D, 66, 62 + oy, 6, 14, c, c2)
    D.poly([(36, 38 + oy), (42, 24 + oy), (50, 26 + oy), (48, 38 + oy)], c2)  # 1re dorsale
    # queue à trois lobes
    D.poly([(76, 44 + oy), (94, 30 + oy), (90, 50 + oy), (94, 70 + oy), (76, 58 + oy)], c2)
    D.poly([(88, 47 + oy), (99, 46 + oy), (99, 54 + oy), (88, 53 + oy)], c)
    # corps
    D.poly([(4, 50 + oy), (10, 40 + oy), (22, 34 + oy), (44, 32 + oy), (66, 38 + oy), (80, 46 + oy),
            (80, 54 + oy), (66, 62 + oy), (44, 66 + oy), (22, 64 + oy), (10, 58 + oy)], c)
    if not fos:
        for x, y, r in ((26, 44, 2.6), (36, 54, 2.2), (46, 42, 2.8), (56, 54, 2.4), (64, 46, 2.2), (40, 60, 1.8),
                        (72, 52, 1.8), (30, 58, 1.6), (54, 36, 1.8)):
            D.ell(x - r, y - r + oy, x + r, y + r + oy, W_, False)
        D.line([(20, 38 + oy), (18, 50 + oy), (21, 60 + oy)], (20, 45, 110), 2.2)  # opercule
    else:
        D.line([(20, 38 + oy), (18, 50 + oy), (21, 60 + oy)], (110, 95, 75), 2.2)
        for x in (30, 40, 50, 60, 70):
            D.line([(x, 38 + oy), (x - 2, 62 + oy)], (130, 115, 95), 1.6)
    D.ell(9, 43 + oy, 17, 51 + oy, (250, 210, 60) if not fos else (180, 165, 140))
    D.ell(11.5, 45.5 + oy, 15, 49 + oy, N, False)
    D.line([(4, 52 + oy), (10, 54 + oy)], N, 2)
    if o.get("socle"):
        D.rect(28, 74, 72, 82, C["brun"], 2); D.rect(46, 60, 54, 74, (120, 80, 50), 1)
        D.rect(20, 82, 80, 92, (140, 95, 60), 3)


def _tas_poissons(D, o):
    """Tas de poissons gris sur le pont, un poisson bleu dépasse (couleur)."""
    D.ell(4, 56, 96, 96, (120, 90, 60))
    gris = [(170, 180, 190), (150, 160, 175), (190, 195, 200)]
    for i, (x, y) in enumerate(((14, 60), (40, 66), (62, 58), (24, 74), (52, 78), (72, 72))):
        D.ell(x, y, x + 24, y + 10, gris[i % 3]); D.poly([(x + 24, y + 5), (x + 30, y), (x + 30, y + 10)], gris[i % 3])
        D.ell(x + 3, y + 3, x + 6, y + 6, N, False)
    c = o.get("couleur", (40, 85, 175))
    D.poly([(20, 44), (40, 34), (66, 36), (80, 46), (66, 54), (40, 56)], c)
    D.poly([(80, 46), (94, 36), (90, 46), (94, 56)], (30, 60, 140))
    for x, y in ((40, 42), (54, 48), (64, 42)):
        D.ell(x - 2, y - 2, x + 2, y + 2, W_, False)
    D.ell(25, 41, 31, 47, (250, 210, 60))


def _chalutier(D, o):
    """Bateau de pêche (chalutier) des années 1930 : coque, cabine, cheminée,
    mât avec filet, petites vagues."""
    D.rect(2, 78, 98, 96, (70, 140, 230), 4, False)
    D.poly([(6, 62), (94, 62), (86, 82), (14, 82)], (60, 70, 90))
    D.rect(6, 60, 94, 66, C["rouge"], 1)
    D.rect(20, 40, 46, 62, W_, 2); D.rect(24, 45, 31, 52, C["ciel"], 1); D.rect(35, 45, 42, 52, C["ciel"], 1)
    D.rect(30, 26, 38, 40, (30, 30, 35), 1); D.rect(30, 26, 38, 30, C["rouge"], 1, False)
    D.line([(68, 62), (68, 14)], N, 3.5)
    D.line([(68, 18), (88, 40)], N, 2.5)
    D.poly([(80, 34), (92, 40), (90, 58), (80, 56)], (200, 180, 120))
    for i in range(4):
        D.line([(80, 38 + i * 5), (91, 42 + i * 5)], (150, 120, 70), 1.4)
    for x in range(6, 96, 16):
        D.arc((x, 84, x + 16, 92), 200, 340, W_, 2)


def _taxi_ancien(D, o):
    """Voiture taxi des années 1930, de profil : carrosserie noire, gros
    garde-boue, panneau TAXI sur le toit."""
    D.rect(34, 12, 70, 25, C["jaune"], 3); D.text(52, 19.5, "TAXI", 8, N)
    D.poly([(30, 50), (36, 28), (70, 28), (78, 50)], (40, 42, 55))
    D.rect(39, 32, 52, 48, C["ciel"], 2); D.rect(56, 32, 70, 48, C["ciel"], 2)
    D.rect(6, 48, 94, 70, (40, 42, 55), 8)
    D.poly([(6, 58), (14, 50), (30, 50), (34, 62), (6, 66)], (30, 30, 40))
    D.poly([(70, 52), (88, 50), (94, 60), (94, 66), (66, 66)], (30, 30, 40))
    D.ell(2, 52, 10, 60, C["jaune"])
    for cx in (22, 76):
        D.ell(cx - 12, 60, cx + 12, 84, N); D.ell(cx - 6, 66, cx + 6, 78, (200, 200, 205))
    D.line([(36, 58), (62, 58)], (120, 120, 130), 2)


def _dame(D, o):
    """Silhouette neutre de femme des années 1930 : chapeau cloche, robe, col
    blanc. couleur = robe."""
    c = o.get("couleur", (60, 130, 120))
    D.poly([(22, 96), (28, 58), (38, 46), (62, 46), (72, 58), (78, 96)], c)
    D.poly([(42, 46), (58, 46), (54, 56), (46, 56)], W_)
    D.ell(36, 18, 64, 48, (240, 210, 180))
    D.d.pieslice(D.p(32, 8, 68, 40), 180, 360, fill=(120, 60, 80), outline=N, width=D.lw)
    D.rect(30, 22, 70, 27, (120, 60, 80), 2)


def _musee(D, o):
    """Petit musée : fronton, colonnes, panneau MUSÉE."""
    D.poly([(6, 32), (50, 8), (94, 32)], (245, 235, 215)); D.rect(8, 32, 92, 45, (245, 235, 215), 1)
    D.text(50, 39.5, o.get("texte", "MUSÉE"), 7, N)
    for x in (14, 32, 60, 78):
        D.rect(x, 46, x + 8, 82, (245, 235, 215), 1)
    D.rect(42, 56, 58, 82, C["brun"], 2)
    D.rect(4, 82, 96, 92, (245, 235, 215), 1)


def _danger(D, o):
    """Panneau triangle rouge avec point d'exclamation."""
    D.poly([(50, 6), (96, 88), (4, 88)], C["rouge"])
    D.poly([(50, 24), (80, 78), (20, 78)], W_, False)
    D.rect(46, 38, 54, 62, N, 2); D.ell(45.5, 66, 54.5, 75, N, False)


def _gateau(D, o):
    """Gâteau d'anniversaire avec bougies et un nombre (texte)."""
    D.rect(14, 50, 86, 90, (250, 200, 210), 6)
    D.rect(14, 50, 86, 62, W_, 6)
    D.rect(6, 88, 94, 94, (210, 210, 220), 2)
    for x in (30, 50, 70):
        D.rect(x - 3, 30, x + 3, 50, C["ciel"], 1)
        D.poly([(x, 18), (x + 4, 26), (x, 30), (x - 4, 26)], C["orange"], False)
    D.text(50, 76, o.get("texte", "100"), 18, (190, 40, 80))


def _filet(D, o):
    """Filet de pêche relevé, plein de poissons."""
    D.line([(50, 4), (50, 20)], N, 3)
    D.poly([(50, 20), (86, 46), (74, 90), (26, 90), (14, 46)], (230, 215, 170))
    for i in range(6):
        D.line([(20 + i * 12, 34 + (i % 2) * 2), (30 + i * 8, 90)], (160, 130, 80), 1.5)
        D.line([(16, 46 + i * 8), (86, 46 + i * 8)], (160, 130, 80), 1.5)
    for x, y in ((34, 60), (56, 70), (44, 80)):
        D.ell(x, y, x + 18, y + 8, (170, 180, 190)); D.ell(x + 2, y + 2, x + 5, y + 5, N, False)


def _empreinte(D, o):
    """Dalle de pierre avec une empreinte de cœlacanthe (fossile)."""
    _coelacanthe(D, dict(fossile=True))


DESSINS.update(coelacanthe=_coelacanthe, tas_poissons=_tas_poissons, chalutier=_chalutier,
               taxi_ancien=_taxi_ancien, dame=_dame, musee=_musee, danger=_danger, gateau=_gateau,
               filet=_filet, empreinte=_empreinte)
NOMS = sorted(DESSINS)


# ---------- ajoutés le 2026-12-22 (actu Haumea, planète naine) ----------
GLACE = (232, 240, 250)
ROCHE = (150, 105, 75)


def _haumea(D, o):
    """Planète naine allongée comme un ballon de rugby, couverte de glace.
    anneau=True : fin anneau autour. coupe=True : moitié droite ouverte, noyau de
    roche au centre sous une couche de glace. ocean=True (avec coupe) : fine
    couche d'eau bleue entre roche et glace."""
    if o.get("anneau"):
        D.arc((2, 34, 98, 66), 180, 360, (120, 130, 150), 2.4)
    D.ell(8, 30, 92, 70, GLACE)
    for x, y, r in ((26, 42, 4), (40, 58, 3), (70, 40, 3)):
        D.ell(x - r, y - r, x + r, y + r, (205, 218, 235), True, max(1, int(1.4 * D.k)))
    if o.get("coupe"):
        D.d.pieslice(D.p(8, 30, 92, 70), -90, 90, fill=(170, 205, 240), outline=N, width=D.lw)
        if o.get("ocean"):
            D.d.pieslice(D.p(24, 37, 76, 63), -90, 90, fill=(60, 130, 230), outline=N, width=D.lw)
        D.d.pieslice(D.p(28, 39, 72, 61), -90, 90, fill=ROCHE, outline=N, width=D.lw)
        D.d.chord(D.p(28, 39, 72, 61), 90, 270, fill=ROCHE, outline=N, width=D.lw)
        for x, y in ((40, 47), (56, 52), (48, 56), (62, 45)):
            D.ell(x - 2, y - 2, x + 2, y + 2, (110, 75, 50), False)
        D.line([(50, 30), (50, 70)], N, 3)
    if o.get("anneau"):
        D.arc((2, 34, 98, 66), 0, 180, (120, 130, 150), 2.4)
        D.arc((2, 34, 98, 66), 0, 180, N, 1.0)


def _ballon_rugby(D, o):
    D.ell(6, 26, 94, 74, (170, 100, 55))
    D.arc((20, 30, 80, 70), 200, 340, (120, 65, 35), 2)
    D.line([(36, 40), (64, 40)], W_, 3)
    for x in (40, 46, 52, 58):
        D.line([(x, 36), (x, 44)], W_, 2.5)


def _neptune(D, o):
    D.ell(10, 10, 90, 90, (70, 110, 225))
    D.arc((14, 30, 86, 46), 10, 170, (120, 160, 240), 3)
    D.arc((14, 52, 86, 70), 190, 350, (45, 80, 190), 3)
    D.ell(56, 40, 70, 50, (40, 70, 170), False)
    D.ell(10, 10, 90, 90, None)


def _pluton(D, o):
    D.ell(10, 10, 90, 90, (215, 185, 150))
    D.poly([(46, 48), (54, 40), (66, 42), (68, 56), (56, 72), (44, 60)], (245, 235, 220), False)
    for x, y, r in ((26, 34, 5), (30, 64, 4), (72, 30, 3)):
        D.ell(x - r, y - r, x + r, y + r, (175, 140, 110), False)
    D.ell(10, 10, 90, 90, None)


def _lunes_haumea(D, o):
    """Haumea au centre, deux orbites en pointillés et deux petites lunes."""
    import math as _m
    for (rx, ry, ang, coul) in ((44, 30, 200, (210, 210, 220)), (30, 16, 330, (190, 190, 200))):
        for i in range(0, 360, 14):
            a0, a1 = _m.radians(i), _m.radians(i + 7)
            D.line([(50 + rx * _m.cos(a0), 50 + ry * _m.sin(a0)), (50 + rx * _m.cos(a1), 50 + ry * _m.sin(a1))],
                   (90, 100, 130), 2)
        x, y = 50 + rx * _m.cos(_m.radians(ang)), 50 + ry * _m.sin(_m.radians(ang))
        r = 6 if rx > 40 else 4.5
        D.ell(x - r, y - r, x + r, y + r, coul)
    D.ell(36, 43, 64, 57, GLACE)


def _loin_neptune(D, o):
    """Soleil à gauche, petites planètes, Neptune, puis Haumea très loin à droite."""
    D.ell(-30, 20, 14, 80, C["jaune"])
    for x, r, c in ((24, 2.5, (200, 120, 80)), (31, 3, (90, 150, 230)), (40, 6, (220, 180, 120)), (52, 5, (130, 200, 230))):
        D.ell(x - r, 50 - r, x + r, 50 + r, c, True, max(1, int(1.4 * D.k)))
    D.ell(60, 44, 72, 56, (70, 110, 225))
    for x in range(74, 86, 4):
        D.line([(x, 50), (x + 2, 50)], N, 2)
    D.ell(86, 46, 98, 54, GLACE)


def _coupe_glace(D, o):
    """Tranche : glace en haut (épaisse, flèche double), roche en bas."""
    D.rect(8, 10, 92, 58, (190, 220, 245), 3)
    for x in (20, 44, 70):
        D.line([(x, 18), (x + 8, 28)], W_, 2.5)
    D.rect(8, 58, 92, 92, ROCHE, 3)
    for x, y in ((22, 70), (46, 80), (70, 68), (82, 84)):
        D.ell(x - 3, y - 3, x + 3, y + 3, (110, 75, 50), False)
    D.line([(50, 14), (50, 54)], C["orange"], 4)
    D.poly([(44, 20), (50, 12), (56, 20)], C["orange"], False)
    D.poly([(44, 48), (50, 56), (56, 48)], C["orange"], False)


def _ocean_cache(D, o):
    """Tranche : glace en haut, océan bleu avec vagues, roche en bas."""
    D.rect(8, 8, 92, 36, (200, 228, 248), 3)
    D.rect(8, 36, 92, 66, (60, 130, 230), 0)
    for y in (46, 56):
        D.d.line([(x * D.k, (y + (2 if (x // 8) % 2 else -2)) * D.k) for x in range(10, 92, 4)],
                 fill=(150, 200, 250), width=int(2.4 * D.k), joint="curve")
    D.rect(8, 66, 92, 92, ROCHE, 3)
    D.rect(8, 8, 92, 92, None, 3)


def _mondes_glaces(D, o):
    """Trois petits mondes glacés avec un océan bleu à l'intérieur."""
    for cx, cy, r in ((24, 34, 16), (72, 30, 14), (48, 72, 18)):
        D.ell(cx - r, cy - r, cx + r, cy + r, GLACE)
        D.ell(cx - r * 0.65, cy - r * 0.65, cx + r * 0.65, cy + r * 0.65, (60, 130, 230))
        D.ell(cx - r * 0.38, cy - r * 0.38, cx + r * 0.38, cy + r * 0.38, ROCHE)


def _pluton_charon(D, o):
    """Pluton et son orbite ronde avec Charon."""
    import math as _m
    for i in range(0, 360, 12):
        a0, a1 = _m.radians(i), _m.radians(i + 6)
        D.line([(50 + 40 * _m.cos(a0), 50 + 40 * _m.sin(a0)), (50 + 40 * _m.cos(a1), 50 + 40 * _m.sin(a1))],
               (90, 100, 130), 2)
    _pl = (215, 185, 150)
    D.ell(32, 32, 68, 68, _pl)
    D.poly([(48, 50), (52, 44), (60, 46), (60, 54), (54, 62), (48, 56)], (245, 235, 220), False)
    D.ell(78, 34, 96, 52, (175, 170, 170))


def _cible_ronde(D, o):
    """Cercle parfait avec une coche : une orbite toute ronde."""
    D.ell(12, 12, 88, 88, None, True, int(5 * D.k))
    D.ell(46, 46, 54, 54, N)


DESSINS.update(haumea=_haumea, ballon_rugby=_ballon_rugby, neptune=_neptune, pluton=_pluton,
               lunes_haumea=_lunes_haumea, loin_neptune=_loin_neptune, coupe_glace=_coupe_glace,
               ocean_cache=_ocean_cache, mondes_glaces=_mondes_glaces, pluton_charon=_pluton_charon, cible_ronde=_cible_ronde)
NOMS = sorted(DESSINS)


# ---------- ajoutés le 2026-12-23 (transistor, 1947) ----------
def _tube_vide(D, o):
    """Tube à vide (lampe radio) : ampoule de verre allongée, filament orange,
    culot noir à broches. chaud=True ajoute des vagues de chaleur, casse=True
    une fêlure et de la fumée."""
    if o.get("chaud"):
        for x in (22, 78):
            D.line([(x, 30), (x - 4, 22), (x + 2, 14), (x - 3, 6)], C["rouge"], 3)
    D.d.rounded_rectangle(D.p(30, 10, 70, 74), radius=18 * D.k, fill=(215, 235, 250, 255), outline=N, width=D.lw)
    D.rect(38, 34, 62, 58, (150, 155, 165), 2)
    D.line([(42, 46), (46, 40), (50, 52), (54, 40), (58, 46)], C["orange"] if not o.get("casse") else (120, 120, 120), 3)
    D.line([(36, 18), (44, 14)], W_, 3)
    D.rect(32, 72, 68, 84, N, 2)
    for x in (38, 46, 54, 62):
        D.line([(x, 84), (x, 94)], (120, 120, 120), 3)
    if o.get("casse"):
        D.line([(40, 12), (48, 24), (44, 30), (52, 40)], N, 2.5)
        for cx, cy in ((60, 6), (68, 2)):
            D.ell(cx - 6, cy - 4, cx + 6, cy + 6, (160, 160, 165), False)


def _germanium(D, o):
    """Petit bloc gris métallique avec le symbole « Ge »."""
    D.poly([(20, 40), (50, 26), (84, 38), (84, 72), (52, 86), (20, 72)], (165, 170, 180))
    D.poly([(20, 40), (50, 26), (84, 38), (54, 52)], (205, 210, 220))
    D.line([(54, 52), (52, 86)], N, 3)
    D.text(37, 64, "Ge", 18, N)


def _transistor_1947(D, o):
    """Premier transistor (contact à pointes) : triangle en plastique bordé
    d'une feuille d'or, posé sur un bloc de germanium, avec un ressort."""
    D.rect(18, 72, 82, 90, (165, 170, 180), 2)
    D.text(50, 82, "Ge", 11, N)
    D.line([(50, 8), (50, 18), (44, 22), (56, 26), (44, 30), (56, 34), (50, 38)], (120, 120, 120), 3)
    D.poly([(30, 38), (70, 38), (51, 72), (49, 72)], (200, 225, 240))
    D.line([(30, 38), (49, 72)], (240, 190, 40), 5)
    D.line([(70, 38), (51, 72)], (240, 190, 40), 5)
    D.line([(30, 38), (12, 30)], N, 2.5); D.line([(70, 38), (88, 30)], N, 2.5)
    D.ell(8, 26, 16, 34, C["orange"]); D.ell(84, 26, 92, 34, C["orange"])


def _puce(D, o):
    """Puce électronique générique (carré noir à pattes, motif doré)."""
    for i in range(6):
        y = 24 + i * 10.5
        D.line([(8, y), (20, y)], (190, 190, 195), 4); D.line([(80, y), (92, y)], (190, 190, 195), 4)
        D.line([(y, 8), (y, 20)], (190, 190, 195), 4); D.line([(y, 80), (y, 92)], (190, 190, 195), 4)
    D.rect(18, 18, 82, 82, (45, 48, 58), 5)
    D.rect(32, 32, 68, 68, (230, 180, 50), 3)
    for i in range(4):
        D.line([(36, 38 + i * 8), (64, 38 + i * 8)], (160, 110, 20), 2)


def _eniac(D, o):
    """Grand ordinateur à tubes des années 1940 : armoires grises remplies
    de petits tubes allumés, câbles."""
    for x0 in (4, 36, 68):
        D.rect(x0, 14, x0 + 28, 90, (150, 155, 165), 2)
        for r in range(7):
            for c in range(3):
                cx, cy = x0 + 6 + c * 8, 22 + r * 9.5
                D.ell(cx - 2.6, cy - 2.6, cx + 2.6, cy + 2.6, C["orange"] if (r + c + x0) % 3 else C["jaune"], False)
    D.line([(18, 90), (30, 96), (52, 90), (74, 96), (86, 90)], N, 2.5)


def _radio_poche(D, o):
    """Petite radio de poche des années 1950 (sans marque) : boîtier coloré,
    grille de haut-parleur, molette."""
    D.rect(22, 10, 78, 90, o.get("couleur", C["rouge"]), 8)
    D.ell(30, 18, 70, 58, (240, 235, 225))
    for y in range(24, 56, 6):
        D.line([(34, y), (66, y)], (140, 140, 145), 2)
    D.ell(52, 64, 70, 82, (230, 190, 60))
    D.rect(30, 66, 46, 80, W_, 2)
    for i, (x, y) in enumerate(((84, 22), (90, 34))):
        D.arc((x - 8 - i * 4, y - 12, x + 4, y + 12), -60, 60, N, 3)


def _appareil_auditif(D, o):
    """Appareil auditif simple posé contre une oreille, avec des ondes."""
    D.ell(22, 14, 66, 86, C["beige"])
    D.arc((32, 26, 58, 72), 200, 80, (190, 140, 110), 4)
    D.rect(52, 30, 74, 66, (90, 140, 220), 8)
    D.line([(63, 66), (60, 80), (48, 82)], N, 3)
    for i in range(3):
        D.arc((70 + i * 5, 34 - i * 5, 84 + i * 7, 62 + i * 5), -60, 60, C["orange"], 3)


def _signal(D, o):
    """Petite onde à gauche, flèche, grande onde à droite : un signal amplifié."""
    import math as _m
    D.line([(4 + i, 50 - 6 * _m.sin(i / 5)) for i in range(0, 34)], C["bleu"], 3.5)
    D.poly([(40, 44), (52, 44), (52, 38), (62, 50), (52, 62), (52, 56), (40, 56)], C["orange"])
    D.line([(66 + i, 50 - 30 * _m.sin(i / 5)) for i in range(0, 32)], C["rouge"], 4)


def _nobel(D, o):
    """Médaille d'or générique avec un ruban, sans visage ni logo."""
    D.poly([(32, 6), (46, 6), (56, 40), (44, 44)], C["bleu"])
    D.poly([(68, 6), (54, 6), (44, 40), (56, 44)], C["rouge"])
    D.ell(24, 36, 76, 88, (240, 195, 50))
    D.ell(34, 46, 66, 78, (225, 170, 30))
    D.text(50, 62, "1956", 10, N)


DESSINS.update(tube_vide=_tube_vide, germanium=_germanium, transistor_1947=_transistor_1947, puce=_puce,
               eniac=_eniac, radio_poche=_radio_poche, appareil_auditif=_appareil_auditif, signal=_signal,
               nobel=_nobel)
NOMS = sorted(DESSINS)


# ---------- ajoutés le 2026-12-23 (actu Starship, double capture) ----------
ACIER = (200, 206, 215)
ACIER_F = (160, 166, 178)


def _flamme(D, x0, x1, y, h):
    m = (x0 + x1) / 2
    D.poly([(x0, y), (x1, y), (m + (x1 - x0) * 0.25, y + h * 0.6), (m, y + h), (m - (x1 - x0) * 0.25, y + h * 0.6)],
           C["orange"])
    D.poly([(m - (x1 - x0) * 0.25, y), (m + (x1 - x0) * 0.25, y), (m, y + h * 0.65)], C["jaune"], False)


def _vaisseau_dessin(D, cx, y0, y1, w, bouclier=True):
    """Vaisseau inox : nez arrondi, ailerons avant et arrière, bouclier noir."""
    x0, x1 = cx - w / 2, cx + w / 2
    nez = y0 + (y1 - y0) * 0.22
    D.poly([(x0, y1), (x0, nez), (cx - w * 0.3, y0 + (y1 - y0) * 0.06), (cx, y0),
            (cx + w * 0.3, y0 + (y1 - y0) * 0.06), (x1, nez), (x1, y1)], ACIER)
    if bouclier:
        D.poly([(x0, y1), (x0, nez), (cx - w * 0.3, y0 + (y1 - y0) * 0.06), (cx - w * 0.12, y0 + (y1 - y0) * 0.03),
                (cx - w * 0.12, y1)], (55, 58, 66), False)
    D.line([(x0, nez + 2), (x1, nez + 2)], ACIER_F, 1.6)
    # ailerons avant (petits) et arrière (grands)
    ha = (y1 - y0) * 0.16
    D.poly([(x0, nez + 1), (x0 - w * 0.32, nez + ha * 0.7), (x0 - w * 0.32, nez + ha), (x0, nez + ha)], (70, 74, 84))
    D.poly([(x1, nez + 1), (x1 + w * 0.32, nez + ha * 0.7), (x1 + w * 0.32, nez + ha), (x1, nez + ha)], (70, 74, 84))
    hb = (y1 - y0) * 0.24
    D.poly([(x0, y1 - hb), (x0 - w * 0.45, y1 - hb * 0.35), (x0 - w * 0.45, y1), (x0, y1)], (70, 74, 84))
    D.poly([(x1, y1 - hb), (x1 + w * 0.45, y1 - hb * 0.35), (x1 + w * 0.45, y1), (x1, y1)], (70, 74, 84))


def _propulseur_dessin(D, cx, y0, y1, w):
    """Propulseur inox : anneau sombre en haut, grilles, moteurs en bas."""
    x0, x1 = cx - w / 2, cx + w / 2
    D.rect(x0, y0, x1, y1, ACIER, 1)
    D.rect(x0, y0, x1, y0 + (y1 - y0) * 0.06, (70, 74, 84), 1)
    for k in range(1, 5):
        yy = y0 + (y1 - y0) * k / 5
        D.line([(x0 + 1, yy), (x1 - 1, yy)], ACIER_F, 1.3)
    # grilles (grid fins)
    gy = y0 + (y1 - y0) * 0.1
    gh = (y1 - y0) * 0.09
    for xa, xb in ((x0 - w * 0.38, x0), (x1, x1 + w * 0.38)):
        D.rect(xa, gy, xb, gy + gh, (90, 94, 104), 1)
        for i in range(1, 3):
            D.line([(xa + (xb - xa) * i / 3, gy), (xa + (xb - xa) * i / 3, gy + gh)], (40, 40, 46), 1.2)
    # cloches de moteurs
    nb = 4
    for i in range(nb):
        a = x0 + w * (i + 0.5) / nb
        D.poly([(a - w * 0.09, y1), (a + w * 0.09, y1), (a + w * 0.12, y1 + 4), (a - w * 0.12, y1 + 4)], (60, 62, 70))


def _starship(D, o):
    """Grande fusée inox générique en deux parties. partie="les_deux"
    (vaisseau sur propulseur), "propulseur" ou "vaisseau". feu=True ajoute
    la flamme sous la fusée."""
    partie = o.get("partie", "les_deux")
    feu = o.get("feu", False)
    bas = 78 if feu else 94
    if partie == "les_deux":
        _propulseur_dessin(D, 50, 40, bas - 4, 15)
        _vaisseau_dessin(D, 50, 4, 40, 15)
        if feu:
            _flamme(D, 41, 59, bas, 20)
    elif partie == "propulseur":
        _propulseur_dessin(D, 50, 8, bas - 4, 26)
        if feu:
            _flamme(D, 38, 62, bas, 20)
    else:
        _vaisseau_dessin(D, 50, 6, bas - 2, 24)
        if feu:
            _flamme(D, 41, 59, bas - 2, 20)


def _treillis(D, x0, y0, x1, y1):
    D.rect(x0, y0, x1, y1, (110, 115, 128), 1)
    pas = (x1 - x0)
    y = y0
    while y < y1 - 1:
        yb = min(y1, y + pas)
        D.line([(x0 + 1, y), (x1 - 1, yb)], (60, 62, 72), 1.4)
        D.line([(x1 - 1, y), (x0 + 1, yb)], (60, 62, 72), 1.4)
        y = yb


def _tour_bras(D, o):
    """Tour de lancement en treillis avec deux grands bras (ouverts vers la
    droite). tient="propulseur" ou "vaisseau" : la pièce est tenue entre les
    bras, sans flamme."""
    tient = o.get("tient")
    D.rect(4, 92, 96, 98, (120, 110, 100), 1)
    _treillis(D, 10, 6, 30, 92)
    D.rect(8, 2, 32, 8, (90, 94, 104), 1)
    # chariot des bras
    D.rect(28, 30, 40, 44, (80, 84, 94), 2)
    if tient == "propulseur":
        _propulseur_dessin(D, 66, 24, 86, 20)
    elif tient == "vaisseau":
        _vaisseau_dessin(D, 66, 16, 84, 18)
    # bras arrière puis avant (le bras avant passe devant la pièce)
    D.poly([(38, 32), (94, 26), (95, 31), (38, 38)], (95, 100, 112))
    D.poly([(38, 36), (92, 40), (91, 46), (38, 42)], (130, 136, 150))
    for xx in (50, 62, 74, 86):
        D.line([(xx, 39.5 + (xx - 38) * 0.07), (xx, 44.5 + (xx - 38) * 0.08)], (70, 74, 84), 1.2)


def _satellite(D, o):
    """Satellite générique : corps doré, deux panneaux solaires bleus."""
    D.rect(4, 38, 36, 62, C["bleu"], 2)
    D.rect(64, 38, 96, 62, C["bleu"], 2)
    for x in (12, 20, 28, 72, 80, 88):
        D.line([(x, 39), (x, 61)], (40, 70, 140), 1.5)
    D.line([(36, 50), (40, 50)], N, 3); D.line([(60, 50), (64, 50)], N, 3)
    D.rect(40, 34, 60, 66, (235, 190, 70), 3)
    D.line([(50, 34), (50, 22)], N, 2.5); D.ell(46, 16, 54, 24, W_)


def _orbite_terre(D, o):
    """La Terre avec une orbite en pointillés et un petit vaisseau dessus."""
    import math as _m
    D.ell(28, 28, 72, 72, (40, 110, 215))
    D.poly([(40, 36), (52, 34), (56, 44), (50, 56), (44, 52), (38, 44)], (120, 175, 80), False)
    D.poly([(56, 58), (64, 56), (62, 66), (56, 64)], (120, 175, 80), False)
    D.ell(28, 28, 72, 72, None)
    for i in range(0, 360, 14):
        a = _m.radians(i)
        x, y = 50 + 46 * _m.cos(a), 50 + 30 * _m.sin(a)
        if not (28 < x < 72 and y < 50 and (x - 50) ** 2 / 22 ** 2 + (y - 50) ** 2 / 22 ** 2 < 1):
            D.ell(x - 1.6, y - 1.6, x + 1.6, y + 1.6, C["orange"], False)
    # petit vaisseau sur l'orbite, à droite
    D.poly([(86, 62), (92, 70), (90, 72), (84, 64)], ACIER)
    D.poly([(92, 70), (96, 74), (90, 72)], (70, 74, 84))


def _moteurs33(D, o):
    """Dessous du propulseur : 33 cloches de moteurs (3 au centre, 10 au
    milieu, 20 autour)."""
    import math as _m
    D.ell(4, 4, 96, 96, ACIER_F)
    D.ell(9, 9, 91, 91, (90, 94, 104))
    pts = [(0, 0, 3.4)] * 0 
    for n, r, s in ((3, 6.5, 4.2), (10, 22, 4.4), (20, 37, 4.0)):
        for i in range(n):
            a = _m.radians(360 * i / n + (90 if n == 3 else 0))
            x, y = 50 + r * _m.cos(a), 50 + r * _m.sin(a)
            D.ell(x - s, y - s, x + s, y + s, (60, 62, 70), True, max(1, int(1.6 * D.k)))
            D.ell(x - s * 0.5, y - s * 0.5, x + s * 0.5, y + s * 0.5, C["orange"], False)


def _poubelle(D, o):
    """Poubelle grise avec couvercle entrouvert."""
    D.poly([(22, 34), (78, 34), (72, 94), (28, 94)], (150, 160, 170))
    for x in (38, 50, 62):
        D.line([(x, 42), (x - (x - 50) * 0.1, 86)], (110, 118, 128), 2.5)
    D.poly([(16, 30), (80, 18), (82, 26), (18, 38)], (120, 130, 140))
    D.rect(42, 14, 58, 20, (120, 130, 140), 2)


def _recycler(D, o):
    """Deux flèches vertes en cercle : réutiliser."""
    D.arc((12, 12, 88, 88), 200, 340, C["vert"], 10)
    D.arc((12, 12, 88, 88), 20, 160, C["vert"], 10)
    D.poly([(80, 26), (92, 40), (74, 42)], C["vert"])
    D.poly([(20, 74), (8, 60), (26, 58)], C["vert"])


DESSINS.update(starship=_starship, tour_bras=_tour_bras, satellite=_satellite, orbite_terre=_orbite_terre,
               moteurs33=_moteurs33, poubelle=_poubelle, recycler=_recycler)
NOMS = sorted(DESSINS)
