# Membuat font "Lawas": huruf Satera Jontal (aksara Sumbawa) pada kode Unicode Bugis/Lontara (U+1A00–U+1A1F).
# Satera Jontal belum ada di Unicode. Pandey (2016, L2/16-096 "Representing Sumbawa in Unicode") menjelaskan bahwa
# aksara ini perluasan Bugis: 12 huruf sama, 7 huruf (ga nga pa ba ca ya la) berbeda bentuk, ditambah 6 huruf serapan
# dan satu tanda pemati. Maka:
#   - huruf yang sama atau hanya beda bentuk memakai kode Bugis-nya;
#   - tanda pemati memakai U+1A1B (tanda pepet Bugis, tidak dipakai di Sumbawa), sama seperti font Sangaji Kai (Bima);
#   - huruf serapan dan ragam huruf memakai huruf dasar + pemilih variasi (variation selector, tabel cmap format 14),
#     sehingga di tempat lain tetap terbaca sebagai huruf dasarnya:
#       ka+FE00 = kha   ka+FE01 = qa   sa+FE00 = sya   ja+FE00 = za   pa+FE00 = fa   da+FE00 = dha
#       ja/ra/a + FE01 = ragam Ano Rawi (barat), ja/a + FE02 = ragam Ano Siyop (timur)
#   - tanda ulang memakai U+A9CF (pangrangkep), sesuai L2/16-096.
# Bentuk huruf mengikuti tabel L2/16-096 dan tabel Omniglot (Ridwan Maulana), digambar ulang dengan goresan bersudut.
# Nama font dari lawas, puisi lisan Sumbawa yang biasa ditulis dengan Satera Jontal.
# Jalankan: fontforge -lang=py -script _alat/buat-font.py
import fontforge, os, psMat, math

AKAR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
TEBAL = 44
H = 300              # tinggi badan huruf
SISI = 40

f = fontforge.font()
f.encoding = 'UnicodeFull'
f.fontname, f.familyname, f.fullname = 'Lawas-Regular', 'Lawas', 'Lawas Regular'
f.copyright = 'Copyright 2026 Mahesa Muhammad Elba. Licensed under the SIL Open Font License 1.1.'
f.version = '0.1'
f.em = 1000
f.ascent, f.descent = 850, 250
f.os2_winascent, f.os2_windescent = 950, 350
f.hhea_ascent, f.hhea_descent = 950, -350
f.os2_typoascent, f.os2_typodescent, f.os2_typolinegap = 850, -250, 0
SKRIP = (('DFLT', ('dflt',)), ('bugi', ('dflt',)), ('java', ('dflt',)))


def C(x1, y1, x2, y2, x, y):
    return ('c', x1, y1, x2, y2, x, y)


def gambar(g, jalur, tebal=TEBAL, titik_=(), tutup=()):
    lapis = fontforge.layer()
    for k, gores in enumerate(jalur):
        c = fontforge.contour()
        c.moveTo(*gores[0])
        for t in gores[1:]:
            if t[0] == 'c': c.cubicTo((t[1], t[2]), (t[3], t[4]), (t[5], t[6]))
            else: c.lineTo(*t)
        if k in tutup: c.closed = True
        lapis += c
    if jalur:
        lapis = lapis.stroke('circular', tebal, 'butt', 'miter')
    for x, y, r in titik_:
        k = r * 0.5523
        c = fontforge.contour()
        c.moveTo(x, y + r)
        c.cubicTo((x + k, y + r), (x + r, y + k), (x + r, y)); c.cubicTo((x + r, y - k), (x + k, y - r), (x, y - r))
        c.cubicTo((x - k, y - r), (x - r, y - k), (x - r, y)); c.cubicTo((x - r, y + k), (x - k, y + r), (x, y + r))
        c.closed = True
        lapis += c
    g.layers['Fore'] = g.layers['Fore'] + lapis
    g.removeOverlap()


