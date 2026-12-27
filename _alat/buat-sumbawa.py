# Bangun ~/alih-aksara-sumbawa/index.html dari halaman Jawa (mengikuti buat-bima.py)
# Satera Jontal (aksara Sumbawa) ditulis dengan kode Unicode Bugis/Lontara dan ditampilkan dengan font Lawas
import json, re, subprocess, html, os

SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-jawa', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'index.html')
MESIN = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'transliterasi.js'))
s = open(SUMBER).read()
s = re.sub(r'((?:fonts/[\w.-]+\.woff2|transliterasi\.js))\?v=[0-9a-f]+', r'\1', s)   # buang penanda versi halaman Jawa (versi.py menambahkan milik sendiri)
# Buang bagian khusus Jawa (pangrangkep, tanda hiasan) yang ditandai JAWA-SAJA
s = re.sub(r'(?m)^[ \t]*(?:<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/)\n|<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/', '', s, flags=re.S)

def sj(*teks, spasi=True):
    js = 'const B=require(%s);console.log(JSON.stringify(%s.map(t=>B.alihAksara(t,{spasi:%s}))))' % (
        json.dumps(MESIN), json.dumps(list(teks)), 'true' if spasi else 'false')
    return json.loads(subprocess.check_output(['node', '-e', js]))

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:120])
    s = s.replace(a, b)

def potong(awal, akhir, baru, ikut_akhir=True):
    """Ganti dari awal sampai akhir (akhir ikut diganti bila ikut_akhir)."""
    global s
    i = s.index(awal); j = s.index(akhir, i)
    if ikut_akhir: j += len(akhir)
    s = s[:i] + baru + s[j:]

(SUHAT, JUDUL, TERIMA, SEMBOYAN, HURUF_A, TANDA_A, SERAPAN_A, AKHIR_A, TANYA_A, GAMBAR_A) = sj(
    'Satera Jontal', 'Satera Jontal', 'Terima kasih', 'Samawa', 'Huruf', 'Tanda vokal', 'Serapan', 'Tanda pemati', 'Tanya jawab', 'Gambar')
C_SAMAWA, C_LAWAS, C_NTI, C_SUMBAWA, C_IA, C_PEMATI, C_FAJAR, C_LAKI, C_IKHLAS = sj('Samawa', 'lawas', 'nti', 'Sumbawa', 'ia', 'k', 'fajar', 'laki2', 'ikhlas')
KA = 'ᨀ'
LANG = 'smw-Bugi'

# ---------------- Kepala dokumen ----------------
DESK = 'Ubah tulisan Latin ke Satera Jontal (aksara Sumbawa) secara langsung, lengkap dengan tanda vokal, tanda pemati, huruf serapan, ragam Ano Rawi dan Ano Siyop, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
DESK_LAMA = 'Ubah tulisan Latin ke aksara Jawa (hanacaraka) secara langsung, lengkap dengan pasangan, sandhangan, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
s = s.replace(DESK_LAMA, DESK)
s = s.replace('Alih aksara Jawa · © 2026', 'Alih aksara Satera Jontal · © 2026')
rep('<title>Alih Aksara Jawa Online: Latin ke Aksara Jawa (Hanacaraka) dan Sebaliknya</title>',
    '<title>Alih Aksara Satera Jontal Online: Latin ke Aksara Sumbawa dan Sebaliknya</title>')
s = s.replace('Alih Aksara Jawa: Latin ⇄ aksara Jawa dengan pasangan', 'Alih Aksara Satera Jontal: Latin ⇄ aksara Sumbawa')
s = s.replace('https://aksara.terus.in/jawa', 'https://aksara.terus.in/sumbawa')
s = s.replace("'aksara.terus.in/jawa'", "'aksara.terus.in/sumbawa'")
s = s.replace('aksara-jawa.png', 'aksara-sumbawa.png')
rep('content="#efe5d6" media', 'content="#f3e7e9" media')
rep('content="#1e1712" media', 'content="#1c1013" media')
rep(f'content="Alih aksara Jawa: tulisan ꦲꦏ꧀ꦱꦫ ꦗꦮ dan gambar keris"', f'content="Alih aksara Satera Jontal: tulisan {JUDUL} pada atap Istana Dalam Loka"')
rep('<link rel="preload" href="fonts/NotoSansJavanese-Regular.woff2"', '<link rel="preload" href="fonts/Lawas-Regular.woff2"')
potong('<meta name="claude:search" content="', '">',
       '<meta name="claude:search" content="Alat alih aksara Latin ke Satera Jontal (aksara Sumbawa, aksara Samawa) dari Kabupaten Sumbawa dan Sumbawa Barat, Pulau Sumbawa, Nusa Tenggara Barat, dan sebaliknya. Satera Jontal belum ada di Unicode, jadi ditulis dengan kode Unicode Bugis (Lontara) dan ditampilkan dengan font Lawas buatan sendiri. Ada tanda vokal i, u, e, o, tanda pemati, huruf serapan kha, qa, sya, za, fa, dha, ragam huruf Ano Rawi dan Ano Siyop, pallawa, tanda ulang, uraian tiap suku kata, editor gambar, serta kata-kata Sumbawa. Tampilannya berwarna merah kre alang, dengan Istana Dalam Loka yang atapnya bertulis Satera Jontal dan bergoyang mengikuti tetikus.">')
potong("@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Regular.woff2')", "U+A980-A9DF}\n@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Bold.woff2') format('woff2');font-weight:551 700;font-display:swap;unicode-range:U+20,U+A0,U+200C,U+200D,U+25CC,U+A980-A9DF}",
       "@font-face{font-family:'Aksara Sumbawa';src:url('fonts/Lawas-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;size-adjust:150%;unicode-range:U+25CC,U+1A00-1A1B,U+1A1E-1A1F,U+A9CF,U+FE00-FE02}")
s = s.replace("'Aksara Jawa','Noto Sans Javanese'", "'Aksara Sumbawa'")
s = s.replace('"Aksara Jawa"', '"Aksara Sumbawa"')

# Palet merah kre alang (songket Sumbawa) dan kayu istana
potong(' --hero:light-dark(#efe5d6,#1e1712);', ' --aks:light-dark(#3a2717,#f5ede3);',
       ' --hero:light-dark(#f3e7e9,#1c1013);--g1:light-dark(#ddb3bd,#5a2a35);--g2:light-dark(#e6c4cc,#4a222c);--g3:light-dark(#eed6db,#3b1b23);--g4:light-dark(#f5e6e9,#2c141a);\n'
       ' --aksen:light-dark(#9e2b4b,#f39ab3);\n'
       ' --lempeng-garis:light-dark(#3a1f17,#f2d9c6);--lempeng-isi:light-dark(#e9c99a,#4c3322);--kilau:light-dark(#ffffff,#f7e3d2);--bulan:light-dark(#fbf3f4,#241418);--aksen-ink:light-dark(#ffffff,#1a0a0f);\n'
       ' --kayu:light-dark(#9a6a3f,#80562f);--tali:light-dark(#7a3b22,#e2a77f);\n'
       ' --bg:light-dark(#fbf7f7,#120b0d);--card:light-dark(#ffffff,#1b1215);--ink:light-dark(#2a1418,#f3e6e8);\n'
       ' --soft:light-dark(#75585e,#bba3a8);--line:light-dark(#eddfe2,#33242a);--hover:light-dark(#f7ecee,#24181c);\n'
       ' --aks:light-dark(#2a1418,#f7ecee);')
for a, b in [('#3a2717', '#2a1418'), ('%233a2717', '%232a1418'), ('#8b5a2b', '#9e2b4b'), ('#e0b787', '#f39ab3'),
             ('#6e4520', '#3a1f17'), ('#f8f1e6', '#f9f1f2')]:
    s = s.replace(a, b)
