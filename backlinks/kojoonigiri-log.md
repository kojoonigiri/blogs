# Log Backlink — Kojo Onigiri

**Situs:** https://kojoonigiri.biz.id/blogs/
**Niche:** kuliner dan wisata Indonesia, fokus Bandung Raya / Jawa Barat
**Tanggal audit:** 18 Desember 2026; update 19 Desember 2026 (WIB)
**Kuota:** 2–5 placement nyata per minggu (bukan per hari)
**Status minggu ini:** 0 placed, 0 submitted, 4 prepared (siap review, belum submit), 1 prospect baru (Mojok), 1 backup, 2 ditolak/blocked, 1 dibuang (YoExplore)

> Catatan: "prepared" = pitch/outline siap, belum diserahkan. Prepared **bukan** placement dan **bukan** backlink. Submission dan semua langkah yang butuh identitas/akun/dokumen pribadi dikerjakan Widy. Status akhir hanya `submitted`, `published`, `rejected`, atau `nofollow`; `prepared`/`backup`/`prospect` adalah tahap kerja, bukan placement.

---

## 1. Audit situs dan halaman target

### 1.1 Kondisi situs

| Metrik | Hasil | Catatan |
|---|---|---|
| Artikel di `content/posts` | 103 | 0 draft; menambah `2026-12-19-wisata-indonesia` |
| Topik unik (base name) | 24 | 103 posting; 6 keluarga templat: jajanan-indonesia (15), tempat-wisata-jawa-barat (15), wisata-indonesia (15), tempat-wisata-bandung (13), jajanan-lokal (14), jajanan-bandung (11) |
| Posting < 600 kata | 88 | Mayoritas tembok/TOC ringan; 197–384 kata adalah pola harian |
| Posting 600–799 kata | 14 | Kandidat target |
| Posting ≥ 800 kata | 1 | `ide-bisnis-kuliner-bandung` (816) |
| URL bersih `/blogs/<slug>/` | 98 × HTTP 200 | 5 × 404: `2026-12-17-tempat-wisata-jawa-barat`, 3 post `2026-12-18`, dan `2026-12-19-wisata-indonesia` |
| URL hash `#/post/<slug>` | 200 | Bukan halaman terpisah; fragment tidak dipakai Google untuk halaman baru |
| Canonical / meta OG | Tidak ada | Halaman bersih memuat artikel lewat JS (GitHub API); tanpa `<link rel=canonical>`, `og:title`, dan meta description. Risiko duplikat `/blogs/` vs `/blogs/<slug>/` dan preview sosial hilang |
| Sitemap | Masih memuat 5 URL 404; lastmod tertinggi 2026-12-19 | Perbarui setelah halaman statis dibuat |

### 1.2 Temuan penting

1. **Hampir seluruh arsip adalah duplikat.** 83 dari 103 posting masuk 6 keluarga templat (10–15 varian tiap keluarga: jajanan, wisata, jawa barat), plus 2 varian `ide-bisnis-kuliner-bandung`. Ini bukan materi untuk dibangun backlink; mengklik ke 15 versi "jajanan-indonesia" hanya menyerahkan otoritas ke halaman tipis.
2. **Hanya 15 file ≥600 kata** (termasuk frontmatter) yang layak dipakai sebagai tujuan tautan; 14 di kategori 600–799 dan 1 di ≥800. Di level body, 10 file ≥600 kata dan 5 lagi 500–599. Sisanya tipis atau duplikat.
3. **Lima artikel terbaru belum punya halaman bersih** (404): `2026-12-17-tempat-wisata-jawa-barat`, tiga post `2026-12-18` (`jajanan-lokal`, `tempat-wisata-bandung`, `tempat-wisata-jawa-barat`), dan `2026-12-19-wisata-indonesia`. Sitemap masih memuat kelimanya. Perbaikan: jalankan `generate_post_pages.py`, commit/deploy, perbarui sitemap, lalu cek 200 + H1 + kata.
4. **Tidak ada canonical/og meta** dan isi artikel di-render JS. Untuk tautan, tetap pakai URL bersih 200; tapi sebaiknya tambahkan canonical self-referencing, meta description, dan isi statis agar preview/indeks tidak bergantung JS.
5. **Perbaikan site belum diterapkan** karena instruksi hari ini adalah audit + kumpulkan prospek. Perbaikan di atas menunggu approval Widy.

