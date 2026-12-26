# Bangun ~/alih-aksara-sumbawa/dokumen/index.html dari halaman Dokumen Kawi
# Satera Jontal ditulis dengan kode Unicode Bugis (Lontara) dan ditampilkan dengan font Lawas
import os, re
SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-kawi', 'dokumen', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'dokumen', 'index.html')
s = open(SUMBER, encoding='utf-8').read()
# Buang bagian khusus Kawi (pilihan ejaan dan koreksi ketikan) yang ditandai KAWI-EJAAN
s = re.sub(r'[ \t]*<!-- KAWI-EJAAN -->.*?<!-- /KAWI-EJAAN -->\n|[ \t]*/\* KAWI-EJAAN \*/.*?/\* /KAWI-EJAAN \*/\n', '', s, flags=re.S)

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

def potong(awal, akhir, baru):
    global s
    a = s.index(awal); z = s.index(akhir, a)
    s = s[:a] + baru + s[z:]

# ---------- Kepala ----------
rep('<title>Dokumen Aksara Kawi: Tulis dalam Latin, Jadi Aksara Kawi, Sisipkan Gambar, lalu Cetak</title>',
    '<title>Dokumen Satera Jontal: Tulis dalam Latin, Jadi Aksara Sumbawa, Sisipkan Gambar, lalu Cetak</title>')
rep('<meta name="description" content="Buat dokumen dalam aksara Kawi (aksara Jawa Kuno) langsung di browser. Ketik huruf Latin dengan ejaan ilmiah atau ketikan mudah, aksaranya muncul otomatis lengkap dengan pasangan dan layar. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">',
    '<meta name="description" content="Buat dokumen dalam Satera Jontal (aksara Sumbawa) langsung di browser. Ketik huruf Latin, aksaranya muncul otomatis lengkap dengan tanda vokal, tanda pemati, dan huruf serapan. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">')
rep('content="#ece4dc" media="(prefers-color-scheme: light)"', 'content="#f3e7e9" media="(prefers-color-scheme: light)"')
rep('content="#1b1513" media="(prefers-color-scheme: dark)"', 'content="#1c1013" media="(prefers-color-scheme: dark)"')
rep('<link rel="preload" href="../fonts/NotoSansKawi-VF.woff2" as="font" type="font/woff2" crossorigin>',
    '<link rel="preload" href="../fonts/Lawas-Regular.woff2" as="font" type="font/woff2" crossorigin>')
rep("@font-face{font-family:'Aksara Kawi';src:url('../fonts/NotoSansKawi-VF.woff2') format('woff2');font-weight:100 900;font-display:swap;unicode-range:U+20,U+A0,U+200B-200D,U+25CC,U+11F00-11F5F}",
    "@font-face{font-family:'Aksara Sumbawa';src:url('../fonts/Lawas-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;size-adjust:150%;unicode-range:U+20,U+A0,U+200B-200D,U+25CC,U+1A00-1A1B,U+1A1E-1A1F,U+A9CF,U+FE00-FE02}")
# Palet merah kre alang dari halaman alih aksara Satera Jontal
for a, b in [('--hero:light-dark(#ece4dc,#1b1513);--g1:light-dark(#cfa48a,#7d5444);', '--hero:light-dark(#f3e7e9,#1c1013);--g1:light-dark(#ddb3bd,#5a2a35);'),
             ('--aksen:light-dark(#a24e2a,#eaa27c);--aksen-ink:light-dark(#ffffff,#1d110c);', '--aksen:light-dark(#9e2b4b,#f39ab3);--aksen-ink:light-dark(#ffffff,#1a0a0f);'),
             ('--bg:light-dark(#f8f3ef,#15100e);--card:light-dark(#fffcf9,#1e1714);--ink:light-dark(#33231b,#f1e6df);', '--bg:light-dark(#fbf7f7,#120b0d);--card:light-dark(#ffffff,#1b1215);--ink:light-dark(#2a1418,#f3e6e8);'),
             ('--soft:light-dark(#7a6458,#bba297);--line:light-dark(#ead9cf,#3b2c25);--hover:light-dark(#f5e9e1,#2b201b);', '--soft:light-dark(#75585e,#bba3a8);--line:light-dark(#eddfe2,#33242a);--hover:light-dark(#f7ecee,#24181c);'),
             ('--aks:light-dark(#33231b,#f6ece6);', '--aks:light-dark(#2a1418,#f7ecee);'),
             ('.hasil{overflow:auto;background:light-dark(#ebe3dc,#0d0907);', '.hasil{overflow:auto;background:light-dark(#f0e4e7,#0c0608);')]:
    rep(a, b)
