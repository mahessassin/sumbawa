# Alih Aksara Satera Jontal

Kode sumber situs **[aksara.terus.in/sumbawa](https://aksara.terus.in/sumbawa/)**: alat gratis untuk menulis Satera Jontal (aksara Sumbawa, aksara Samawa), aksara bahasa Sumbawa dari Pulau Sumbawa bagian barat, Nusa Tenggara Barat.

Satera Jontal **belum ada di Unicode**. Menurut Pandey (2016, [L2/16-096](https://www.unicode.org/L2/L2016/16096-sumbawa.pdf)) aksara ini perluasan aksara Bugis. Karena itu situs ini menulis Satera Jontal dengan **kode Unicode Bugis (Lontara)**. Font **Lawas** buatan situs ini menampilkan kode itu dengan bentuk Satera Jontal. Teks yang disalin ke tempat lain tampil sebagai aksara Lontara.

- **Alih aksara**: ubah tulisan Latin ke Satera Jontal dan sebaliknya. Tanda vokal i, u, e, o; setiap konsonan tanpa vokal diberi tanda pemati; huruf serapan kha, qa, sya, za, fa, dha; tanda ulang; ragam huruf Ano Rawi dan Ano Siyop.
- **Gambar**: jadikan tulisan aksara gambar untuk media sosial.
- **Dokumen**: tulis dokumen ber-Satera Jontal, sisipkan gambar, lalu cetak atau simpan PDF.
- **Kata-kata Sumbawa**: semboyan, bahasa, istana, sastra lisan, tradisi, dan tenun Sumbawa.

## Font Lawas

| Kode | Satera Jontal |
|---|---|
| U+1A00–U+1A02, U+1A04–U+1A06, U+1A08–U+1A0A, U+1A0C–U+1A0E, U+1A10–U+1A14, U+1A16 | huruf dasar (ka ga nga pa ba ma ta da na ca ja nya ya ra la wa sa ha) |
| U+1A15 | huruf a (pembawa vokal) |
| U+1A17, U+1A18, U+1A19, U+1A1A | tanda vokal i, u, e, o |
| U+1A1B (tanda pepet Bugis) | **tanda pemati** |
| U+1A1E, U+1A1F | pallawa, tanda akhir bagian |
| U+A9CF (pangrangkep) | tanda ulang |
| ka+FE00, ka+FE01, sa+FE00, ja+FE00, pa+FE00, da+FE00 | huruf serapan **kha, qa, sya, za, fa, dha** |
| ja/ra/a + FE01 | ragam **Ano Rawi** (Sumbawa barat) |
| ja/a + FE02 | ragam **Ano Siyop** (Sumbawa timur) |

Huruf serapan dan ragam huruf memakai pemilih variasi (*variation selector*, tabel cmap format 14), jadi di tempat lain tetap terbaca sebagai huruf dasarnya (misalnya qa sebagai ka). Glifnya berasal dari font **SateraJontal 2** karya Ridwan Maulana ([Writing Tradition Project](https://bit.ly/Font_MenulisTradisi), SIL Open Font License 1.1), yang aslinya menaruh aksara di slot huruf Latin; berkas asli beserta OFL.txt dan FONTLOG.txt-nya ada di `_alat/sumber/`. Lawas adalah Versi Modifikasinya: glif dipindah ke kode di atas, ditambah jangkar tanda vokal, pallawa, dan tanda akhir bagian. Karena "SateraJontal2Family" adalah Reserved Font Name, font turunan ini diberi nama Lawas. Fontnya dibangun oleh `_alat/buat-font.py` dengan FontForge (`fontforge -lang=py -script _alat/buat-font.py`).

## Cara kerja

Situs ini hanya berisi HTML, CSS, dan JavaScript biasa. Mesin alih aksara ada di `transliterasi.js` (`AksaraSumbawa.alihAksara(teks)`, `AksaraSumbawa.analisis(teks)`, `AksaraSumbawa.balik(aksara)`, `AksaraSumbawa.setRagam('baku' | 'rawi' | 'siyop')`). `index.html` dibangun oleh `_alat/buat-sumbawa.py` dari halaman [Alih Aksara Jawa](https://github.com/mahessassin/jawa), dan `dokumen/index.html` oleh `_alat/buat-dokumen.py` dari halaman Dokumen [Alih Aksara Kawi](https://github.com/mahessassin/kawi). Ubah skrip itu, jangan berkas HTML-nya langsung. Semua pengolahan teks terjadi di browser pengguna.

## Lisensi

- **Kode program**: MIT
- **Materi dan tulisan**: CC BY-NC-SA 4.0
- **Font Lawas** (turunan font SateraJontal 2 karya Ridwan Maulana): SIL Open Font License 1.1

Rinciannya ada di [LICENSE](LICENSE).

Dibuat oleh **Mahesa Muhammad Elba**.