### 1.3 Target yang dipilih (1–3 per kampanye)

Kriteria: basis unik, URL bersih 200, ≥600 kata, ada detail asli (rute, nama tempat, harga, perbandingan), dan intent pembaca cocok dengan outlet.

| Kampanye | Target utama | Kata (file) | Alasan pilih | Alternatif |
|---|---|---|---|---|
| A. Food editorial (Makan Sedap) | `2026-11-22-kuliner-bandung-untuk-vegan-panduan-makan-khas-kota-kembang-tanpa-daging` | 755 | Sudut unik (vegan di Bandung), praktis, cocok untuk pembaca yang mencari pilihan tanpa daging; tidak tumpang tindih template harian | `2026-11-21-kuliner-khas-bandung-7-rasa-yang-wajib-dicipi` (630); `2026-11-25-tempat-makan-bandung-dalam-1-hari-rute-soto-martabak-dan-kopi-khas` (684) |
| B. Esai lokal (BandungBergerak) | `2026-11-24-tempat-wisata-bandung-sekitarnya-5-destinasi` | 732 | Daftar destinasi dengan konteks lokal, bagus sebagai bahan esai narasi/opini tentang menjelajah Bandung; bukan templat harian | `2026-11-23-liburan-ke-bandung-2026-rute-harian` (669); `2026-11-20-liburan-ke-bandung` (636) |
| C. Netizen (AyoNetizen) | `2026-11-21-kuliner-khas-bandung-7-rasa-yang-wajib-dicipi` | 630 | "7 rasa" adalah hook netizen yang konkret; cocok untuk cerita/opini pengalaman di Bandung Raya; pendek dan mudah dikembangkan | `2026-11-19-ide-bisnis-kuliner-bandung` (816); `2026-11-24-jajanan-bandung-panduan-menemukan-camilan-tradisional-khas-kota` (696) |
| D. Itinerary (TelusuRI) | `2026-11-25-tempat-makan-bandung-dalam-1-hari-rute-soto-martabak-dan-kopi-khas` | 684 | Rute satu hari dengan tiga berhenti konkret (soto, martabak Sunda, kopi tubruk), cocok untuk rubrik Itinerary dan memberi takeaway praktis | `2026-11-22-tempat-wisata-bandung-sekitarnya-1-hari-ritel-dan-langka` (669); `2026-11-23-liburan-ke-bandung-2026-rute-harian` (669) |
| E. Backup (Cangkeman) | `2026-11-24-jajanan-bandung-panduan-menemukan-camilan-tradisional-khas-kota` | 696 | Panduan camilan tradisional konkret; cocok untuk esai/opini komunitas tentang satu hal yang sering dilewatkan saat menjelajah Bandung | `2026-11-21-kuliner-khas-bandung-7-rasa-yang-wajib-dicipi` (630) |

URL target (gunakan dengan slash di akhir):

- A: `https://kojoonigiri.biz.id/blogs/2026-11-22-kuliner-bandung-untuk-vegan-panduan-makan-khas-kota-kembang-tanpa-daging/`
- B: `https://kojoonigiri.biz.id/blogs/2026-11-24-tempat-wisata-bandung-sekitarnya-5-destinasi/`
- C: `https://kojoonigiri.biz.id/blogs/2026-11-21-kuliner-khas-bandung-7-rasa-yang-wajib-dicipi/`
- D: `https://kojoonigiri.biz.id/blogs/2026-11-25-tempat-makan-bandung-dalam-1-hari-rute-soto-martabak-dan-kopi-khas/`
- E: `https://kojoonigiri.biz.id/blogs/2026-11-24-jajanan-bandung-panduan-menemukan-camilan-tradisional-khas-kota/`