s = s.replace('#2a1d16', '#2a1418').replace('#c98a66', '#c4677f').replace('#d9bba8', '#e3bcc6').replace('#f6ede6', '#f7ecee').replace('#55443a', '#5e3d45')
# Glif Lawas pendek: baris kertas bisa lebih rapat daripada Kawi
for a, b in [('.kertas p.aks-teks{font-size:var(--ukuran);line-height:2.25;', '.kertas p.aks-teks{font-size:var(--ukuran);line-height:2;'),
             ('.kertas .aks-daftar{font-size:var(--ukuran);line-height:2.25;', '.kertas .aks-daftar{font-size:var(--ukuran);line-height:2;')]:
    rep(a, b)

# ---------- Bilah dan alat tulis ----------
rep('<span class="aks" aria-hidden="true">𑼒</span><h1>Dokumen aksara Kawi</h1>', '<span class="aks" aria-hidden="true">ᨀ</span><h1>Dokumen Satera Jontal</h1>')
rep('title="Tulisan baku seperti di prasasti: kata disambung tanpa spasi"', 'title="Seperti naskah lama: kata disambung tanpa spasi"')
potong('      <div class="papan" id="papan"', '      <p class="catat">',
       '      <div class="papan" id="papan" role="group" aria-label="Sisipkan huruf"><button type="button" data-h="é" title="é (tanda e)" aria-label="Sisipkan é">é</button>'
       '</div>\n')
potong('      <p class="catat">', '</p>',
       '      <p class="catat"><b>e</b>, <b>é</b>, dan e pepet memakai tanda e. Konsonan tanpa vokal diberi tanda pemati. <b>kh q sy z f dh</b> punya huruf serapan; angka 2 sesudah kata menjadi tanda ulang. Pilih kata lalu klik <b>B</b>, <i>I</i>, atau 🔗.')
rep('.papan button:hover{border-color:var(--aksen)}', '.papan button:hover{border-color:var(--aksen)}\n.papan button.tanda{font:500 13px var(--sans);padding:0 10px}')
rep('placeholder="Misalnya: Prasasti Canggal"', 'placeholder="Misalnya: Sabalong Samalewa"')

# ---------- Bantuan ----------
potong('    <h3>Menulis</h3>', '    <h3>Tebal, miring, ukuran, dan tautan</h3>', '''    <h3>Menulis</h3>
    <p>Ketik dalam huruf Latin di kolom <b>Tulis</b>. Hasilnya langsung tampil dalam Satera Jontal di kertas. Klik bagian mana pun di kertas untuk menyuntingnya.</p>
    <ul>
      <li>Konsonan tanpa vokal diberi <b>tanda pemati</b> otomatis, juga di tengah kata: <i>Sumbawa</i> → <span class="aks" data-aks="Sumbawa"></span>.</li>
      <li><b>e</b>, <b>é</b>, dan e pepet sama-sama memakai tanda e di depan huruf: <i>lewa</i> → <span class="aks" data-aks="lewa"></span>.</li>
      <li><b>kh, q, sy, z, f, dh</b> punya huruf serapan: <i>fajar</i> → <span class="aks" data-aks="fajar"></span>. Angka 2 sesudah kata menjadi tanda ulang: <i>laki2</i> → <span class="aks" data-aks="laki2"></span>. Beri petik untuk memisahkan, misalnya <i>tan'ta</i>. Titik dan koma menjadi pallawa. Angka lain tetap 0–9.</li>
      <li>Ragam huruf (Baku, Ano Rawi, Ano Siyop) mengikuti pilihan di halaman <a href="../#alat">alih aksara</a>.</li>
      <li>Bawaannya ditulis <b>berspasi</b> agar mudah dibaca. Pilih <b>Tanpa spasi</b> di atas kolom Tulis bila ingin kata disambung seperti naskah lama.</li>
    </ul>
''')
potong('    <h3>Menempel ke Word atau aplikasi lain</h3>', '  </div>\n</dialog>', '''    <h3>Menempel ke Word atau aplikasi lain</h3>
    <p><b>Dokumen → Salin teks aksara</b> menyalin teksnya dengan kode Unicode Bugis (Lontara), karena Satera Jontal belum ada di Unicode. Di Word, pasang font <a href="../fonts/Lawas-Regular.ttf" download>Lawas</a> agar tampil sebagai Satera Jontal; dengan font lain, teksnya tampil sebagai aksara Lontara. Untuk dikirim ke orang lain, PDF lebih aman.</p>
''')
rep('Nomornya otomatis ditulis dengan angka Kawi, misalnya <span class="aks" data-aks="1"></span>, <span class="aks" data-aks="2"></span>.',
    'Nomornya ditulis dengan angka biasa (1, 2, 3) karena Satera Jontal tidak punya angka.')

