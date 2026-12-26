# Membuat font "Lawas": huruf Satera Jontal (aksara Sumbawa) pada kode Unicode Bugis/Lontara (U+1A00–U+1A1F).
# Lawas adalah Versi Modifikasi (SIL Open Font License 1.1) dari font SateraJontal 2 karya Ridwan Maulana
# (Writing Tradition Project, bit.ly/Font_MenulisTradisi); berkas aslinya ada di _alat/sumber/.
# Font asli menaruh aksara di slot huruf Latin (k = ka, i = tanda i, ...). Di sini glifnya dipindah ke kode Unicode,
# slot Latin dibuang, dan ditambah jangkar GPOS agar tanda vokal atas/bawah tepat di tengah huruf.
# Satera Jontal belum ada di Unicode. Pandey (2016, L2/16-096 "Representing Sumbawa in Unicode") menjelaskan bahwa
# aksara ini perluasan Bugis, maka:
#   - huruf yang sama atau hanya beda bentuk memakai kode Bugis-nya;
#   - tanda pemati memakai U+1A1B (tanda pepet Bugis, tidak dipakai di Sumbawa), sama seperti font Sangaji Kai (Bima);
#   - huruf serapan dan ragam huruf memakai huruf dasar + pemilih variasi (variation selector, tabel cmap format 14),
#     sehingga di tempat lain tetap terbaca sebagai huruf dasarnya:
#       ka+FE00 = kha   ka+FE01 = qa   sa+FE00 = sya   ja+FE00 = za   pa+FE00 = fa   da+FE00 = dha
#       ja/ra/a + FE01 = ragam Ano Rawi (barat), ja/a + FE02 = ragam Ano Siyop (timur)
#   - tanda ulang memakai U+A9CF (pangrangkep), sesuai L2/16-096.
# "SateraJontal2Family" adalah Reserved Font Name milik font asli, jadi font turunan ini memakai nama lain: Lawas
# (puisi lisan Sumbawa yang biasa ditulis dengan Satera Jontal).
# Jalankan: fontforge -lang=py -script _alat/buat-font.py
import fontforge, psMat, os, math

AKAR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
f = fontforge.open(os.path.join(AKAR, '_alat', 'sumber', 'SateraJontal2-Regular.ttf'))
f.em = 1000               # skala ulang dari 2048
f.is_quadratic = False    # kerja dengan kurva kubik; diubah lagi saat dibuat TTF
SKRIP = (('DFLT', ('dflt',)), ('bugi', ('dflt',)), ('java', ('dflt',)))
JARAK = 45                # jarak jangkar dari tepi huruf

# Slot Latin font asli (lihat bagan "Huruf – Aksara – Keyboard") → kode Unicode Bugis
HURUF = {'k': 0x1A00, 'g': 0x1A01, 'N': 0x1A02, 'p': 0x1A04, 'b': 0x1A05, 'm': 0x1A06, 't': 0x1A08, 'd': 0x1A09,
         'n': 0x1A0A, 'c': 0x1A0C, 'j': 0x1A0D, 'Y': 0x1A0E, 'y': 0x1A10, 'r': 0x1A11, 'l': 0x1A12, 'w': 0x1A13,
         's': 0x1A14, 'a': 0x1A15, 'h': 0x1A16}
# Huruf serapan dan ragam huruf: slot Latin → (huruf dasar, pemilih variasi, nama glif)
VARIASI = {'K': (0x1A00, 0xFE00, 'sj-kha'), 'q': (0x1A00, 0xFE01, 'sj-qa'), 'S': (0x1A14, 0xFE00, 'sj-sya'),
           'z': (0x1A0D, 0xFE00, 'sj-za'), 'f': (0x1A04, 0xFE00, 'sj-fa'), 'D': (0x1A09, 0xFE00, 'sj-dha'),
           'J': (0x1A0D, 0xFE01, 'sj-ja-rawi'), 'L': (0x1A0D, 0xFE02, 'sj-ja-siyop'),
           'R': (0x1A11, 0xFE01, 'sj-ra-rawi'), 'H': (0x1A15, 0xFE01, 'sj-a-rawi'), 'A': (0x1A15, 0xFE02, 'sj-a-siyop')}