Verifikasi halaman (browser, 19 Desember): judul dan H1 cocok dengan slug; jumlah kata tampil 702–890 (termasuk navi UI); tidak ada canonical/meta description. Tujuh URL target/backup di atas HTTP 200, termasuk `2026-11-19-ide-bisnis-kuliner-bandung` (890 kata) dan `2026-11-23-ide-bisnis-kuliner-bandung` (840 kata) yang dipakai sebagai kandidat untuk Mojok.

---

## 2. Prospek

| Outlet | URL | Guidelines dicek | Tanggal | Status | Placement | Rel | Anchor | Verifikasi |
|---|---|---|---|---|---|---|---|---|
| Makan Sedap | https://makansedap.id/kirim-artikel | Min 300 karakter; tulisan asli & belum tayang di media lain; 0–3 foto opsional; redaksi menyunting; gratis; balasan via email/WA; link dan kebijakan AI tidak diatur | 2026-12-18 (dicek ulang) | prepared | belum ditempatkan | tidak diatur; cek setelah terbit | "panduan makan khas Bandung untuk vegan" | belum terbit |
| BandungBergerak.id — Esai | https://bandungbergerak.id/kirim-karya | Esai 800–1.200 kata; Word; foto profil + foto/ilustrasi pendukung; pengantar dan pengenalan diri di email; topik apa pun; balasan ±1 minggu; gratis; link dan kebijakan AI tidak diatur | 2026-12-18 (dicek ulang) | prepared | belum ditempatkan | tidak diatur; cek setelah terbit | "lima destinasi wisata Bandung dan sekitarnya" | belum terbit |
| AyoNetizen (Ayobandung.id) | https://www.ayobandung.id/ayo-netizen/0113/29042025/hal-yang-mesti-kamu-persiapkan-untuk-menulis-di-ayobandungid | Min 1.000 karakter (termasuk spasi); orisinal, bukan plagiat, bukan hasil AI; KTP, foto diri, bio ≤3 kalimat, WhatsApp; foto/ilustrasi pendukung wajib dan lampiran terpisah + keterangan/nama fotografer; dashboard penulis atau email; butuh akun/identitas | 2026-12-18 (dicek ulang) | prepared (Widy menulis) | belum ditempatkan | tidak diatur; cek setelah terbit | "tujuh rasa khas Bandung yang wajib dicoba" | belum terbit |
| TelusuRI | https://telusuri.id/submisi/ | 700–1.500 kata di luar keterangan foto; asli & belum terbit di media mana pun; PUEBI; tanpa listicle dan kata klise ("puas", "surga", "eksotis", "hidden gem"); 5–10 foto landscape/portrait minimal 1366×768; gratis; honorarium Rp100.000 per naskah; balasan ≤7 hari kerja; editing ≤1 minggu; hak cipta penulis, boleh reuse di media sosial/media lain dan travel.tempo.co; link tidak diatur | 2026-12-18 (baru) | prepared | belum ditempatkan | tidak diatur; cek setelah terbit | "rute makan Bandung dalam satu hari" | belum terbit |
| Cangkeman | https://cangkeman.id/ikut-nyangkem | Login Google; karya asli & belum terbit di media mana pun termasuk blog pribadi; rubrik Artikel; tanpa minimal kata di halaman; gratis; link tidak diatur | 2026-12-17 | backup | belum ditempatkan | tidak diatur; cek setelah terbit | "panduan menemukan camilan tradisional khas Bandung" | belum terbit |
| Travels ID | https://travels.id/id/guest-post/ | 500–1.500 kata; 100% orisinal, tanpa AI; maks 2 dofollow; gratis = tanpa link; berbayar $50/1 tahun, $100/3 tahun, $500 lifetime | 2026-12-17 | rejected | — | — | — | — |
| De Java | https://www.dejava.net/penulis-tamu | 700 kata; tautan nofollow; kirim `konten@dejava.net`; balasan ±1 minggu (hanya dari snippet) | 2026-12-17 | blocked | — | — | — | — |
| Mojok.co — Esai | https://mojok.co/kirim-artikel/ | Esai min 800 kata di body email; asli & belum terbit; hak cipta penulis; boleh reuse 1 minggu setelah tayang; konfirmasi ≤7 hari; rubrik utama Rp525.000 (belum pajak); kontributor baru wajib nama/alamat KTP, NIK, NPWP (jika ada), WhatsApp, email, rekening bank, medsos, foto, atribusi; link dan kebijakan AI tidak diatur | 2026-12-19 | prospect | belum ditempatkan | tidak diatur; cek setelah terbit | "ide bisnis kuliner di Bandung" | belum terbit; identitas/KTP/NIK/NPWP/rekening/foto hanya Widy |
| YoExplore | https://yoexplore.co.id/tulisan-tamu/ | Guest post min 1.000 kata + 1 gambar; asli; 1 backlink hanya ke profil medsos pribadi; tautan ke bisnis komersial/afiliasi dilarang | 2026-12-19 | dropped (tidak memenuhi kualifikasi) | — | — | — | — |