T = 30   # jari-jari titik
N_ = [(0, 50), (85, 250), (170, 50), (255, 250)]                       # bentuk N: pa, ga, ca, la
M_ = [(0, 50), (75, 250), (150, 110), (225, 250), (300, 50)]           # bentuk M: wa, a
BELAH = [(0, 150), (75, 250), (150, 150), (75, 50), (0, 150)]          # belah ketupat
KONS = {
    # nama: (kode, variasi, jalur, titik, kontur tertutup)
    'ka':   (0x1A00, None, [[(0, 50), (85, 250)], [(95, 50), (180, 250)]], (), ()),
    'ga':   (0x1A01, None, [N_], [(85, 105, T * .85)], ()),
    'nga':  (0x1A02, None, [[(0, 50), (115, 250), (185, 225)], [(70, 170), (190, 50)]], (), ()),
    'pa':   (0x1A04, None, [N_], (), ()),
    'ba':   (0x1A05, None, [[(0, 150), (40, 250), (105, 50), (170, 250), (235, 50), (300, 250)]], (), ()),
    'ma':   (0x1A06, None, [[(0, 250), (105, 50), (210, 250)]], (), ()),
    'ta':   (0x1A08, None, [[(0, 50), (115, 250), (230, 50)]], (), ()),
    'da':   (0x1A09, None, [[(0, 250), (105, 50), (210, 250)]], [(105, 215, T)], ()),
    'na':   (0x1A0A, None, [[(0, 50), (115, 250), (230, 50)]], [(115, 85, T)], ()),
    'ca':   (0x1A0C, None, [N_, [(185, 155), (225, 245)]], (), ()),
    'ja':   (0x1A0D, None, [[(0, 50), (95, 250), (215, 250), (150, 140), (55, 140)]], (), ()),
    'nya':  (0x1A0E, None, [[(0, 50), (75, 250), (150, 120), (225, 250), (300, 50)], [(110, 210), (150, 150), (190, 210)]], (), ()),
    'ya':   (0x1A10, None, [[(0, 50), (200, 250)], [(0, 250), (200, 50)]], (), ()),
    'ra':   (0x1A11, None, [[(0, 50), (110, 160), (220, 50)], [(0, 150), (110, 260), (220, 150)]], (), ()),
    'la':   (0x1A12, None, [N_, [(-20, 175), (30, 255), (95, 300)]], (), ()),
    'wa':   (0x1A13, None, [M_], (), ()),
    'sa':   (0x1A14, None, [BELAH], (), (0,)),
    'a':    (0x1A15, None, [M_], [(150, 55, T)], ()),
    'ha':   (0x1A16, None, [[(0, 150), (75, 250), (150, 150), (75, 50), (0, 150)], [(150, 150), (225, 250), (300, 150), (225, 50), (150, 150)]], (), (0, 1)),
    # Huruf serapan (huruf dasar + pemilih variasi)
    'kha':  (0x1A00, 0xFE00, [[(0, 250), (200, 50)], [(100, 150), (0, 50)]], (), ()),
    'qa':   (0x1A00, 0xFE01, [[(0, 250), (170, 150), (0, 50)]], (), ()),
    'sya':  (0x1A14, 0xFE00, [[(300, 250), (110, 50), (0, 150), (110, 250), (300, 50)]], (), ()),
    'za':   (0x1A0D, 0xFE00, [BELAH, [(0, 285), (150, 285)]], (), (0,)),
    'fa':   (0x1A04, 0xFE00, [[(170, 250), (0, 150), (170, 50)]], (), ()),
    'dha':  (0x1A09, 0xFE00, [[(0, 250), (190, 50), (300, 150), (190, 250), (0, 50)]], (), ()),
    # Ragam Ano Rawi (Sumbawa barat) dan Ano Siyop (Sumbawa timur)
    'ja.rawi':  (0x1A0D, 0xFE01, [[(0, 200), (40, 250), (90, 50), (160, 250), (230, 50), (300, 250)]], [(10, 120, T * .8)], ()),
    'ja.siyop': (0x1A0D, 0xFE02, [[(150, 120), C(120, 40, 0, 50, 10, 120), C(20, 190, 130, 200, 150, 120), (230, 260)]], (), ()),
    'ra.rawi':  (0x1A11, 0xFE01, [[(0, 250), (200, 250), (70, 50)], [(20, 190), (170, 190)]], (), ()),
    'a.rawi':   (0x1A15, 0xFE01, [[(30, 250), (190, 250), (110, 160), C(220, 160, 220, 50, 110, 50), (20, 60)]], [(-30, 150, T * .8)], ()),
    'a.siyop':  (0x1A15, 0xFE02, [], [(60, 150, 60)], ()),
}


def huruf(nama, kode, vs, jalur, titik_, tutup):
    g = f.createChar(kode if vs is None else -1, 'sj-' + nama.replace('.', '-'))
    if vs is not None:
        g.altuni = ((kode, vs, 0),)
    gambar(g, jalur, titik_=titik_, tutup=tutup)
    x0, y0, x1, y1 = g.boundingBox()
    g.transform(psMat.translate(SISI - x0, 0))
    g.width = int(x1 - x0 + 2 * SISI)
    cx = g.width / 2
    g.addAnchorPoint('atas', 'base', cx, max(y1, H) + 50)
    g.addAnchorPoint('bawah', 'base', cx, min(y0, 0) - 50)
    g.glyphclass = 'baseglyph'
    return g