rep("soga: ['#ecd7b8', '#cfa676']", "pasir: ['#f3e4cc', '#dcc29a']")
rep("sogan: ['#5a3518', '#26140a']", "kre: ['#8a2440', '#2c0a14']")
s = s.replace("['#9e2b4b', 'soga']", "['#9e2b4b', 'merah kre alang']").replace("['#2a1418', 'cokelat sogan']", "['#2a1418', 'tinta gelap']")

# ---------------- Hero: Istana Dalam Loka dengan atap bertulis Satera Jontal ----------------
BILAH = re.search(r'<path id="bilah" d="([^"]+)"', s).group(1)
s = s.replace('.keris-svg', '.lempeng-svg').replace('--keris-garis', '--lempeng-garis').replace('--keris-isi', '--lempeng-isi')
rep('#keris{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 570px}',
    '#lempeng{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 700px}\n'
    '.lempeng-svg text{font-family:\'Aksara Sumbawa\',sans-serif;fill:var(--lempeng-garis)}')
rep('.lempeng-svg{right:max(4vw,8px);top:clamp(90px,10vw,120px);height:calc(100% - clamp(210px,20vw,240px));width:auto;max-width:48vw}',
    '.lempeng-svg{right:max(3vw,8px);top:clamp(96px,10vw,124px);height:calc(100% - clamp(220px,21vw,250px));width:auto;max-width:50vw}')
rep('  .lempeng-svg{display:block;opacity:1;top:54px;right:-4px;height:196px;width:auto;max-width:none}',
    '  .lempeng-svg{display:block;opacity:1;top:56px;right:-24px;height:190px;width:auto;max-width:none}')

# Tulisan di papan atap, dari puncak ke bawah
BARIS = sj('Tana Samawa', 'Sabalong Samalewa', 'Mahesa Muhammad Elba', 'Allah subhanahu wa taala', spasi=False)
PITA_Y = [236, 300, 362, 420]
ATAP = 'M262,96 L58,452 L466,452 Z'
def lebar(y):            # setengah lebar atap pada ketinggian y
    return (y - 96) / (452 - 96) * 204
pita = ''.join(
    f'<path d="M{262-lebar(y-22)+8:.0f},{y-22} L{262+lebar(y-22)-8:.0f},{y-22}" stroke="var(--lempeng-garis)" stroke-width="1.6" opacity=".5"/>'
    f'<text x="262" y="{y+8}" text-anchor="middle" font-size="{(19, 19, 18, 17)[k]}">{BARIS[k]}</text>'
    for k, y in enumerate(PITA_Y))
papan = ''.join(f'<path d="M{262 + d * .1:.0f},{110} L{262 + d:.0f},{448}" stroke="var(--kayu)" stroke-width="1.2" opacity=".3"/>' for d in range(-200, 201, 25))
tiang = ''.join(f'<rect x="{x}" y="584" width="11" height="104" fill="var(--kayu)"/><ellipse cx="{x + 5.5}" cy="692" rx="14" ry="5" fill="var(--g2)"/>' for x in range(102, 424, 40))
PUSTAKA = f'''  <svg class="lempeng-svg" viewBox="0 0 520 780" aria-hidden="true">
    <defs>
      <linearGradient id="kilau" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="140" y2="70" gradientTransform="translate(230 80)">
        <stop offset="0" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".42" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".5" style="stop-color:var(--kilau)" stop-opacity=".7"/>
        <stop offset=".58" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset="1" style="stop-color:var(--kilau)" stop-opacity="0"/>
      </linearGradient>
      <clipPath id="atap-klip"><path d="{ATAP}"/></clipPath>
      <!-- Bilah keris, dipakai pola "Keris" di editor gambar -->
      <path id="bilah" d="{BILAH}"/>
    </defs>
    <g class="lapis" data-d=".25"><circle cx="262" cy="380" r="236" fill="var(--bulan)"/></g>
    <g class="lapis" data-d=".6" fill="none" stroke="var(--g1)" stroke-width="1.5" stroke-linecap="round" opacity=".8">
      <path d="M-40,170 C40,156 90,182 160,170 S280,156 340,170"/>
      <path d="M300,610 C360,596 410,624 470,610 S560,598 600,608"/>
    </g>
    <g class="lapis" data-d="1">
      <!-- Istana Dalam Loka, istana kayu Kesultanan Sumbawa di Sumbawa Besar, berdiri di atas banyak tiang.
           Papan di bidang atap bertulis Satera Jontal: "Tana Samawa" (tanah Sumbawa), "Sabalong Samalewa"
           (semboyan Kabupaten Sumbawa), nama pembuat "Mahesa Muhammad Elba", dan nama Allah Subhanahu wa Ta'ala. -->
      <g id="lempeng" role="presentation">
        <g stroke="var(--lempeng-garis)" stroke-width="2.4" stroke-linejoin="round">
          {tiang}
          <!-- Tangga depan -->
          <path d="M236,584 L222,700 M288,584 L302,700" fill="none" stroke-width="2.6"/>
          <path d="M234,606 L290,606 M231,630 L293,630 M228,654 L296,654 M225,678 L299,678" fill="none" stroke-width="1.8"/>
          <rect x="84" y="570" width="356" height="16" rx="3" fill="var(--kayu)"/>
          <!-- Dinding papan dan jendela -->
          <rect x="96" y="452" width="332" height="118" fill="var(--lempeng-isi)"/>
          <path d="M138,452 L138,570 M180,452 L180,570 M344,452 L344,570 M386,452 L386,570" fill="none" stroke-width="1.4" opacity=".55"/>
          <rect x="112" y="478" width="50" height="62" fill="var(--g3)"/><rect x="362" y="478" width="50" height="62" fill="var(--g3)"/>
          <rect x="232" y="478" width="60" height="92" fill="var(--g2)"/>
          <path d="M262,478 L262,570" fill="none" stroke-width="1.6"/>
        </g>
        <!-- Atap pelana -->
        <path d="{ATAP}" fill="var(--lempeng-isi)" stroke="var(--lempeng-garis)" stroke-width="2.8" stroke-linejoin="round"/>
        <g clip-path="url(#atap-klip)">{papan}{pita}
          <rect x="50" y="90" width="424" height="370" fill="url(#kilau)" opacity=".9"/>
        </g>
        <path d="M34,470 L262,78 L490,470" fill="none" stroke="var(--lempeng-garis)" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>
        <!-- Hiasan silang di puncak atap -->
        <path d="M262,82 L236,36 M262,82 L288,36" fill="none" stroke="var(--tali)" stroke-width="6" stroke-linecap="round"/>
      </g>
    </g>
  </svg>
'''
potong('  <svg class="keris-svg" viewBox="0 0 520 820" aria-hidden="true">', '  <svg class="gunung"', PUSTAKA + '  <svg class="gunung"')

# Interaksi hero
rep("  // Hero: keris memiring dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)",
    "  // Hero: Istana Dalam Loka bergoyang dan atapnya berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)")
rep("  const keris = document.getElementById('keris');", "  const keris = document.getElementById('lempeng');")
rep("  // Klik keris: kilau menyapu bilah dari pangkal ke ujung", "  // Klik istana: kilau menyapu atap")
rep("keris.style.transform = `rotate(${(cx * 6).toFixed(2)}deg)`;", "keris.style.transform = `rotate(${(cx * 2).toFixed(2)}deg)`;")
rep("sapu = (1 - (1 - p) ** 3) * 460;", "sapu = -60 + (1 - (1 - p) ** 3) * 620;")
rep("    l.value = 'Aksara Jawa';", "    l.value = 'Satera Jontal';")