**Alasan keputusan:**

- **Mojok prospect:** otoritas editorial tinggi dan honorarium jelas, tetapi mensyaratkan KTP/NIK/NPWP/rekening/foto untuk kontributor baru. Semua itu hanya Widy yang mengisi dan mengirim; agen tidak meminta atau mengumpulkan data pribadi. Saya belum menyiapkan naskah lengkap karena sudut Esai perlu keputusan Widy; ini kandidat, bukan placement.
- **YoExplore dibuang:** aturannya hanya memberi 1 backlink ke profil medsos pribadi dan melarang tautan bisnis komersial/afiliasi. Blog ini adalah properti usaha, sehingga tidak bisa memakai aturan itu sebagai backlink dofollow. Juga ciri jaringan guest post; bukan pilihan yang relevan.
- **Travels ID ditolak:** dofollow hanya pada paket berbayar. Membayar per posting untuk tautan dofollow masuk pola paid link, di luar aturan ini.
- **De Java blocked:** halaman tidak dapat diambil (respons private/internal network); panduan hanya dari snippet pencarian. Jangan dianggap terverifikasi; minta link/akses langsung ke Widy.
- **Makan Sedap, BandungBergerak, TelusuRI, Cangkeman:** relevan, gratis/editorial, dan tidak meminta KTP. TelusuRI adalah prospek baru dengan standar editorial jelas dan honorarium, tetapi menuntut 5–10 foto dan naskah 700–1.500 kata; pitch di bawah hanya kerangka/outline, belum naskah lengkap.
- **AyoNetizen:** relevan dan gratis, tetapi mensyaratkan KTP/foto diri/akun. Semua langkah itu harus dikerjakan Widy; jangan kirim draf AI.
- Semua outlet dengan "link tidak diatur" perlu dicek `rel` setelah terbit; jika nofollow, catat sebagai brand/traffic, bukan backlink ranking.

---

## 3. Draft pitch (bahasa Indonesia)

### 3.1 Makan Sedap — food editorial

**Kanal:** form "Kirim Artikel" di `https://makansedap.id/kirim-artikel` (nama lengkap, kota/domisili, email, WhatsApp, jenis tulisan, judul, isi, foto opsional).
**Subjek/identifikasi:** tulisan tamu — praktis makan khas Bandung tanpa daging.

> Halo redaksi Makan Sedap,
>
> Saya menulis tentang kuliner Bandung Raya. Pembaca yang suka mencoba masakan khas tapi menghindari daging sering berhenti di depan menu: tidak tahu mana yang bisa dibuat tanpa daging, dan mana yang hanya perlu dicarikan sumber kaldu atau bumbunya.
>
> Saya mengusulkan tulisan 700–900 kata dengan sudut praktis, bukan resep: (1) tiga masakan khas yang sering muncul dan cara membedakan versi tanpa daging; (2) cara membaca keterangan menu di warung rumahan; (3) dua pilihan berat dan satu pilihan ringan untuk satu jam santai; (4) pertanyaan yang perlu ditanyakan ke penjaga warung (kaldu, bumbu, sambal, sayur).
>
> Saya akan menyertakan satu tautan kontekstual ke panduan kami "Kuliner Bandung untuk Vegan" dengan anchor "panduan makan khas Bandung untuk vegan". Tidak ada promo, harga cabang, atau tautan lain.
>
> Saya siap mengirim draf, bio dua kalimat, dan gambar dengan lisensi jelas. Apakah ini masuk ke kanal yang tepat?
>
> Terima kasih,
> Widy — Kojo Onigiri