f.addLookup('jangkar-atas', 'gpos_mark2base', (), (('mark', SKRIP),))
f.addLookupSubtable('jangkar-atas', 'jangkar-atas-1')
f.addAnchorClass('jangkar-atas-1', 'atas')
f.addLookup('jangkar-bawah', 'gpos_mark2base', (), (('mark', SKRIP),), 'jangkar-atas')
f.addLookupSubtable('jangkar-bawah', 'jangkar-bawah-1')
f.addAnchorClass('jangkar-bawah-1', 'bawah')

for nama, (kode, vs, jalur, titik_, tutup) in KONS.items():
    huruf(nama, kode, vs, jalur, titik_, tutup)


# ---------------- Tanda ----------------
def tanda(kode, nama, jangkar, jalur, titik_=(), tebal=TEBAL * 0.8):
    g = f.createChar(kode, nama)
    gambar(g, jalur, tebal=tebal, titik_=titik_)
    g.width = 0
    g.glyphclass = 'mark'
    g.addAnchorPoint(jangkar, 'mark', 0, 0)
    return g

def berjarak(kode, nama, jalur, titik_=(), tebal=TEBAL, sisi=24):
    g = f.createChar(kode, nama)
    gambar(g, jalur, tebal=tebal, titik_=titik_)
    x0, y0, x1, y1 = g.boundingBox()
    g.transform(psMat.translate(sisi - x0, 0))
    g.width = int(x1 - x0 + 2 * sisi)
    g.glyphclass = 'baseglyph'
    g.addAnchorPoint('atas', 'base', g.width / 2, H + 50)
    g.addAnchorPoint('bawah', 'base', g.width / 2, -50)
    return g

def tetes(atas):
    # titik tanda i/u: tetesan runcing ke arah huruf
    s = -1 if atas else 1
    return [[(0, 0), C(26, s * -14, 30, s * -40, 0, s * -62), C(-30, s * -40, -26, s * -14, 0, 0)]]

g = tanda(0x1A17, 'vokal-i', 'atas', [], titik_=[(0, 34, 30)])                          # i: titik di atas
g = tanda(0x1A18, 'vokal-u', 'bawah', [], titik_=[(0, -34, 30)])                        # u: titik di bawah
berjarak(0x1A19, 'vokal-e', [[(0, 70), (80, 210)]])                                     # e: garis miring di depan huruf
berjarak(0x1A1A, 'vokal-o', [[(0, 210), (80, 70)]])                                     # o: garis miring di belakang huruf
tanda(0x1A1B, 'pemati', 'atas', [[(-34, 40), (-6, 10), (40, 78)]], tebal=TEBAL * 0.55)  # pemati vokal: centang kecil di atas
berjarak(0x1A1E, 'pallawa', [], titik_=[(0, 70, T), (60, 70, T), (30, 140, T)], sisi=40)   # pallawa: tiga titik
berjarak(0x1A1F, 'akhir-bagian', [[(0, 150), (60, 250), (120, 150), (60, 50), (0, 150)], [(60, 290), (60, 10)]], tebal=TEBAL * 0.7, sisi=40)
berjarak(0xA9CF, 'tanda-ulang', [[(0, 230), (40, 150), (150, 150)], [(110, 250), (150, 150), (110, 20)]], sisi=30)  # tanda ulang

# Lingkaran putus-putus untuk menampilkan tanda sendirian
g = f.createChar(0x25CC, 'uni25CC')
gambar(g, [], titik_=[(200 + 110 * math.cos(t * 0.5236), 150 + 110 * math.sin(t * 0.5236), 15) for t in range(12)])
g.width = 400; g.glyphclass = 'baseglyph'
g.addAnchorPoint('atas', 'base', 200, H + 50); g.addAnchorPoint('bawah', 'base', 200, -50)

for kode, lebar in [(0x20, 280), (0xA0, 280), (0x200B, 0), (0x200C, 0), (0x200D, 0)] + [(v, 0) for v in (0xFE00, 0xFE01, 0xFE02)]:
    g = f.createChar(kode); g.width = lebar

# Perbesar semua huruf 1,4 kali agar sebanding dengan tinggi huruf Latin
f.selection.all(); f.transform(psMat.scale(1.4))
for kode in (0x20, 0xA0):
    f.createChar(kode).width = 280
f.selection.all(); f.round(); f.canonicalContours(); f.canonicalStart()
os.makedirs(os.path.join(AKAR, 'fonts'), exist_ok=True)
for ext in ('woff2', 'ttf'):
    f.generate(os.path.join(AKAR, 'fonts', 'Lawas-Regular.' + ext))
print('font selesai', len([g for g in f.glyphs()]))