# Nav dan judul
rep('<li class="basa"><a href="../sunda/" title="Alih aksara Sunda">Aksara Sunda</a></li>',
    '<li class="basa"><a href="../bima/" title="Alih aksara Bima">Aksara Bima</a></li>')
rep('<a class="merek" href="#alat"><span class="aks" aria-hidden="true">ꦗ</span>Alih aksara Jawa</a>',
    f'<a class="merek" href="#alat"><span class="aks" aria-hidden="true">{KA}</span>Alih aksara Satera Jontal</a>')
rep('<li class="teks"><a href="#paribasan">Paribasan</a></li>', '<li class="teks"><a href="#semboyan">Samawa</a></li>')
rep('<p class="salam"><span class="aks" lang="jv-Java">ꦱꦸꦒꦼꦁ ꦫꦮꦸꦃ</span> Sugeng rawuh</p>',
    f'<p class="salam"><span class="aks" lang="{LANG}">{C_SAMAWA}</span> Aksara Samawa</p>')
rep('<h1>Alih aksara <i>Jawa</i></h1>', '<h1>Alih aksara <i>Satera Jontal</i></h1>')
rep('<a href="#paribasan">Paribasan</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../sunda/">Aksara Sunda</a>',
    '<a href="#semboyan">Samawa</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../bima/">Aksara Bima</a>')
rep('<p class="lead">Ketik dalam huruf Latin, aksara Jawa langsung muncul, lengkap dengan pasangan dan sandhangan. Bisa juga sebaliknya, dari aksara ke Latin.</p>',
    '<p class="lead">Aksara Sumbawa dari Tana Samawa, Sumbawa bagian barat. Ketik dalam huruf Latin, Satera Jontal langsung muncul, lengkap dengan tanda vokal dan tanda pemati. <a href="#belum-unicode">Belum ada di Unicode</a>, jadi situs ini memakai kode aksara Lontara, kerabatnya.</p>')
seg = json.loads(subprocess.check_output(['node', '-e', 'const B=require(%s);console.log(JSON.stringify(B.analisis("Satera Jontal").map(s=>[s.a,s.l])))' % json.dumps(MESIN)]))
spans = ''.join(f'<span data-l="{l}">{a}</span>' if l.strip() else ' ' for a, l in seg)
potong('<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Aksara Jawa di kotak Latin">', '</button>',
       f'<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Satera Jontal di kotak Latin">{spans}</button>')

# ---------------- Alat ----------------
potong('<button type="button" id="tik-swara-hp"', '</button>', '')
potong('        <button type="button" id="tik-swara"', '</button>\n', '')
rep('''<textarea id="latin" spellcheck="false" autocomplete="off">Sugeng rawuh ing tanah Jawa.
Alon-alon waton kelakon.</textarea>''',
    '''<textarea id="latin" spellcheck="false" autocomplete="off">Selamat datang di Tana Samawa.
Sabalong Samalewa.</textarea>''')
rep('<button type="button" id="pb-acak" class="hanya-maju">Paribasan acak</button>', '<button type="button" id="pb-acak" class="hanya-maju">Kata acak</button>')
# Pilihan ragam huruf
rep('      <div class="row contoh" id="contoh" aria-label="Contoh"></div>',
    '      <div class="row contoh" id="contoh" aria-label="Contoh"></div>\n'
    '      <div class="row ragam hanya-maju"><span class="ragam-lbl" id="ragam-lbl">Ragam huruf</span>\n'
    '        <div class="seg" id="ragam" role="group" aria-labelledby="ragam-lbl">\n'
    '          <button type="button" data-ragam="baku" aria-pressed="true" title="Bentuk ja, ra, dan a yang paling umum">Baku</button>\n'
    '          <button type="button" data-ragam="rawi" aria-pressed="false" title="Ano Rawi: bentuk ja, ra, dan a di Sumbawa bagian barat">Ano Rawi</button>\n'
    '          <button type="button" data-ragam="siyop" aria-pressed="false" title="Ano Siyop: bentuk ja dan a di Sumbawa bagian timur">Ano Siyop</button>\n'
    '        </div></div>')
potong('      <p class="cat hanya-balik">Tempel tulisan aksara Jawa di sini.', '</p>\n      <p class="cat hanya-maju">',
       '      <p class="cat hanya-balik">Tempel tulisan Satera Jontal yang disalin dari situs ini (atau teks aksara Lontara). Huruf tanpa tanda vokal dibaca a; ragam Ano Rawi dan Ano Siyop dibaca sama dengan bentuk bakunya.</p>\n      <p class="cat hanya-maju">')
potong('<p class="cat hanya-maju">e = pepet', '</p>',
       f'<p class="cat hanya-maju">Satera Jontal tidak memakai pasangan. Setiap konsonan tanpa vokal diberi <b>tanda pemati</b> <span class="aks">{C_PEMATI}</span>, juga di tengah kata: <b>nti</b> → <span class="aks">{C_NTI}</span>, <b>Sumbawa</b> → <span class="aks">{C_SUMBAWA}</span>. '
       f'<b>e</b>, <b>é</b>, dan e pepet sama-sama memakai tanda e, di depan huruf. '
       f'<b>kh q sy z f dh</b> punya huruf serapan: <b>fajar</b> → <span class="aks">{C_FAJAR}</span>. Angka <b>2</b> sesudah kata menjadi tanda ulang: <b>laki2</b> → <span class="aks">{C_LAKI}</span>. '
       f'Titik dan koma menjadi pallawa <span class="aks">᨞</span>, § menjadi tanda akhir bagian <span class="aks">᨟</span>. Beri petik untuk memisahkan, misalnya <b>tan\'ta</b>. Angka lain tetap 0–9.</p>')
rep(f'<span id="lbl-kanan">Aksara Jawa</span> <span class="aks hanya-maju" aria-hidden="true">ꦲꦏ꧀ꦱꦫ ꦗꦮ</span>',
    f'<span id="lbl-kanan">Satera Jontal</span> <span class="aks hanya-maju" aria-hidden="true">{C_SAMAWA}</span>')
rep('<div id="hasil" class="aks" lang="jv-Java" aria-live="polite"></div>', f'<div id="hasil" class="aks" lang="{LANG}" aria-live="polite"></div>')
rep('<p><b>Mau menulis aksara Jawa di aplikasi lain?</b> Pasang font aksara Jawa, misalnya Noto Sans Javanese, agar pasangannya tampil seperti di sini. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Font Noto</a>',
    '<p><b>Mau menulis Satera Jontal di aplikasi lain?</b> Teks yang disalin memakai kode aksara Lontara. Di perangkat lain tampil sebagai aksara Lontara, atau sebagai Satera Jontal bila font Lawas dipasang. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="fonts/Lawas-Regular.ttf" download>Unduh font Lawas</a>')
rep('title="Tulisan baku: kata disambung tanpa spasi, konsonan akhir kata disambung pasangan"', 'title="Seperti naskah lama: kata disambung tanpa spasi"')
rep('title="Kata dipisah spasi agar mudah dibaca, konsonan akhir kata diberi pangkon"', 'title="Kata dipisah spasi agar mudah dibaca"')
rep("#tik-swara .aks{font-size:18px;line-height:1;margin-left:2px;color:var(--aksen)}\n", '')
rep(".swara-cepat{font-family:'Aksara Sumbawa',sans-serif!important}\n", '')
rep('  #tik-e,#tik-swara,#hapus{display:none}\n  .swara-cepat{min-width:44px;padding:0 8px;font-size:18px}\n', '  #tik-e,#hapus{display:none}\n')

