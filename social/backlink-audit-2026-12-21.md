# Audit backlink & data listing — 2026-12-21

Sumber: data publik terindeks (`web_search`: `site:rumah123.com "Jantikowidy"`, `site:99.co "Jantikowidy"`, variasi Bandung/Cimahi/Jatinangor/Sumedang) dan pemeriksaan HTTP sederhana. Tidak membuka profil Rumah123, tidak membuka/bypass halaman listing 403, tanpa proxy/solver captcha.

## 1. Blog kojoonigiri.biz.id/blogs

- Root `/blogs/` HTTP 200.
- 112 post di `content/posts/`; topik utama kuliner/wisata. Tidak ada post properti/rumah/tanah/kavling sebagai topik.
- 113 URL unik di `sitemap.xml`: 99 HTTP 200, 14 HTTP 404. Semua 404 adalah post 17–21 Des 2026 di path bersih; URL hash `#/post/...` tetap 200.
- Artinya: 14 post terbaru tidak punya URL statis yang indexable, tetapi sitemap masih menyebutkannya. Fragment bukan halaman terpisah. Perlu static entry page per slug sebelum backlink dibangun.
- Panjang: post terbaru 272–292 kata (tipis); banyak varian harian/duplikat. Post terpanjang ~816 kata.
- Kesimpulan: jangan jadikan halaman blog ini destinasi backlink ranking dulu. Publikasikan 1 artikel properti 800+ kata dengan foto asli dan URL statis.

## 2. Data listing (snippet publik; belum terverifikasi)

Empat URL spesifik Jantikowidy (ID 4385503) dari snippet:

1. `https://www.99.co/id/properti/rumah-dijual-1miliar-soreang-cp-1014824904` — Rumah siap huni Gading Tutuka 1 Soreang, dekat Tol Seroja; 113 m² tanah / 200 m² bangunan; diperbarui ~2 minggu.
2. `https://www.rumah123.com/properti/bandung-ujungberung/rumah-progress-siap-huni-shm-arcamanik-sindanglaya-kota-bandung-2-lantai-hos42102809/` — Rumah Progress SHM Arcamanik, Sindanglaya, Ujungberung, Bandung; diperbarui 27 Juli 2026.
3. `https://www.99.co/id/properti/tanah-dijual-576jt-cimahi-utara-cp-1015680782` — Kavling Cihanjuang, Cimahi Utara; "Cicil 12X tanpa bunga", harga mulai Rp500 jt; diperbarui 3 hari.
4. `https://www.99.co/id/properti/tanah-dijual-504jt-cimahi-utara-cp-1015680784` — Kavling SHM Cihanjuang, Cimahi Utara; potongan Rp72 jt dari Rp576 jt; diperbarui 3 hari.

Catatan: semua halaman listing merespons 403 ke bot; harga, alamat persis, luas, dan ketersediaan belum diverifikasi. Snippet bukan verifikasi. Halaman kategori (mis. Cimahi <700 jt, Cibiru, Rancaekek) hanya konteks, bukan target link.

## 3. Kelayakan halaman prospek (periksa 21 Des)

- `djatinangor.com/kontributor/` 200 — kebijakan cocok: .docx + foto, redaksi@djatinangor.com, subjek Kontributor_Judul, identitas di body, moderasi maks 10 hari, tanpa biaya.
- `penabudaya.com/ketentuan-kirim-artikel-2/` 200 — rubrik Sudut Pandang min 400 kata, identitas + atribusi, tanpa biaya; kelayakan agen non-mahasiswa perlu konfirmasi.
- `terasrepublik.com/kirim-tulisan/` 200 — esai 700–1.500 / opini 600–1.200, siapa pun, .doc/.docx atau Google Docs, hotline@terasrepublik.com, redaksi tidak menjamin semua kiriman terbit.
- `arginuring.com` 200 — guest post gratis, 1 backlink kontekstual, min 500 kata, max 3 gambar <150 KB, form tanpa email.
- `sepenuhnya.com/p/penulis-tamu.html` 200 — 1 backlink nofollow, doc/docx + foto + bio.
- `panduanproperti.id/tentang-kami/` 200 — media edukasi properti; belum ada halaman kontribusi publik, status prospect.
- `tirto.id/insider/kirim-artikel` 200 — Inception/opini/Mild Report; Mild butuh telepon + rekening bank (diurus user).
- `propertyid.id/en/kontak` — 000/DNS, tidak bisa dibuka; halaman utama terindeks. Butuh kanal alternatif/telepon sebelum pitch.