**Yang disiapkan:** draf 700–900 kata, bio, gambar berhak jelas.
**Catatan:** jangan klaim foto pengalaman jika belum ada; isi ulang dengan foto yang benar-benar dimiliki/digunakan. Link policy tidak diatur — cek `rel` setelah terbit; jika nofollow, catat sebagai brand/traffic, bukan backlink ranking.

### 3.2 BandungBergerak.id — kanal Esai

**Kanal:** email `esai.bandungbergerak@gmail.com`, subjek `Esai_[Nama Lengkap]_[Judul]`, lampiran Word + foto profil.
**Subjek:** Esai_Widy_[judul sementara]

> Halo Tim BandungBergerak,
>
> Saya ingin mengirim esai untuk kanal Esai tentang menjelajah Bandung dengan berjalan kaki: bukan daftar tempat, melainkan urutan kejadian — dari pagi sampai malam — dan apa yang membuat rute itu runtuh atau enak di tengah kota.
>
> Saya membaca panduan Anda: esai 800–1.200 kata, opini atau narasi, sumber disebut dalam kalimat. Sudut yang saya ajukan: (1) dua rute yang berbeda kebutuhan pembeli/pendaki/wisatawan; (2) titik di mana jarak dan cuaca mengubah pengalaman; (3) hal yang tidak tertulis di peta — akses, tempat istirahat, dan harga; (4) penutup yang jujur soal mana yang layak dicoba.
>
> Saya akan menyertakan satu tautan ke panduan lima destinasi Bandung dan sekitarnya dengan anchor "lima destinasi wisata Bandung dan sekitarnya". Esai ini asli, belum terbit di media lain, dan tidak berisi promosi.
>
> Mohon diuji; jika sudutnya kurang pas, saya mau dengar catatan redaksinya.
>
> Terima kasih,
> Widy — Kojo Onigiri

**Yang disiapkan:** naskah Word 800–1.200 kata, foto/ilustrasi + caption, profil singkat, kontak.
**Catatan:** esai butuh observasi/wawancara nyata; jangan diisi angka karangan. Draft AI tidak diserahkan; Widy menulis/mengoreksi.

### 3.3 AyoNetizen — kanal Ayo Netizen

**Kanal:** dashboard penulis Ayobandung.id (register → Article → New Article → status "Send to REVIEW"), atau email sesuai panduan. Subjek: `Netizen_[Judul]_Widy`.
**Penting:** outlet melarang tulisan AI dan mensyaratkan KTP, foto diri, bio, WhatsApp. **Semua ini harus dikerjakan Widy; jangan kirim draf AI.**

> Halo Tim Ayobandung.id,
>
> Saya ingin mengirimkan tulisan untuk kanal Ayo Netizen tentang pengalaman pertama saya memasukkan Bandung ke daftar tempat yang wajib dicoba tamu: bukan daftar foto, melainkan urutan kejadian dan hal yang membuat kota terasa "khas" bagi pendatang.
>
> Sudut: (1) satu momen pertama yang membedakan Bandung dari kota lain; (2) dua atau tiga hal yang saya tangani di jalan — cuaca, lalu lintas, dan kerumunan; (3) satu makanan/minuman yang saya bawa pulang sebagai pengingat; (4) pesan singkat: Bandung lebih mudah dinilai lewat pengalaman kecil daripada label destinasi.
>
> Tulisan sekitar 1.000–1.500 karakter, orisinal, dan belum pernah terbit. Saya siap melampirkan foto/ilustrasi pendukung, bio, dan data diri sesuai panduan.
>
> Terima kasih,
> Widy

**Catatan:** draf wajib ditulis sendiri oleh Widy tanpa AI; KTP/foto/data pribadi diurus user; akun penulis harus didaftarkan oleh user. Jangan submit otomatis.

### 3.4 Cangkeman — backup