# Skrip alat
rep("  const { alihAksara, analisis, balik, NGLEGENA } = window.AksaraJawa;",
    "  const { alihAksara, analisis, balik, KONS, VOKAL, SERAPAN, RAGAM, A, VIRAMA, PALLAWA, BAGIAN, ULANG, NAMA_VOKAL } = window.AksaraSumbawa;")
s = s.replace("'aksj-'", "'akssj-'")
rep("encodeURIComponent('Alih aksara Jawa')", "encodeURIComponent('Alih aksara Satera Jontal')")
rep("$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Jawa';", "$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Satera Jontal';")
rep("$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Jawa' : 'Tulisan Latin';", "$('lbl-kanan').textContent = a === 'maju' ? 'Satera Jontal' : 'Tulisan Latin';")
rep("    hasil.lang = a === 'maju' ? 'jv-Java' : 'jv';\n    latin.lang = a === 'maju' ? 'jv' : 'jv-Java';",
    "    hasil.lang = a === 'maju' ? 'smw-Bugi' : 'smw';\n    latin.lang = a === 'maju' ? 'smw' : 'smw-Bugi';")
rep("  const CONTOH = ['Sugeng énjing', 'Yogyakarta', 'Surakarta', 'Semarang', 'sastra', 'kraton', 'Indonésia', 'Ajining dhiri dumunung ana ing lathi'];",
    "  const CONTOH = ['Sumbawa', 'Samawa', 'Taliwang', 'Alas', 'Utan', 'Moyo', 'Empang', 'Lunyuk', 'Plampang', 'Seteluk'];")
rep("  setSpasi(ambil('spasi') === 'ya');", """  setSpasi(ambil('spasi') !== 'tidak');
  // Ragam huruf ja, ra, a: Baku, Ano Rawi (Sumbawa barat), Ano Siyop (Sumbawa timur)
  const setRagam = r => {
    window.AksaraSumbawa.setRagam(r);
    r = window.AksaraSumbawa.ragam();
    document.querySelectorAll('#ragam button').forEach(b => b.setAttribute('aria-pressed', b.dataset.ragam === r));
    simpan('ragam', r);
    tulis();
    document.dispatchEvent(new CustomEvent('ragam'));
  };
  document.querySelectorAll('#ragam button').forEach(b => b.addEventListener('click', () => setRagam(b.dataset.ragam)));
  setRagam(ambil('ragam') || 'baku');""")

HURUF_JS = r'''  const tile = (aks, lat, nama, sisipan = lat) =>
    `<button type="button" class="tile" data-s="${sisipan}"><span class="aks">${aks}</span><b>${lat}</b>${nama ? `<small>${nama}</small>` : ''}</button>`;
  const NAMA_K = { ng: 'nga', ny: 'nya', ...SERAPAN };
  const DASAR = ['k', 'g', 'ng', 'p', 'b', 'm', 't', 'd', 'n', 'c', 'j', 'ny', 'y', 'r', 'l', 'w', 's', 'h'];
  const isiHuruf = () => {
    const rg = window.AksaraSumbawa.ragam(), v = RAGAM[rg] || {};
    $('g-wyanjana').innerHTML = DASAR.map(l => tile(KONS[l] + (v[l] || ''), NAMA_K[l] || l + 'a', '')).join('') + tile(A + (v.a || ''), 'a', 'huruf vokal');
  };
  isiHuruf(); document.addEventListener('ragam', isiHuruf);
  $('g-serapan').innerHTML = ['kh', 'q', 'sy', 'z', 'f', 'dh'].map(l => tile(KONS[l], NAMA_K[l], { kh: 'dari ka', q: 'dari ka', sy: 'dari sa', z: 'dari ja', f: 'dari pa, juga v', dh: 'dari da' }[l], NAMA_K[l])).join('');
  $('g-ragam').innerHTML = [['ᨍ', 'ja'], ['ᨑ', 'ra'], ['ᨕ', 'a']].map(([h, l]) =>
    tile(h, l, 'baku', l) + tile(h + '\uFE01', l, 'Ano Rawi', l) + (l === 'ra' ? '' : tile(h + '\uFE02', l, 'Ano Siyop', l))).join('');
  $('g-sandhangan').innerHTML = ['i', 'u', 'e', 'o'].map(v => tile(KONS.k + VOKAL[v], 'k' + v, NAMA_VOKAL[v].replace(/^tanda \S+ ?/, '').replace(/[()]/g, ''))).join('');
  $('g-akhir').innerHTML = tile(KONS.k + VIRAMA, 'k', 'tanda pemati') + tile(PALLAWA, '.', 'pallawa') + tile(BAGIAN, '§', 'akhir bagian') + tile(KONS.k + VOKAL.i + ULANG, 'ki2', 'tanda ulang');
  document.querySelector('.ref').addEventListener('click', e => {
    const b = e.target.closest('.tile'); if (!b || !b.dataset.s) return;
    sisip(b.dataset.s);
  });
'''
potong("  const SANDHANGAN = [['ꦏꦶ', 'ki', 'wulu']", "    sisip((b.closest('#g-swara, #g-murda') ? '^' : '') + b.dataset.s);\n  });\n", HURUF_JS)
rep("$('status').textContent = arah === 'maju' ? 'Tersalin. Pasang font aksara Jawa agar pasangan tampil, atau pakai Buat gambar.' : 'Tersalin';",
    "$('status').textContent = arah === 'maju' ? 'Tersalin dengan kode aksara Lontara. Pasang font Lawas agar tampil sebagai Satera Jontal, atau pakai Buat gambar.' : 'Tersalin';")
potong("  // Aksara gedhé:", "  // Tombol é di atas kotak", "  // Tombol é di atas kotak")

# ---------------- Kata-kata Sumbawa (pengganti paribasan) ----------------
SEMBOYAN_DATA = [
    {'l': 'Sabalong Samalewa', 'a': 'Semboyan Kabupaten Sumbawa, kira-kira berarti membangun bersama secara seimbang dan serasi.',
     's': 'Semboyan Sumbawa'},
    {'l': 'Tana Samawa', 'a': 'Tanah Sumbawa. Orang Sumbawa menyebut dirinya Tau Samawa dan bahasanya Basa Samawa.',
     's': 'Bahasa Sumbawa'},
    {'l': 'Dalam Loka', 'a': 'Istana kayu Kesultanan Sumbawa di Sumbawa Besar, berupa rumah panggung besar yang berdiri di atas puluhan tiang.',
     's': 'Istana'},
    {'l': 'Lawas', 'a': 'Puisi lisan tradisional Sumbawa yang dilantunkan dalam upacara adat dan pergaulan. Satera Jontal masih dipakai untuk menuliskannya.',
     's': 'Sastra lisan'},
    {'l': 'Barapan Kebo', 'a': 'Pacuan kerbau di sawah berlumpur menjelang musim tanam padi.',
     's': 'Tradisi'},
    {'l': 'Kre Alang', 'a': 'Kain tenun songket khas Sumbawa dengan benang emas atau perak.',
     's': 'Tenun Sumbawa'},
]
for k in SEMBOYAN_DATA:
    k['x'] = sj(k['l'])[0]
kartu = '\n'.join(
    f'''    <figure class="kutip" data-i="{i}">
      <blockquote><p class="aks" lang="{LANG}">{html.escape(k['x'])}</p><p class="l" lang="smw">{html.escape(k['l'])}</p></blockquote>
      <p class="arti">{html.escape(k['a'])}</p>
      <figcaption>{html.escape(k['s'])}</figcaption>
      <div class="row"><button type="button" data-aksi="tulis">Tulis di alat</button><button type="button" data-aksi="gambar">Jadikan gambar</button></div>
    </figure>''' for i, k in enumerate(SEMBOYAN_DATA))