## 4. Pipeline dan hasil pencarian

- Log `social/backlink-rumah123.md`: 20 baris — 14 prepared (termasuk 3 cadangan/brand), 1 prospect, 1 nofollow, 4 dropped. 0 submitted, 0 published, 0 rejected.
- Pencarian tambahan untuk penulis tamu properti di Cimahi/Sumedang/Jatinangor tidak menemukan halaman pedoman publik yang sesuai; tidak ada prospek baru yang ditambahkan untuk menghindari duplikat.
- Tidak ada daftar listing Jantikowidy terverifikasi di internet selain 4 URL di atas; profil Rumah123 tidak dibuka dan tidak dipakai sebagai target.

## 5. Shortlist 5 (siap pitch, belum submit)

1. **Arginuring Arsitek (Bandung)** — arsitektur/interior/landscape, edukasi bukan promosi, min 500 kata, max 3 gambar <150 KB, gratis 1 backlink kontekstual, form. Dofollow paling jelas (perkiraan; halaman tidak menyebut rel — verifikasi). Effort rendah-sedang. Listing: rumah Soreang.
2. **dJatinangor (LPPM dJatinangor)** — media lokal Jatinangor, opini/feature/sastra/resensi, .docx + foto, redaksi@djatinangor.com, moderasi maks 10 hari, tanpa biaya. Kebijakan link tidak diatur. Effort rendah-sedang. Listing: kavling Jatinangor 600 m².
3. **Porosmedia.com — Poros Warga (Bandung)** — opini/essay kritis dan membangun, 700–900 kata + bio, biro@porosmedia.com, editorial review, tanpa biaya. Kebijakan link tidak diatur. Effort rendah. Listing: rumah Arcamanik.
4. **PropertyID** — media properti nasional, audiens pembeli/investor, .docx + CV, tinjau 2–3 hari, pitch Inggris; halaman kontak tidak bisa dibuka. Kebijakan link tidak diatur. Effort sedang (butuh kanal kontak). Listing: rumah Soreang.
5. **Teras Republik** — platform esai/opini nasional, esai 700–1.500 / opini 600–1.200, siapa pun, hotline@terasrepublik.com, tanpa biaya; redaksi tidak menjamin semua kiriman terbit. Kebijakan link tidak diatur. Effort rendah-sedang. Listing: kavling Jatinangor.

Cadangan: Pena Budaya (rubrik mahasiswa Unpad, konfirmasi dulu), Tirto (butuh data rekening/telepon, kualitas tinggi), Panduan Properti (prospect, perlu konfirmasi), Sepenuhnya (nofollow, brand/traffic saja).

## 6. Prioritas dan langkah berikutnya

- Kirim 2 pitch minggu ini, bukan 5: Arginuring + dJatinangor (atau Porosmedia jika dJatinangor macet). Kuota placement 2–5/minggu; pipeline prepared 11 baris utama jangan dikirim sekaligus.
- User perlu mengonfirmasi 2–4 listing (harga/alamat/availability) dari browser; data hanya snippet.
- User perlu memutuskan kirim dan menyelesaikan identitas/akun/rekening bila ada. Tidak ada akun dibuat, tidak ada submit, tidak ada data pribadi diambil.
- Sebelum ranking: perbaiki 14 URL 404 di sitemap dan publikasikan 1 artikel properti 800+ kata dengan foto asli di URL statis. Tanpa itu, tautan hanya brand/traffic atau ke halaman listing portal (sering nofollow/third-party), bukan backlink ranking.
- Setelah terbit: verifikasi HTTP 200, anchor, posisi, dan rel; perbarui log. Nofollow dicatat sebagai brand/traffic, bukan backlink ranking. Submit bukan backlink; tunggu 1× follow-up sesuai window outlet.