TANDA = {'i': (0x1A17, 'atas'), 'u': (0x1A18, 'bawah'), 'x': (0x1A1B, 'atas')}   # tanda i, u, pemati
BERJARAK = {'e': 0x1A19, 'o': 0x1A1A, 'Z': 0xA9CF}                             # tanda é (di depan), o (di belakang), tanda ulang


def salin(dari, ke, nama=None):
    f.selection.select(('unicode',), ord(dari)); f.copy()
    g = f.createChar(ke) if nama is None else f.createChar(-1, nama)
    f.selection.select(g.glyphname); f.paste()
    return g


f.addLookup('jangkar-atas', 'gpos_mark2base', (), (('mark', SKRIP),))
f.addLookupSubtable('jangkar-atas', 'jangkar-atas-1')
f.addAnchorClass('jangkar-atas-1', 'atas')
f.addLookup('jangkar-bawah', 'gpos_mark2base', (), (('mark', SKRIP),), 'jangkar-atas')
f.addLookupSubtable('jangkar-bawah', 'jangkar-bawah-1')
f.addAnchorClass('jangkar-bawah-1', 'bawah')

TINGGI = 490              # tinggi badan huruf font asli (1000/2048 em); jangkar minimal setinggi ini


def jangkar_dasar(g):
    x0, y0, x1, y1 = g.boundingBox()
    g.glyphclass = 'baseglyph'
    g.addAnchorPoint('atas', 'base', (x0 + x1) / 2, max(y1, TINGGI) + JARAK)
    g.addAnchorPoint('bawah', 'base', (x0 + x1) / 2, min(y0, 0) - JARAK)


for ch, kode in HURUF.items():
    jangkar_dasar(salin(ch, kode))
VAR_NAMA = []
for ch, (kode, vs, nama) in VARIASI.items():
    g = salin(ch, None, nama)
    g.altuni = ((kode, vs, 0),)
    jangkar_dasar(g); VAR_NAMA.append(nama)
for ch, kode in BERJARAK.items():
    jangkar_dasar(salin(ch, kode))
for ch, (kode, jangkar) in TANDA.items():
    g = salin(ch, kode)
    x0, y0, x1, y1 = g.boundingBox()
    # Font asli menggeser tanda ke kiri (ke atas huruf sebelumnya). Di sini tanda dipusatkan di x = 0;
    # tanda atas bertumpu pada jangkar, tanda bawah menggantung dari jangkar.
    g.transform(psMat.translate(-(x0 + x1) / 2, -y0 if jangkar == 'atas' else -y1))
    g.width = 0
    g.glyphclass = 'mark'
    g.addAnchorPoint(jangkar, 'mark', 0, 0)


def lingkar(pen, x, y, r):
    k = r * 0.5523
    pen.moveTo((x, y + r)); pen.curveTo((x + k, y + r), (x + r, y + k), (x + r, y)); pen.curveTo((x + r, y - k), (x + k, y - r), (x, y - r))
    pen.curveTo((x - k, y - r), (x - r, y - k), (x - r, y)); pen.curveTo((x - r, y + k), (x - k, y + r), (x, y + r)); pen.closePath()


# Pallawa (U+1A1E) dan tanda akhir bagian (U+1A1F) tidak ada di font asli: titik-titik setebal titik huruf ga
g = f.createChar(0x1A1E, 'pallawa'); pen = g.glyphPen()
for x, y in [(70, 70), (180, 70), (125, 175)]: lingkar(pen, x, y, 42)
pen = None; g.width = 250; jangkar_dasar(g)
g = f.createChar(0x1A1F, 'akhir-bagian'); pen = g.glyphPen()
for x, y in [(70, 245), (160, 335), (250, 245), (160, 155)]: lingkar(pen, x, y, 32)
pen = None; g.width = 320; jangkar_dasar(g)
# Lingkaran putus-putus untuk menampilkan tanda sendirian
g = f.createChar(0x25CC, 'uni25CC'); pen = g.glyphPen()
for t in range(12): lingkar(pen, 210 + 150 * math.cos(t * 0.5236), 245 + 150 * math.sin(t * 0.5236), 17)
pen = None; g.width = 420; jangkar_dasar(g)