SEMBOYAN_HTML = f'''<section class="kt" id="semboyan"><div class="wrap">
  <div class="pb-kepala">
    <p class="kicker"><span class="aks" aria-hidden="true">{SEMBOYAN}</span> Tana Samawa</p>
    <h2>Kata-kata Sumbawa</h2>
    <p class="isi">Semboyan, bahasa, istana, sastra lisan, tradisi, dan tenun Sumbawa, ditulis dalam Satera Jontal. Klik <b>Tulis di alat</b> untuk melihat uraian tiap suku katanya.</p>
  </div>
  <div class="kutip-daftar">
{kartu}
  </div>
</div></section>'''
potong('<section class="pb" id="paribasan"><div class="wrap">', '</div></section>', SEMBOYAN_HTML)

SEMBOYAN_CSS = '''
/* Kata-kata Sumbawa */
.kt{padding:clamp(56px,8vw,96px) 0 clamp(24px,4vw,40px)}
.kutip-daftar{columns:3 300px;column-gap:16px;margin-top:28px}
.kutip{margin:0 0 16px;break-inside:avoid;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px 22px 18px;display:flex;flex-direction:column;gap:10px}
.kutip blockquote{margin:0}
.kutip .aks{font-size:30px;line-height:1.8;color:var(--aks);margin:0;overflow-wrap:anywhere}
.kutip .l{font:italic 400 19px/1.45 var(--serif);color:var(--ink);margin:6px 0 0}
.kutip .arti{margin:0;color:var(--soft);font-size:15px}
.kutip figcaption{font-size:13px;color:var(--aksen);font-weight:600}
.kutip .row{margin-top:auto;padding-top:6px}
/* Ragam huruf */
.row.ragam{align-items:center;gap:10px;margin-top:10px}
.ragam-lbl{font-size:14px;color:var(--soft)}
'''
rep('/* Arah & uraian */', SEMBOYAN_CSS + '\n/* Arah & uraian */')

SEMBOYAN_JS = '''<script>
{
  // Kata-kata Sumbawa: tulis ke alat atau jadikan gambar
  const { alihAksara } = window.AksaraSumbawa;
  const $ = id => document.getElementById(id);
  const DATA = %s;
  const isi = t => { const l = $('latin'); if ($('arah-balik').getAttribute('aria-pressed') === 'true') $('arah-maju').click(); l.value = t; l.dispatchEvent(new Event('input', { bubbles: true })); };
  const segarkan = () => {
    const spasi = $('m-spasi').getAttribute('aria-pressed') === 'true';
    document.querySelectorAll('.kutip').forEach(f => { f.querySelector('.aks').textContent = alihAksara(DATA[f.dataset.i], { spasi }); });
  };
  ['m-spasi', 'm-rapat'].forEach(id => $(id).addEventListener('click', segarkan));
  document.addEventListener('ragam', segarkan);
  segarkan();
  document.querySelector('.kutip-daftar').addEventListener('click', e => {
    const b = e.target.closest('button[data-aksi]'); if (!b) return;
    const t = DATA[b.closest('.kutip').dataset.i];
    if (b.dataset.aksi === 'tulis') { isi(t); $('alat').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
    else { window.editorAksara?.muat(t, { pasangan: true, spasi: $('m-spasi').getAttribute('aria-pressed') === 'true' }); $('gambar').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  });
  // Tombol "Kata acak" di alat alih aksara
  $('pb-acak').addEventListener('click', () => isi(DATA[Math.floor(Math.random() * DATA.length)]));
}
</script>''' % json.dumps([k['l'] for k in SEMBOYAN_DATA], ensure_ascii=False)
potong('<script>\n{\n  // Lorem ipsum paribasan Jawa', '</script>', SEMBOYAN_JS)

# ---------------- Huruf ----------------
HURUF_HTML = f'''<section class="ref" id="huruf"><div class="wrap">
  <div class="judul">
    <h2>Huruf dan tanda Satera Jontal</h2>
    <span class="aks" aria-hidden="true">{JUDUL}</span>
    <p class="cat">Klik huruf untuk menambahkannya ke kotak Latin.</p>
    <p class="cat">Bentuk huruf diambil dari font SateraJontal 2 karya Ridwan Maulana (Writing Tradition Project). Kodenya kode Unicode Bugis (Lontara), karena Satera Jontal belum ada di Unicode.</p>
  </div>
  <h3>Huruf <span class="aks" aria-hidden="true">{HURUF_A}</span><small>18 huruf dasar yang berbunyi a, ditambah huruf a untuk vokal di awal suku kata</small></h3>
  <div class="grid" id="g-wyanjana"></div>
  <h3>Huruf serapan <span class="aks" aria-hidden="true">{SERAPAN_A}</span><small>untuk kata serapan, terutama dari bahasa Arab</small></h3>
  <div class="grid" id="g-ngimbang"></div>
  <h3>Ragam huruf<small>ja, ra, dan a punya bentuk lain di Sumbawa barat (Ano Rawi) dan timur (Ano Siyop)</small></h3>
  <div class="grid" id="g-ragam"></div>
  <h3>Tanda vokal <span class="aks" aria-hidden="true">{TANDA_A}</span><small>i di atas, u di bawah, e di depan, o di belakang</small></h3>
  <div class="grid" id="g-sandhangan"></div>
  <h3>Tanda pemati dan tanda baca <span class="aks" aria-hidden="true">{AKHIR_A}</span><small>pemati vokal, pallawa, akhir bagian, dan tanda ulang</small></h3>
  <div class="grid" id="g-akhir"></div>
</div></section>'''.replace('id="g-ngimbang"', 'id="g-serapan"')
potong('<section class="ref" id="huruf"><div class="wrap">', '</div></section>', HURUF_HTML)

# ---------------- Tanya jawab ----------------
A_ = lambda t: f'<span class="aks" lang="{LANG}">{t}</span>'
SUMBER_HTML = ('Sumber: A. Pandey, <a href="https://www.unicode.org/L2/L2016/16096-sumbawa.pdf">Representing Sumbawa in Unicode</a> (L2/16-096, 2016); '
               'A. Shiohara, <i>The Satera Jontal Script in the Sumbawa District in Eastern Indonesia</i> (2014); '
               'A. Hijaz HM, <i>Belajar Baca Tulis Satera Jontal</i> (Dinas Pendidikan Kabupaten Sumbawa, 2003).')