# ---------- Skrip ----------
rep("  const { alihAksara, latinRapi } = window.AksaraKawi;", "  const { alihAksara, latinRapi, setRagam } = window.AksaraSumbawa;\n  try { setRagam(localStorage.getItem('akssj-ragam') || 'baku'); } catch (e) {}")
rep("""  // tanpa memisahkan pasangan (sesudah penyambung U+11F42) atau layar (U+11F02) dari konsonannya
  const putus = t => t.replace(/(?<=[^\\s\\u{11F42}\\u{11F02}\\p{Nd}])(?=[\\p{Lo}\\p{Nd}])/gu, '\\u200B');""",
    """  // tanpa memisahkan konsonan bertanda pemati dari suku kata di depannya
  const putus = t => t.replace(/(?<=[^\\s])(?=\\p{Lo}(?!\\u1A1B))/gu, '\\u200B');""")
rep("  const SETELAN = { spasi: false, ukuran: 18, rata: 'kiri', latin: false };", "  const SETELAN = { spasi: true, ukuran: 18, rata: 'kiri', latin: false };")
rep("  const aks = t => { const h = alihAksara(t, { pasangan: true, spasi: !!dok.setelan.spasi }); return garis(dok.setelan.spasi ? h : putus(h)); };",
    "  const aks = t => { const h = alihAksara(t, { spasi: !!dok.setelan.spasi }); return garis(dok.setelan.spasi ? h : putus(h)); };")
rep("""      { id: idBaru(), jenis: 'judul', teks: 'Swasti śrī' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Bhinnêka tunggal ika tan hana dharma mangrwa.' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ini contoh dokumen dalam aksara Kawi. Tulis dengan huruf Latin, aksaranya langsung muncul. Angka juga otomatis, misalnya tahun 1948 Śaka.' },""",
    """      { id: idBaru(), jenis: 'judul', teks: 'Sabalong Samalewa' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Basa Samawa ditulis dengan Satera Jontal.' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ini contoh dokumen dalam Satera Jontal. Tulis dengan huruf Latin, aksaranya langsung muncul.' },""")
rep("pesan('Teks aksara disalin. Di Word, pakai font Noto Sans Kawi agar tampil benar.');", "pesan('Teks aksara disalin (kode Lontara). Di Word, pakai font Lawas agar tampil sebagai Satera Jontal.');")
rep("const A = window.AksaraKawi;", "const A = window.AksaraSumbawa;")
rep("el.textContent = A.alihAksara(el.dataset.aks, { pasangan: true, spasi: false }); el.lang = 'kaw-Kawi';",
    "el.textContent = A.alihAksara(el.dataset.aks); el.lang = 'smw-Bugi';")

rep("    const A = x => alihAksara(x, { pasangan: true, spasi: !!dok.setelan.spasi });", "    const A = x => alihAksara(x, { spasi: !!dok.setelan.spasi });")

# ---------- Penggantian umum ----------
s = s.replace("'Aksara Kawi','Noto Sans Kawi'", "'Aksara Sumbawa'")
s = s.replace(' (aksara Jawa Kuno)', '')
s = s.replace('beraksara Kawi', 'ber-Satera Jontal')
s = s.replace('Alih aksara Kawi', 'Alih aksara Satera Jontal').replace('aksara Kawi', 'Satera Jontal').replace('Aksara Kawi', 'Satera Jontal')
s = s.replace('/kawi/', '/sumbawa/').replace('aksara-kawi', 'aksara-sumbawa').replace('dokumen-kawi', 'dokumen-sumbawa')
s = s.replace('kaw-Kawi', 'smw-Bugi').replace('kaw-Latn', 'smw-Latn').replace('"inLanguage": ["id", "kaw"]', '"inLanguage": ["id", "smw"]')

sisa = re.findall(r'.{0,50}(?:Kawi|kawi|[\U00011F00-\U00011F5F]|prasasti|Śaka|ejaan ilmiah|pasangan).{0,30}', s)
assert not sisa, sisa
os.makedirs(os.path.dirname(TUJUAN), exist_ok=True)
open(TUJUAN, 'w', encoding='utf-8').write(s)
print('selesai', len(s))

# Fitur bersama (urungkan, pengaturan halaman, seret blok, cari, tanpa internet): berkas yang sama dengan Dokumen Kawi
import shutil
for nama in ('fitur.js', 'sw.js'):
    shutil.copy(os.path.join(os.path.dirname(SUMBER), nama), os.path.join(os.path.dirname(TUJUAN), nama))
import versi
versi.pasang()