# Buang slot Latin dan fitur font asli (pecahan, ligatur Latin)
for l in list(f.gsub_lookups):
    f.removeLookup(l)
SIMPAN = (set(HURUF.values()) | set(BERJARAK.values()) | {k for k, _ in TANDA.values()}
          | {0x1A1E, 0x1A1F, 0x25CC, 0x20, 0xA0, 0x200B, 0x200C, 0x200D, 0xFE00, 0xFE01, 0xFE02})
for g in list(f.glyphs()):
    if g.glyphname == '.notdef' or g.glyphname in VAR_NAMA: continue
    if g.unicode not in SIMPAN: f.removeGlyph(g)
ADA = {g.unicode for g in f.glyphs()}
for kode, lebar in [(0xA0, 280), (0x200B, 0), (0x200C, 0), (0x200D, 0), (0xFE00, 0), (0xFE01, 0), (0xFE02, 0)]:
    if kode not in ADA:
        f.createChar(kode).width = lebar
for g in f.glyphs():
    if g.unicode in (0x20, 0xA0): g.width = 280
for g in f.glyphs():
    if 0x1A00 <= g.unicode <= 0x1A1F: g.glyphname = 'bugi%04X' % g.unicode
NAMA_LAIN = {0xA9CF: 'tanda-ulang', 0x20: 'space', 0xA0: 'uni00A0', 0x200B: 'uni200B', 0x200C: 'uni200C', 0x200D: 'uni200D',
             0xFE00: 'uniFE00', 0xFE01: 'uniFE01', 0xFE02: 'uniFE02'}
for g in f.glyphs():
    if g.unicode in NAMA_LAIN: g.glyphname = NAMA_LAIN[g.unicode]

f.fontname, f.familyname, f.fullname = 'Lawas-Regular', 'Lawas', 'Lawas Regular'
f.version = '1.0'
f.copyright = ('Copyright (c) 2018-2023, Ridwan Maulana (bit.ly/Font_MenulisTradisi), with Reserved Font Name SateraJontal2Family. '
               'Copyright (c) 2026, Mahesa Muhammad Elba (aksara.terus.in/sumbawa): Lawas, a modified version moved to the Unicode Buginese block.')
nama = [x for x in f.sfnt_names if x[1] == 'Trademark']
f.sfnt_names = tuple(nama) + (
    ('English (US)', 'Copyright', f.copyright),
    ('English (US)', 'Family', 'Lawas'), ('English (US)', 'SubFamily', 'Regular'),
    ('English (US)', 'Fullname', 'Lawas Regular'), ('English (US)', 'PostScriptName', 'Lawas-Regular'),
    ('English (US)', 'Version', 'Version 1.0'),
    ('English (US)', 'Designer', 'Ridwan Maulana (original glyphs); Mahesa Muhammad Elba (Unicode Buginese encoding, variation sequences, mark positioning)'),
    ('English (US)', 'Vendor URL', 'https://aksara.terus.in/sumbawa/'),
    ('English (US)', 'License', 'This Font Software is licensed under the SIL Open Font License, Version 1.1.'),
    ('English (US)', 'License URL', 'https://openfontlicense.org'),
)
f.selection.all(); f.round()
os.makedirs(os.path.join(AKAR, 'fonts'), exist_ok=True)
for ext in ('woff2', 'ttf'):
    f.generate(os.path.join(AKAR, 'fonts', 'Lawas-Regular.' + ext))
print('font selesai', len([g for g in f.glyphs()]))