FAQ = [
    ('Apa itu Satera Jontal?',
     'Satera Jontal adalah aksara tradisional untuk menulis bahasa Sumbawa (Basa Samawa), bahasa orang Sumbawa di Pulau Sumbawa bagian barat, Nusa Tenggara Barat. Satera berarti tulisan dan jontal berarti daun lontar, tempat aksara ini dulu digoreskan. Satera Jontal berkerabat dekat dengan aksara Lontara dari Sulawesi Selatan dan termasuk keluarga aksara Brahmi. Sekarang aksara ini diajarkan di sekolah sebagai muatan lokal, dipakai untuk menulis lawas (puisi lisan Sumbawa), dan muncul di papan nama jalan di Sumbawa Besar.',
     'Satera Jontal adalah aksara tradisional untuk menulis bahasa Sumbawa (<i>Basa Samawa</i>), bahasa orang Sumbawa di Pulau Sumbawa bagian barat, Nusa Tenggara Barat. <i>Satera</i> berarti tulisan dan <i>jontal</i> berarti daun lontar, tempat aksara ini dulu digoreskan. Satera Jontal berkerabat dekat dengan aksara <a href="../lontara/">Lontara</a> dari Sulawesi Selatan dan termasuk keluarga aksara Brahmi; aksara <a href="../bima/">Bima</a> di Sumbawa bagian timur juga kerabatnya. Sekarang aksara ini diajarkan di sekolah sebagai muatan lokal, dipakai untuk menulis <i>lawas</i> (puisi lisan Sumbawa), dan muncul di papan nama jalan di Sumbawa Besar.'),
    ('Kenapa Satera Jontal belum ada di Unicode?',
     'Unicode adalah standar huruf komputer. Pandey (2016, L2/16-096) menjelaskan bahwa Satera Jontal adalah perluasan aksara Bugis dan mengusulkan huruf khususnya dimasukkan ke blok baru Buginese Extensions, tetapi usulan resminya belum disetujui. Karena itu situs ini menulis Satera Jontal dengan kode Unicode Bugis (Lontara). Huruf yang sama atau hanya beda bentuk memakai kode Bugis-nya, tanda pemati memakai kode tanda pepet Bugis yang tidak dipakai bahasa Sumbawa, dan huruf serapan serta ragam huruf memakai huruf dasar ditambah pemilih variasi (variation selector), sehingga di tempat lain tetap terbaca sebagai huruf dasarnya. Font Lawas buatan situs ini menampilkan semuanya dengan bentuk Satera Jontal. Teks yang disalin ke tempat lain tampil sebagai aksara Lontara.',
     'Unicode adalah standar huruf komputer. Pandey (2016, L2/16-096) menjelaskan bahwa Satera Jontal adalah perluasan aksara Bugis dan mengusulkan huruf khususnya dimasukkan ke blok baru <i>Buginese Extensions</i>, tetapi usulan resminya belum disetujui. Karena itu situs ini menulis Satera Jontal dengan <b>kode Unicode Bugis (Lontara)</b>. Huruf yang sama atau hanya beda bentuk memakai kode Bugis-nya, <b>tanda pemati</b> memakai kode tanda pepet Bugis yang tidak dipakai bahasa Sumbawa, dan <b>huruf serapan</b> serta <b>ragam huruf</b> memakai huruf dasar ditambah pemilih variasi (<i>variation selector</i>), sehingga di tempat lain tetap terbaca sebagai huruf dasarnya, misalnya qa sebagai ka. Font <b>Lawas</b> buatan situs ini menampilkan semuanya dengan bentuk Satera Jontal. Teks yang disalin ke tempat lain tampil sebagai aksara Lontara. Untuk dibagikan dengan bentuk Satera Jontal, jadikan gambar dengan <a href="#gambar">editor gambar</a>, atau <a href="fonts/Lawas-Regular.ttf" download>unduh font Lawas</a>.<br><small>' + SUMBER_HTML + '</small>'),
    ('Bagaimana cara mengubah tulisan Latin ke Satera Jontal?',
     'Ketik atau tempel tulisan Latin di kotak alih aksara. Satera Jontal langsung muncul di sebelahnya. Sorot atau sentuh suku kata untuk melihat uraiannya, misalnya sum pada Sumbawa = sa + tanda u + ma mati + tanda pemati. Untuk arah sebaliknya, pilih Aksara → Latin.',
     f'Ketik atau tempel tulisan Latin di <a href="#alat">kotak alih aksara</a>. Satera Jontal langsung muncul di sebelahnya. Sorot atau sentuh suku kata untuk melihat uraiannya, misalnya <i>sum</i> pada <i>Sumbawa</i> {A_(C_SUMBAWA)} = sa + tanda u + ma mati + tanda pemati. Untuk arah sebaliknya, pilih <b>Aksara → Latin</b>.'),
    ('Bagaimana tanda vokal dan tanda pemati ditulis?',
     'Setiap huruf Satera Jontal berbunyi a. Tanda i berupa titik di atas huruf, tanda u titik di bawah, tanda e garis miring di depan huruf, dan tanda o garis miring di belakang huruf; e, é, dan e pepet memakai tanda yang sama. Vokal di awal suku kata ditulis dengan huruf a ditambah tanda vokal, misalnya ia. Konsonan tanpa vokal diberi tanda pemati berupa centang kecil di atas huruf, di akhir maupun di tengah kata, misalnya lawas dan Sumbawa. Tidak ada pasangan dan tidak ada huruf gugus sengau.',
     f'Setiap huruf Satera Jontal berbunyi a. Tanda <b>i</b> berupa titik di atas huruf, tanda <b>u</b> titik di bawah, tanda <b>e</b> garis miring di depan huruf, dan tanda <b>o</b> garis miring di belakang huruf; e, é, dan e pepet memakai tanda yang sama. Vokal di awal suku kata ditulis dengan huruf a ditambah tanda vokal: <i>ia</i> {A_(C_IA)}. Konsonan tanpa vokal diberi <b>tanda pemati</b> berupa centang kecil di atas huruf, di akhir maupun di tengah kata: <i>lawas</i> {A_(C_LAWAS)}, <i>Sumbawa</i> {A_(C_SUMBAWA)}. Tidak ada pasangan dan tidak ada huruf gugus sengau.'),
    ('Apa itu ragam Ano Rawi dan Ano Siyop?',
     'Huruf ja, ra, dan a punya bentuk lain menurut daerah. Ano Rawi (Sumbawa bagian barat) menulis ja seperti huruf w berekor, ra seperti angka 7, dan a seperti angka 3. Ano Siyop (Sumbawa bagian timur) menulis ja seperti huruf d dan a sebagai titik besar; ra-nya sama dengan bentuk baku. Pilih ragam di bawah kotak Latin. Teks yang disalin tetap terbaca sebagai ja, ra, dan a biasa.',
     'Huruf <b>ja</b>, <b>ra</b>, dan <b>a</b> punya bentuk lain menurut daerah. <b>Ano Rawi</b> (Sumbawa bagian barat) menulis ja seperti huruf w berekor, ra seperti angka 7, dan a seperti angka 3. <b>Ano Siyop</b> (Sumbawa bagian timur) menulis ja seperti huruf d dan a sebagai titik besar; ra-nya sama dengan bentuk baku. Pilih ragam di bawah <a href="#alat">kotak Latin</a>, atau lihat semuanya di <a href="#huruf">daftar huruf</a>. Teks yang disalin tetap terbaca sebagai ja, ra, dan a biasa.'),
    ('Dari mana bentuk huruf di situs ini?',
     'Bentuk hurufnya berasal dari font SateraJontal 2 karya Ridwan Maulana (Writing Tradition Project), yang dirilis dengan lisensi SIL Open Font License 1.1. Font aslinya menaruh aksara di slot huruf Latin. Situs ini memindahkannya ke kode Unicode Bugis (Lontara) sesuai usulan L2/16-096 (Pandey 2016), memakai pemilih variasi untuk huruf serapan dan ragam daerah, menambahkan penempatan tanda vokal otomatis, serta menambahkan pallawa dan tanda akhir bagian. Karena nama SateraJontal2Family dicadangkan untuk font aslinya, font turunan ini diberi nama Lawas. Bentuk huruf bisa sedikit berbeda antarbuku dan antardaerah, jadi bentuk di sini adalah salah satu versi. Nama font diambil dari lawas, puisi lisan Sumbawa. Font ini berlisensi SIL Open Font License 1.1.',
     'Bentuk hurufnya berasal dari <b>font SateraJontal 2 karya Ridwan Maulana</b> (<a href="https://bit.ly/Font_MenulisTradisi">Writing Tradition Project</a>), yang dirilis dengan lisensi SIL Open Font License 1.1. Font aslinya menaruh aksara di slot huruf Latin. Situs ini memindahkannya ke kode Unicode Bugis (Lontara) sesuai usulan <a href="https://www.unicode.org/L2/L2016/16096-sumbawa.pdf">L2/16-096</a> (Pandey 2016), memakai pemilih variasi untuk huruf serapan dan ragam daerah, menambahkan penempatan tanda vokal otomatis, serta menambahkan pallawa dan tanda akhir bagian. Karena nama <i>SateraJontal2Family</i> dicadangkan untuk font aslinya, font turunan ini diberi nama <b>Lawas</b>. Bentuk huruf bisa sedikit berbeda antarbuku dan antardaerah, jadi bentuk di sini adalah salah satu versi. Nama font diambil dari <i>lawas</i>, puisi lisan Sumbawa. Font ini berlisensi SIL Open Font License 1.1.'),
    ('Apakah Satera Jontal punya angka dan tanda baca?',
     'Satera Jontal tidak punya angka sendiri, jadi angka di alat ini tetap 0–9. Titik, koma, dan tanda baca sejenis ditulis dengan pallawa, § menjadi tanda akhir bagian, dan angka 2 sesudah kata menjadi tanda ulang, misalnya laki2.',
     f'Satera Jontal tidak punya angka sendiri, jadi angka di alat ini tetap 0–9. Titik, koma, dan tanda baca sejenis ditulis dengan <b>pallawa</b> {A_("᨞")}, § menjadi <b>tanda akhir bagian</b> {A_("᨟")}, dan angka 2 sesudah kata menjadi <b>tanda ulang</b>: <i>laki2</i> {A_(C_LAKI)}.'),
    ('Apakah alih aksara Satera Jontal ini gratis dan aman?',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.'),
]
PEMBUAT_TANYA = 'Siapa yang membuat alih aksara Satera Jontal ini?'
PEMBUAT_TEKS = 'Situs ini dibuat oleh Mahesa Muhammad Elba, yang juga membuat alih aksara Sunda, Jawa, Kawi, Bali, Batak, Rejang, Lontara, Burung, Jawi, Minangkabau, Pallawa, Incung, Bima, Kanayatn, dan Bilang-bilang, serta font Sunda Pasangan, Tambo Alam, Yupa, Sangaji Kai, dan Adil Talino.'

daftar = []
for i, (q, _, h) in enumerate(FAQ):
    idnya = ' id="belum-unicode"' if i == 1 else ''
    daftar.append(f'''    <details{idnya}{' open' if i in (0, 1) else ''}>
      <summary><h3>{q}</h3></summary>
      <p>{h}</p>
    </details>''')
lama_pembuat = re.search(r'    <details>\n      <summary><h3>Siapa yang membuat alih aksara Jawa ini\?</h3></summary>.*?</details>', s, re.S).group(0)
baru_pembuat = lama_pembuat.replace('Siapa yang membuat alih aksara Jawa ini?', PEMBUAT_TANYA).replace(
    'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di',
    'yang juga membuat alih aksara <a href="../sunda/">Sunda</a>, <a href="../jawa/">Jawa</a>, <a href="../kawi/">Kawi</a>, <a href="../bali/">Bali</a>, <a href="../batak/">Batak</a>, <a href="../rejang/">Rejang</a>, <a href="../lontara/">Lontara</a>, <a href="../burung/">Burung</a>, <a href="../jawi/">Jawi</a>, <a href="../minang/">Minangkabau</a>, <a href="../pallawa/">Pallawa</a>, <a href="../incung/">Incung</a>, <a href="../bima/">Bima</a>, <a href="../kanayatn/">Kanayatn</a>, dan <a href="../bilang/">Bilang-bilang</a>, serta font')
assert baru_pembuat != lama_pembuat
TANYA_HTML = f'''<section class="tanya" id="tanya"><div class="wrap">
  <div class="judul">
    <h2>Tanya jawab seputar Satera Jontal</h2>
    <span class="aks" aria-hidden="true">{TANYA_A}</span>
  </div>
  <div class="daftar-tanya">
{chr(10).join(daftar)}
{baru_pembuat}
  </div>
</div></section>'''
potong('<section class="tanya" id="tanya"><div class="wrap">', '</div></section>', TANYA_HTML)
rep('</body>', '''<script>
{
  const buka = () => { if (location.hash === '#belum-unicode') document.getElementById('belum-unicode').open = true; };
  addEventListener('hashchange', buka); buka();
  document.addEventListener('click', e => { if (e.target.closest('a[href="#belum-unicode"]')) document.getElementById('belum-unicode').open = true; });
}
</script>
</body>''')

# JSON-LD
ld_awal = s.index('<script type="application/ld+json">') + len('<script type="application/ld+json">')
ld_akhir = s.index('</script>', ld_awal)
ld = json.loads(s[ld_awal:ld_akhir])
for node in ld['@graph']:
    if node['@type'] == 'Person':
        node['url'] = 'https://aksara.terus.in/sumbawa/'; node['image'] = 'https://aksara.terus.in/sumbawa/ikon/mahesa.jpg'
    if node['@type'] == 'WebApplication':
        node['@id'] = 'https://aksara.terus.in/sumbawa/#aplikasi'; node['name'] = 'Alih Aksara Satera Jontal'
        node['url'] = 'https://aksara.terus.in/sumbawa/'; node['description'] = DESK; node['image'] = 'https://aksara.terus.in/sumbawa/og.png'
        node['featureList'] = ['Alih aksara Latin ke Satera Jontal (aksara Sumbawa)', 'Alih aksara Satera Jontal ke Latin', 'Tanda vokal dan tanda pemati',
                               'Huruf serapan kha, qa, sya, za, fa, dha', 'Ragam huruf Ano Rawi dan Ano Siyop', 'Uraian tiap suku kata', 'Editor gambar Satera Jontal', 'Kata-kata Sumbawa', 'Font Lawas (turunan font SateraJontal 2 karya Ridwan Maulana)']
    if node['@type'] == 'FAQPage':
        node['@id'] = 'https://aksara.terus.in/sumbawa/#tanya'
        node['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': t}} for q, t, _ in FAQ] + [
            {'@type': 'Question', 'name': PEMBUAT_TANYA, 'acceptedAnswer': {'@type': 'Answer', 'text': PEMBUAT_TEKS}}]