**Kanal:** login Google → `https://cangkeman.id/tulis/baru` → kirim ke redaksi.
**Angle:** esai/opini jujur tentang satu hal yang sering dilewatkan saat menjelajah Bandung (misalnya harga ruang untuk duduk, atau perbedaan "keramahan" antar warung). 600–900 kata, asli, belum terbit di mana pun.
**Target:** `2026-11-24-jajanan-bandung-panduan-menemukan-camilan-tradisional-khas-kota`.
**Anchor:** "panduan menemukan camilan tradisional khas Bandung".
**Catatan:** butuh akun Google; jangan kirim kalau karya pernah dipublish di blog pribadi/media sosial. Link policy tidak diatur — cek `rel` setelah terbit.

### 3.5 TelusuRI — itinerary baru

**Kanal:** email `editorial@telusuri.id`, format doc atau Google Docs, subjek `Itinerary – Rute Makan Bandung dalam Satu Hari`, lead di badan email, 6–8 foto terlampir.
**Penting:** TelusuRI mensyaratkan 700–1.500 kata, 5–10 foto, PUEBI, tanpa listicle/kata klise, dan naskah asli yang belum terbit. Pitch di bawah adalah outline; naskah lengkap + foto tetap harus disiapkan Widy.

> Halo Tim TelusuRI,
>
> Saya Widy, penulis kuliner dan wisata dari Bandung Raya. Saya ingin mengusulkan naskah untuk rubrik Itinerary: rute makan Bandung dalam satu hari yang jujur soal waktu, kuota, dan ketersediaan stok — bukan daftar tempat yang hanya dikutip dari review.
>
> Sudut yang saya ajukan: (1) pagi soto Bandung di kawasan Hilir Sunda, dengan tips datang sekitar 20 menit setelah jam pulang; (2) martabak Sunda di dekat pusat kota, membedakannya dari martabak Manado dan memilih yang baru digoreng; (3) kopi tubruk sebagai penutup, dengan catatan kafein; (4) cara membaca menu dan harga serta mengantisipasi kebersihan; (5) rencana cadangan jika suatu tempat tutup atau terlalu ramai.
>
> Naskah 800–1.200 kata (di dalam rentang 700–1.500 Anda), PUEBI, tanpa listicle dan tanpa kata "surga", "eksotis", atau "hidden gem", dengan 6–8 foto landscape/portrait dan keterangan. Saya akan menyertakan satu tautan ke panduan rute kami "Tempat Makan Bandung dalam 1 Hari" dengan anchor "rute makan Bandung dalam satu hari", hanya sebagai rujukan bahwa rute itu sudah dipetakan. Jika link tidak diizinkan, saya hapus dan tetap menyebutkan judulnya.
>
> Apakah sudut dan panjang ini sesuai? Saya bisa menyesuaikan rubrik (Travelog/Interval) dan mengirim draf plus foto.
>
> Terima kasih,
> Widy — Kojo Onigiri

**Yang disiapkan:** outline 5 poin, draf 800–1.200 kata, 6–8 foto berhak jelas, bio singkat.
**Catatan:** jangan klaim pengalaman/wawancara yang belum ada; isi dengan catatan lapangan nyata. Link policy tidak diatur — cek `rel` setelah terbit. Jika nofollow, catat sebagai brand/traffic, bukan backlink ranking.

### 3.6 Mojok.co — Esai (prospect)

**Kanal:** email `redaksi@mojok.co`, subjek `Esai`, naskah di-copy-paste di body email (bukan lampiran), minimal 800 kata. Kontributor baru wajib data identitas + scan KTP/NIK/NPWP/foto. Semua itu hanya Widy yang mengisi dan mengirim; agen tidak meminta/mengumpulkan data pribadi.
**Destinasi:** `https://kojoonigiri.biz.id/blogs/2026-11-19-ide-bisnis-kuliner-bandung/`
**Anchor:** "ide bisnis kuliner di Bandung"
**Rel:** tidak diatur; cek setelah terbit. Jika nofollow, catat brand/traffic, bukan backlink ranking.

