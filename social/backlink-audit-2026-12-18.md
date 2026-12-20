# Audit backlink & kelayakan halaman — 2026-12-18

Sumber: data publik terindeks + pemeriksaan HTTP. Tidak membuka profil Rumah123, tidak bypass Cloudflare/Turnstile/captcha.

## 1. Blog kojoonigiri.biz.id/blogs

- Root `/blogs/` HTTP 200.
- Path bersih contoh `/blogs/2026-12-18-jajanan-lokal` HTTP 404.
- Path hash `/blogs/#/post/2026-12-18-jajanan-lokal` HTTP 200.
- Kesimpulan: halaman post hanya hidup sebagai hash fragment. Fragment bukan URL indexable terpisah. Perlu static entry page per slug (SPA dibaca dari path bersih) atau server rewrite sebelum build backlink ke blog.
- Jumlah post: 102 file di `content/posts/`.
- Tidak ada post properti/rumah/tanah/kavling sebagai topik utama. Kata properti/rumah/tanah hanya muncul insidental di beberapa post kuliner/wisata.
- Panjang: post terbaru 272-292 kata (tipis); post terpanjang 816 kata (ide bisnis kuliner). Mayoritas post harian <600 kata.
- Duplikasi: banyak varian harian, mis. `jajanan-lokal` 6x, `tempat-wisata-bandung` 4x, `tempat-wisata-jawa-barat` 5x, `jajanan-bandung` 4x, `jajanan-indonesia` 4x, `wisata-indonesia` 4x. Ini memperkuat sinyal duplikatif/thin.
- Rekomendasi: (a) buat static URL per slug; (b) publikasikan 1-2 post properti 800+ kata dengan foto asli dan data nyata; (c) baru jadikan halaman itu sebagai destinasi backlink. Jangan kirim backlink ke post travel/makan tipis.

## 2. Data listing yang tersedia

Hanya 2 URL listing spesifik dari snippet publik:

1. `https://www.99.co/id/properti/rumah-dijual-1miliar-soreang-cp-1014824904` — Rumah siap huni Gading Tutuka 1 Soreang, dekat Tol Seroja; agen Jantikowidy (ID 4385503). Halaman listing tidak dibuka: ekstrak timeout/403. Harga/alamat/kondisi belum terverifikasi.
2. `https://www.rumah123.com/properti/bandung-ujungberung/rumah-progress-siap-huni-shm-arcamanik-sindanglaya-kota-bandung-2-lantai-hos42102809/` — Rumah Progress siap huni SHM Arcamanik, Sindanglaya, Ujungberung, Bandung; diperbarui 27 Juli 2026. Halaman tidak dibuka (403 ke bot). Harga/alamat/kondisi belum terverifikasi.

Catatan: snippet bukan verifikasi listing. Widy perlu membuka sendiri dari browser dan mengonfirmasi harga/availability sebelum publish atau pitch. Tidak ada listing Jatinangor/Cimahi spesifik yang terverifikasi.

## 3. Ringkasan prospek 2026-12-18

- 4 prospek baru, semuanya `prepared` (belum submit): PropertiTerkini.com, perkim.id, Jurno.id, LPM Reaksi (cadangan).
- 0 `submitted`, 0 `published`, 0 `nofollow`, 0 `rejected`.
- Kebijakan link tidak diatur di halaman guidelines keempat-empat; jangan klaim dofollow. Verifikasi rel setelah terbit.
- Tidak ada duplikat dengan log 2026-12-17 (Arginuring, Porosmedia, BandungBergerak, AyoNetizen, Sepenuhnya).
- Semua targeting ke listing portal = brand/traffic, bukan backlink ranking. Untuk ranking, butuh halaman properti sendiri yang kuat dan indexable.