s = s[:ld_awal] + '\n' + json.dumps(ld, ensure_ascii=False, indent=1) + '\n' + s[ld_akhir:]

# ---------------- Footer ----------------
rep('<div class="pamit aks" lang="jv-Java">ꦩꦠꦸꦂ ꦤꦸꦮꦸꦤ꧀<small>Matur nuwun</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>',
    f'<div class="pamit aks" lang="{LANG}">{TERIMA}<small>Terima kasih</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>')
rep('Aksara Jawa di halaman ini ditampilkan dengan font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Noto Sans Javanese</a> (SIL Open Font License 1.1).\n    Ingin menulis aksara lain? Buka <a href="../sunda/">alih aksara Sunda</a>, <a href="../kawi/">alih aksara Kawi</a>, <a href="../bali/">alih aksara Bali</a>, <a href="../batak/">alih aksara Batak</a>, <a href="../rejang/">alih aksara Rejang</a>, <a href="../lontara/">alih aksara Lontara</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.',
    'Satera Jontal di halaman ini ditampilkan dengan font <a href="fonts/Lawas-Regular.ttf" download>Lawas</a>, turunan font SateraJontal 2 karya Ridwan Maulana (SIL Open Font License 1.1), dengan kode Unicode Bugis (Lontara).\n    Ingin menulis aksara lain? Buka alih aksara <a href="../bima/">Bima</a>, <a href="../lontara/">Lontara</a>, <a href="../sunda/">Sunda</a>, <a href="../jawa/">Jawa</a>, <a href="../kawi/">Kawi</a>, <a href="../bali/">Bali</a>, <a href="../batak/">Batak</a>, <a href="../rejang/">Rejang</a>, <a href="../burung/">Burung</a>, <a href="../jawi/">Jawi</a>, <a href="../minang/">Minangkabau</a>, <a href="../pallawa/">Pallawa</a>, <a href="../incung/">Incung</a>, <a href="../kanayatn/">Kanayatn</a>, <a href="../bilang/">Bilang-bilang</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.')