> Halo Tim Mojok,
>
> Saya Widy, penulis kuliner dan wisata dari Bandung Raya. Saya ingin mengusulkan esai untuk rubrik Esai tentang kuliner Bandung sebagai bagian dari ekonomi kreatif kota: bukan hanya soal enak, tapi bagaimana warung, olahan, dan strategi kecil membuat makanan khas bertahan dan dikenali.
>
> Sudut yang saya ajukan: (1) bagaimana tempat makan kecil memanahkan nama kota tanpa mengikuti tren; (2) tiga model usaha kuliner — warung, olahan jadi, dan kafe — serta hal yang perlu dikelola; (3) apa yang bisa dipelajari pembaca luar kota saat datang ke Bandung; (4) jujur soal risiko: harga, bahan, dan ketergantungan pada satu lokasi.
>
> Naskah 800–1.000 kata, asli, belum terbit, dan tanpa klaim yang tidak bisa dipertanggungjawabkan. Saya akan menyertakan satu rujukan kontekstual ke artikel "Ide Bisnis Kuliner di Bandung: 5 Rekomendasi Strategi Sukses" dengan anchor "ide bisnis kuliner di Bandung", hanya sebagai pembaca praktis. Jika link tidak relevan atau tidak diizinkan, cukup sebutkan judulnya.
>
> Apakah sudut ini sesuai? Saya bisa menyesuaikan panjang dan sudut.
>
> Terima kasih,
> Widy — Kojo Onigiri

**Yang disiapkan:** outline 4 poin, draf 800–1.000 kata, bio, dan identitas sesuai ketentuan (hanya Widy).
**Catatan:** Esai min 800 kata, body email, konfirmasi ≤7 hari; Rp525.000 rubrik utama (belum pajak); hak cipta penulis; boleh reuse setelah 1 minggu dengan syarat. Link policy tidak diatur. KTP/NIK/NPWP/rekening/foto wajib untuk kontributor baru — Widy sendiri yang mengisi; agen tidak meminta atau menyimpan data pribadi. Jangan kirim draf AI; tulis sendiri.

---

## 4. Kuota mingguan dan langkah berikutnya

| Item | Jumlah |
|---|---|
| Kuota placement/minggu | 2–5 |
| Placed (terverifikasi live) | 0 |
| Submitted | 0 |
| Prepared siap kirim/review | 4 |
| Prospect (belum dipersiapkan penuh) | 1 (Mojok) |
| Backup | 1 |
| Ditolak/blocked | 2 |
| Dibuang (tidak memenuhi kualifikasi) | 1 (YoExplore) |

- Hari ini hanya audit dan kumpulkan prospek. **Tidak ada yang di-submit**, karena submission butuh draf lengkap, foto, kontak email/WhatsApp, dan/atau akun/identitas Widy (khususnya AyoNetizen, Cangkeman, dan Mojok). Saya tidak membuat akun palsu atau mengisi data placeholder.
- Kuota masih tersisa (0/5 dipakai). Jika Widy mengirim empat pitch utama, total 4 placement — masih di kuota 2–5. Mojok baru masuk hitungan jika Widy memutuskan menyiapkan dan mengirimkannya; itu akan jadi kelima, masih di kuota.
- Mojok tidak dihitung sebagai prepared karena syarat identitas KTP/NIK/NPWP/rekening/foto dan butuh keputusan sudut Esai dari Widy. Agen tidak meminta atau mengumpulkan data pribadi.
- Setelah terbit: cek HTTP 200, anchor persis, posisi di halaman, dan `rel` (dofollow/nofollow). Perbarui log; jika nofollow, jangan hitung sebagai backlink ranking.
- Ukur akumulasi referral domains/referrals di Search Console/analytics setelah 2–4 minggu, bukan jam.
- Prioritas perbaikan situs sebelum kampanye berikutnya: buat halaman statis untuk 5 post 404 (`2026-12-17-tempat-wisata-jawa-barat`, tiga post `2026-12-18`, dan `2026-12-19-wisata-indonesia`), tambah canonical/meta description/OG, rapikan duplikat (83 posting dalam 6 keluarga templat + 2 varian ide-bisnis), dan perbarui sitemap. Tanpa itu, tautan ke arsip berisiko menjebak pembaca ke halaman tipis/duplikat atau URL 404.