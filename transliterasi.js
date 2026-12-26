/*!
 * Alih aksara Satera Jontal: mesin alih aksara Latin ⇄ Satera Jontal (aksara Sumbawa)
 * © 2026 Mahesa Muhammad Elba
 * https://aksara.terus.in/sumbawa
 */
// Satera Jontal belum ada di Unicode. Menurut Pandey (2016, L2/16-096) aksara ini perluasan aksara Bugis,
// jadi situs ini menulisnya dengan kode Unicode Bugis/Lontara (U+1A00–U+1A1F) dan font Lawas menampilkannya
// dengan bentuk Satera Jontal. Tanda pemati memakai kode tanda pepet Bugis (U+1A1B). Huruf serapan memakai
// huruf dasar + pemilih variasi: kha = ka+FE00, qa = ka+FE01, sya = sa+FE00, za = ja+FE00, fa = pa+FE00,
// dha = da+FE00. Ragam huruf ja, ra, a: Ano Rawi (barat) = +FE01, Ano Siyop (timur) = ja/a +FE02.
// Struktur: huruf dasar berbunyi a; tanda vokal i (atas), u (bawah), e (depan), o (belakang). e, é, dan e pepet
// memakai tanda yang sama. Tidak ada pasangan dan tidak ada huruf gugus sengau: setiap konsonan tanpa vokal
// diberi tanda pemati, misalnya nti = na mati + ti. Vokal di awal suku kata memakai huruf a + tanda vokal.
// Titik, koma, dan sejenisnya menjadi pallawa ᨞; § = tanda akhir bagian; angka 2 sesudah kata = tanda ulang ꧏ.
(function (root) {
  const VS1 = '\uFE00', VS2 = '\uFE01', VS3 = '\uFE02';
  const KONS = {
    k: 'ᨀ', g: 'ᨁ', ng: 'ᨂ', p: 'ᨄ', b: 'ᨅ', m: 'ᨆ', t: 'ᨈ', d: 'ᨉ', n: 'ᨊ',
    c: 'ᨌ', j: 'ᨍ', ny: 'ᨎ', y: 'ᨐ', r: 'ᨑ', l: 'ᨒ', w: 'ᨓ', s: 'ᨔ', h: 'ᨖ',
    kh: 'ᨀ' + VS1, q: 'ᨀ' + VS2, sy: 'ᨔ' + VS1, z: 'ᨍ' + VS1, f: 'ᨄ' + VS1, dh: 'ᨉ' + VS1
  };
  const SERAPAN = { kh: 'kha', q: 'qa', sy: 'sya', z: 'za', f: 'fa', dh: 'dha' };
  const A = 'ᨕ', VIRAMA = 'ᨛ', PALLAWA = '᨞', BAGIAN = '᨟', ULANG = 'ꧏ';
  const VOKAL = { i: 'ᨗ', u: 'ᨘ', e: 'ᨙ', 'é': 'ᨙ', o: 'ᨚ', a: '' };
  const AKHIR = {};
  const NAMA_VOKAL = { i: 'tanda i (titik di atas)', u: 'tanda u (titik di bawah)', e: 'tanda e (di depan)', 'é': 'tanda e (di depan)', o: 'tanda o (di belakang)' };
  const NAMA_AKHIR = {};
  const NAMA_KONS = { ng: 'nga', ny: 'nya', ...SERAPAN };
  const namaKons = x => NAMA_KONS[x] || x + 'a';

  // Ragam huruf ja, ra, a: baku (bentuk umum), rawi (Ano Rawi, Sumbawa barat), siyop (Ano Siyop, Sumbawa timur)
  const RAGAM = {
    baku: {},
    rawi: { j: VS2, r: VS2, a: VS2 },
    siyop: { j: VS3, a: VS3 }
  };
  let ragam = 'baku';
  const setRagam = r => { ragam = RAGAM[r] ? r : 'baku'; };
  const huruf = (x, rg) => KONS[x] + ((RAGAM[rg] || {})[x] || '');
  const hurufA = rg => A + ((RAGAM[rg] || {}).a || '');

  const TOKEN = /\^|ng|ny|kh|sy|dh|[aiueéo]|[bcdfghjklmnpqrstvwxyz]|[0-9]+|§|[.,;:!?]+|[\s\S]/g;
  const isV = x => x in VOKAL;
  const isK = x => x in KONS;

  function siapkan(teks) {
    return String(teks).normalize('NFC').toLowerCase()
      .replace(/(?<=^|[\s\p{L}'^])\.e/gu, 'é')
      .replace(/[èêēëĕə]/g, 'e').replace(/[ôō]/g, 'o').replace(/[āàâ]/g, 'a').replace(/[īìî]/g, 'i').replace(/[ūùû]/g, 'u')
      .replace(/[’‘`]/g, "'")
      .replace(/x/g, 'ks').replace(/v/g, 'f');
  }
  const latinRapi = t => t.replace(/[\^§]/g, '');

  // Memecah teks menjadi suku kata aksara: [{a: aksara, l: bacaan Latin, k: keterangan}]
  function analisisInti(teks, { spasi = true, ragam: rg = ragam } = {}) {
    let t = siapkan(teks).match(TOKEN) || [];
    if (!spasi) t = t.filter(x => !(x === ' ' || x === '\t' || x === ' ' || x === '-'));
    const seg = [];
    let cur = null, mati = false, sesudahVokal = false, sesudahHuruf = false;
    const baru = (a, l, k) => { cur = { a, l, k: [k] }; seg.push(cur); };
    const tambah = (a, l, k) => { cur.a += a; cur.l += l; if (k) cur.k.push(k); };
    const tutup = () => { if (mati) { tambah(VIRAMA, '', 'tanda pemati'); mati = false; } };
    const namaHuruf = x => (x in SERAPAN ? `huruf serapan ${namaKons(x)}` : namaKons(x)) + ((RAGAM[rg] || {})[x] ? ` (ragam ${rg === 'rawi' ? 'Ano Rawi' : 'Ano Siyop'})` : '');

    for (let i = 0; i < t.length; i++) {
      const x = t[i], lanjut = t[i + 1];
      if (x === '^') continue;

      if (isV(x)) {
        if (mati) {
          tambah(VOKAL[x], x, VOKAL[x] ? NAMA_VOKAL[x] : '');
          mati = false;
        } else {
          const ha = (RAGAM[rg] || {}).a ? ` (ragam ${rg === 'rawi' ? 'Ano Rawi' : 'Ano Siyop'})` : '';
          baru(hurufA(rg) + VOKAL[x], x, x === 'a' ? 'huruf a' + ha : `huruf a${ha} + ${NAMA_VOKAL[x]}`);
        }
        sesudahVokal = true; sesudahHuruf = true;
        continue;
      }

      if (isK(x)) {
        if (sesudahVokal && cur && !isV(lanjut)) {                          // konsonan akhir suku kata
          tambah(huruf(x, rg) + VIRAMA, x, `${namaHuruf(x)} mati + tanda pemati`);
          sesudahVokal = false; sesudahHuruf = true;
          continue;
        }
        if (mati) tutup();
        baru(huruf(x, rg), x, namaHuruf(x));
        mati = true; sesudahVokal = false; sesudahHuruf = true;
        continue;
      }

      tutup();
      sesudahVokal = false;
      if (x === "'") { sesudahHuruf = false; continue; }
      if (x === '2' && sesudahHuruf) seg.push({ a: ULANG, l: '2', k: ['tanda ulang'] });
      else if (x === '§') seg.push({ a: BAGIAN, l: '§', k: ['tanda akhir bagian'] });
      else if (/^[.,;:!?]+$/.test(x)) seg.push({ a: PALLAWA, l: x, k: ['pallawa (tanda baca)'] });
      else seg.push({ a: x, l: x, k: /^[0-9]+$/.test(x) ? ['angka (Satera Jontal tidak punya angka sendiri)'] : [] });
      cur = null; sesudahHuruf = false;
    }
    tutup();
    return seg.map(s => ({ a: s.a, l: s.l, k: s.k.filter(Boolean).join(' + ') }));
  }

  // Tulis sesuai ucapan (pilihan, bawaannya mati): dua vokal yang bertemu disambung bunyi peluncur seperti
  // ucapannya: i/é + vokal disisipi y (setiap → setiyap, siapa → siyapa), u/o + vokal disisipi w
  // (keluarga → keluwarga, doa → dowa). Pilihan diatur dengan aturUcapan(true) atau opsi { ucapan: true }.
  let ucapanAktif = false;
  const aturUcapan = v => (ucapanAktif = !!v);
  function sesuaiUcapan(teks) {
    return String(teks).normalize('NFC')
      .replace(/([iīIĪ])(?=[aeouéèêĕāōAEOUÉÈÊĔĀŌ])/gu, '$1y')
      .replace(/([éèÉÈ])(?=[aouāōAOU])/gu, '$1y')
      .replace(/([uūUŪ])(?=[aeioéèêĕāīōAEIOÉÈÊĔ])/gu, '$1w')
      .replace(/([oōOŌ])(?=[aeéèAEÉÈ])/gu, '$1w');
  }
  function analisis(teks, opsi = {}) {
    const ucapan = opsi && typeof opsi.ucapan === 'boolean' ? opsi.ucapan : ucapanAktif;
    return analisisInti(ucapan ? sesuaiUcapan(teks) : teks, opsi);
  }

  function alihAksara(teks, opsi) {
    return analisis(teks, opsi).map(s => s.a).join('');
  }

  // Aksara (kode Bugis) → Latin. Ragam huruf dibaca sama dengan bentuk bakunya.
  const BALIK_K = Object.fromEntries(Object.entries(KONS).map(([l, a]) => [a, l]));
  for (const r of Object.values(RAGAM)) for (const [l, v] of Object.entries(r)) if (l !== 'a') BALIK_K[KONS[l] + v] = l;
  const BALIK_V = { 'ᨗ': 'i', 'ᨘ': 'u', 'ᨙ': 'e', 'ᨚ': 'o' };
  function balik(teks) {
    let out = '', suku = null;
    const tutup = () => { if (suku) { out += suku.c + suku.v; suku = null; } };
    for (const c of String(teks).normalize('NFC').match(/[\s\S][\uFE00-\uFE0F]?/gu) || []) {
      const dasar = c.replace(/[\uFE00-\uFE0F]/g, '');
      if (c in BALIK_K || dasar in BALIK_K) { tutup(); suku = { c: BALIK_K[c] ?? BALIK_K[dasar], v: 'a' }; }
      else if (dasar === A) { tutup(); suku = { c: '', v: 'a' }; }
      else if (dasar in BALIK_V && suku) suku.v = BALIK_V[dasar];
      else if (dasar === VIRAMA && suku) suku.v = '';
      else if (dasar === PALLAWA) { tutup(); out += '.'; }
      else if (dasar === BAGIAN) { tutup(); out += '§'; }
      else if (dasar === ULANG) { tutup(); out += '2'; }
      else { tutup(); out += c; }
    }
    tutup();
    return out.replace(/(^|[.!?]\s*|\n\s*)(\p{Ll})/gu, (m, a, b) => a + b.toUpperCase());
  }

  const TENTANG = Object.freeze({
    nama: 'Alih aksara Satera Jontal',
    pembuat: 'Mahesa Muhammad Elba',
    situs: 'https://aksara.terus.in/sumbawa',
    hakCipta: '© 2026 Mahesa Muhammad Elba'
  });

  root.AksaraSumbawa = { aturUcapan, sesuaiUcapan, get ucapan() { return ucapanAktif; }, alihAksara, analisis, balik, siapkan, latinRapi, setRagam, ragam: () => ragam, RAGAM, KONS, VOKAL, AKHIR, SERAPAN, A, VIRAMA, PALLAWA, BAGIAN, ULANG, NAMA_VOKAL, NAMA_AKHIR, TENTANG };
  if (typeof module !== 'undefined') module.exports = root.AksaraSumbawa;
})(typeof window !== 'undefined' ? window : globalThis);