rep('<small class="kredit">Font Noto Sans Javanese © The Noto Project Authors, SIL Open Font License 1.1.</small>',
    '<small class="kredit">Font Lawas: turunan font SateraJontal 2 © 2018–2023 Ridwan Maulana (Writing Tradition Project), diubah oleh Mahesa Muhammad Elba, SIL Open Font License 1.1.</small>')
s = s.replace('Tulis%20aksara%20Jawa%20lengkap%20dengan%20pasangannya', 'Tulis%20Satera%20Jontal%2C%20aksara%20Sumbawa')
s = s.replace('aksara.terus.in%2Fjawa%2F', 'aksara.terus.in%2Fsumbawa%2F')

# ---------------- Editor gambar ----------------
s = s.replace('AksaraJawa', 'AksaraSumbawa')
rep('<p class="isi">Teks yang disalin ke WhatsApp atau Instagram biasanya kehilangan pasangannya.', '<p class="isi">Di WhatsApp atau Instagram, teks yang disalin tampil sebagai aksara Lontara atau kotak-kotak. Agar tetap berbentuk Satera Jontal,')
rep('Agar tetap berbentuk Satera Jontal, Jadikan gambar saja:', 'Agar tetap berbentuk Satera Jontal, jadikan gambar:')
rep("garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: r.t.replace(/\\^/g, ''), font: huruf(r) })),",
    "garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: AksaraSumbawa.latinRapi(r.t), font: huruf(r) })),")
rep("src: 'Sugeng rawuh', jenis: 'aksara'", "src: 'Samawa', jenis: 'aksara'")
rep("st.lapis.push(lapisBaru({ src: 'Sugeng rawuh',", "st.lapis.push(lapisBaru({ src: 'Tana Samawa',")
rep("lapisBaru({ src: 'Alon-alon\\nwaton kelakon.', jenis: 'dua', ukuran: 96, ukuranLatin: 34, y: .46 })",
    "lapisBaru({ src: 'Sabalong\\nSamalewa', jenis: 'dua', ukuran: 96, ukuranLatin: 32, y: .46 })")
rep("pasangan: true, spasi: false, manual: false", "pasangan: true, spasi: true, manual: false")
rep("  const HURUF_POLA = 'ꦲꦤꦕꦫꦏꦢꦠꦱꦮꦭꦥꦝꦗꦪꦚꦩꦒꦧꦛꦔ';", "  const HURUF_POLA = 'ᨀᨁᨂᨄᨅᨆᨈᨉᨊᨌᨍᨎᨐᨑᨒᨓᨔᨕᨖ';")
s = s.replace("measureText('ꦗ')", f"measureText('{KA}')").replace("ctx.fillText('ꦗ',", f"ctx.fillText('{KA}',")
rep("const KETERANGAN = 'Ditulis dengan aksara Jawa di aksara.terus.in/jawa';", "const KETERANGAN = 'Ditulis dengan Satera Jontal di aksara.terus.in/sumbawa';")
rep("document.fonts.load('400 100px \"Aksara Sumbawa\"', 'ꦗꦮ'),", f"document.fonts.load('400 100px \"Aksara Sumbawa\"', '{KA}'),")
rep("document.fonts.load('700 100px \"Aksara Sumbawa\"', 'ꦗ'),", f"document.fonts.load('700 100px \"Aksara Sumbawa\"', '{KA}'),")
rep('<button type="button" id="g-tik-swara" class="aks" title="Aksara murda/swara untuk kata ini" aria-label="Tulis kata ini dengan aksara murda atau swara">ꦄ</button>', '')
potong("  $('g-tik-swara').addEventListener('click',", "\n", '')
# Gambar ulang saat ragam huruf diganti
rep("  window.editorAksara.tataTeks = tataTeks;", "  window.editorAksara.tataTeks = tataTeks;\n  document.addEventListener('ragam', () => gambar());")

# Sisa: judul, teks umum
s = s.replace('Alih aksara Jawa', 'Alih aksara Satera Jontal').replace('alih aksara Jawa ini', 'alih aksara Satera Jontal ini')
s = s.replace('* https://aksara.terus.in/jawa', '* https://aksara.terus.in/sumbawa')
s = s.replace('aksara Jawa', 'Satera Jontal').replace('Aksara Jawa', 'Satera Jontal')
s = s.replace('Satera Jontal <a href="../jawa/">', 'aksara <a href="../jawa/">')
s = s.replace('lang="jv-Java"', f'lang="{LANG}"')

# Pemenggalan baris di editor: konsonan bertanda pemati menempel ke suku kata sebelumnya
rep('const LEKAT = /[\\uA9C0\\u{11F42}\\u{11F02}]/u;', 'const LEKAT = /\\u1A1B/u;')
rep('&& !LEKAT.test(akhir)) kata.push(', '&& !LEKAT.test(g)) kata.push(')

rep('<span class="aks" aria-hidden="true">ꦒꦩ꧀ꦧꦂ</span> Bagikan ke media sosial', f'<span class="aks" aria-hidden="true">{GAMBAR_A}</span> Bagikan ke media sosial')
rep("'%cꦲꦏ꧀ꦱꦫ ꦗꦮ%c", f"'%c{JUDUL}%c")
rep('/* Paribasan */', '/* Kepala bagian semboyan */')
sisa = re.findall('[ꦀ-꧎꧐-꧟]+', s)
assert not sisa, ('masih ada aksara Jawa', sisa[:10])
import motif
rep('h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}',
    'h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}\nh3 .aks{flex-shrink:0}\n@media (max-width:640px){h3:has(small){flex-wrap:wrap;row-gap:4px}h3 small{flex-basis:100%;margin-left:0}}')
s = motif.pasang(s, 'sumbawa', '#2a1418')
rep('.lead{', '.lead a{color:var(--aksen)}\n.lead{')
# Kalimat pembuat diseragamkan: tidak mendaftar aksara satu per satu agar tidak usang setiap ada aksara baru
def _seragam_pembuat(s):
    import re as _re
    return _re.sub(r'yang juga membuat .*?\.(?=[\s"<])', lambda m: ('yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di <a href="/">aksara.terus.in</a>.' if '<' in m.group(0) else 'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di aksara.terus.in.'), s)

# Tautan ke halaman Belajar
rep('<li class="teks"><a href="dokumen/">Dokumen</a></li>', '<li class="teks"><a href="dokumen/">Dokumen</a></li><li class="teks"><a href="belajar/">Belajar</a></li>')
rep('<a href="#tanya">Tanya jawab</a><a class="ganti-basa"', '<a href="#tanya">Tanya jawab</a><a href="belajar/">Belajar</a><a class="ganti-basa"')
rep('Klik huruf untuk menambahkannya ke kotak Latin.</p>', 'Klik huruf untuk menambahkannya ke kotak Latin.</p>' + '\n    <p class="cat">Ingin belajar dari dasar? Ikuti <a href="belajar/">4 pelajaran Satera Jontal</a>, lengkap dengan latihan.</p>')
s = _seragam_pembuat(s)
open(TUJUAN, 'w').write(s)
import versi
versi.pasang()
print('selesai', len(s))
