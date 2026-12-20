# Log Backlink — Kojo Onigiri

**Situs:** https://kojoonigiri.biz.id/blogs/
**Niche:** kuliner dan wisata Indonesia, fokus Bandung Raya / Jawa Barat
**Tanggal audit:** 18 Desember 2026; update 19 dan 20 Desember 2026 (WIB)
**Kuota:** 2–5 placement nyata per minggu (bukan per hari)
**Status minggu ini:** 0 placed, 0 submitted, 4 prepared (siap review, belum submit), 3 kandidat baru (1 prospect kerja, 1 blocked, 1 dibuang), 1 backup baru, 2 ditolak/blocked, 1 dibuang (YoExplore)

> Catatan: "prepared" = pitch/outline siap, belum diserahkan. Prepared **bukan** placement dan **bukan** backlink. Submission dan semua langkah yang butuh identitas/akun/dokumen pribadi dikerjakan Widy. Status akhir hanya `submitted`, `published`, `rejected`, atau `nofollow`; `prepared`/`backup`/`prospect` adalah tahap kerja, bukan placement. Baru yang `submitted`/`published`/`rejected`/`nofollow` dihitung dalam kuota.

---

## 1. Audit situs dan halaman target

### 1.1 Kondisi situs

| Metrik | Hasil | Catatan |
|---|---|---|
| Artikel di `content/posts` | 107 | 0 draft; menambah 4 post 20 Desember (jajanan-bandung, jajanan-indonesia, jajanan-lokal, tempat-wisata-jawa-barat) |
| Topik unik (base name) | 23 | 107 posting; 7 keluarga templat: jajanan-indonesia (16), tempat-wisata-jawa-barat (16), jajanan-lokal (15), wisata-indonesia (15), tempat-wisata-bandung (14), jajanan-bandung (13), ide-bisnis-kuliner-bandung (2) |
| Posting < 600 kata body | 97 | Mayoritas tembok/TOC ringan; 197–316 kata adalah pola harian |
| Posting 600–799 kata body | 9 | Kandidat target |
| Posting ≥ 800 kata body | 0 | Tidak ada naskah yang benar-benar panjang di arsip |
| URL bersih `/blogs/<slug>/` | 98 × HTTP 200 | 9 × 404: 5 post lama dan 4 post baru Desember 2026 |
| URL hash `#/post/<slug>` | 200 | Bukan halaman terpisah; fragment tidak dipakai Google untuk halaman baru |
| Canonical / meta OG / meta description | Tidak ada | Halaman bersih memuat artikel lewat JS; tanpa `<link rel=canonical>`, `og:title`, dan meta description. Risiko duplikat `/blogs/` vs `/blogs/<slug>/` dan preview sosial hilang |
| Sitemap | Hanya 10 URL; tanpa 2026-12-17 s/d 2026-12-20 | Sitemap lama dan tidak memuat post baru; perbarui setelah halaman statis dibuat |

**Temuan penting:**

1. **Hampir seluruh arsip adalah duplikat.** 91 dari 107 posting masuk 7 keluarga templat (13–16 varian tiap keluarga), plus 16 post lain. Ini bukan materi untuk dibangun backlink; mengklik ke 16 versi "jajanan-indonesia" hanya menyerahkan otoritas ke halaman tipis.
2. **Hanya 10 file ≥600 kata body**; 9 di 600–799 dan 0 ≥800. Log sebelumnya menghitung 15 karena termasuk frontmatter. Di level body, sisanya 197–587 kata atau tipis/duplikat.
3. **Sembilan artikel belum punya halaman bersih** (404): `2026-12-17-tempat-wisata-jawa-barat`, `2026-12-18-jajanan-lokal`, `2026-12-18-tempat-wisata-bandung`, `2026-12-18-tempat-wisata-jawa-barat`, `2026-12-19-wisata-indonesia`, dan empat post `2026-12-20` (`jajanan-bandung`, `jajanan-indonesia`, `jajanan-lokal`, `tempat-wisata-jawa-barat`). Sitemap tidak memuat post Desember ini.
4. **Tidak ada canonical/og/meta** dan isi artikel di-render JS. Untuk tautan, tetap pakai URL bersih 200; tapi sebaiknya tambahkan canonical self-referencing, meta description, dan isi statis agar preview/indeks tidak bergantung JS.
5. **Kualitas konten perlu dicek sebelum dipakai sebagai target tautan.** Banyak post generik/list, ada artefak terjemahan ("Kuliahan", "Kalduyai", "dabakas", "librari"), dan ada kekeliruan geografis (mis. Danau Toba dan "Ujung Gebang" dalam artikel "Bandung & sekitarnya"). Tidak ada halaman dengan nama pedagang, harga, atau catatan lapangan yang jelas. Karena itu target di bawah adalah pilihan terbaik yang tersedia, bukan bukti kualitas editorial. Sebelum submit, perkuat minimal satu target per kampanye dengan detail nyata, atau tunda pitch.
6. **Perbaikan site belum diterapkan** karena instruksi hari ini adalah audit + kumpulkan prospek. Perbaikan di atas menunggu approval Widy.

### 1.2 Target yang dipilih (1–3 per kampanye)

Kriteria: basis unik, URL bersih 200, ≥600 kata body, ada detail yang bisa dikutip, dan intent pembaca cocok dengan outlet. Kata di bawah adalah **body word count**, bukan termasuk frontmatter.

| Kampanye | Target utama | Kata (file) | Alasan pilih | Alternatif |
|---|---|---|---|---|
| A. Food editorial (Makan Sedap) | `2026-11-22-kuliner-bandung-untuk-vegan-panduan-makan-khas-kota-kembang-tanpa-daging` | 703 | Sudut unik (vegan di Bandung), praktis: nama hidangan, bumbu/kaldu yang perlu ditanyakan, dan tips membaca menu; tidak tumpang tindih templat harian | `2026-11-24-jajanan-bandung-panduan-menemukan-camilan-tradisional-khas-kota` (650); `2026-11-23-ide-bisnis-kuliner-bandung` (766) |
| B. Esai lokal (BandungBergerak) | `2026-11-24-jajanan-bandung-panduan-menemukan-camilan-tradisional-khas-kota` | 650 | Daftar camilan tradisional dengan kategori bahan, tips memilih, dan kapan/beliau; cocok untuk esai narasi/opini tentang satu hal yang sering dilewatkan saat menjelajah Bandung | `2026-11-23-ide-bisnis-kuliner-bandung` (766); `2026-11-25-tempat-makan-bandung-dalam-1-hari-rute-soto-martabak-dan-kopi-khas` (631) |
| C. Netizen (AyoNetizen) | `2026-11-23-ide-bisnis-kuliner-bandung` | 766 | Delapan ide konkret dan faktor pengembangan; hook "ide bisnis" lebih netizen daripada daftar rasa; cukup panjang untuk 1.000 karakter | `2026-11-24-jajanan-bandung-panduan-menemukan-camilan-tradisional-khas-kota` (650); `2026-11-21-kuliner-khas-bandung-7-rasa-yang-wajib-dicipi` (580 — di bawah 600, dipakai hanya jika outlet menerima) |
| D. Itinerary (TelusuRI) | `2026-11-25-tempat-makan-bandung-dalam-1-hari-rute-soto-martabak-dan-kopi-khas` | 631 | Rute satu hari dengan tiga berhenti konkret (soto, martabak Sunda, kopi tubruk), cocok untuk rubrik Itinerary dan memberi takeaway praktis | `2026-11-24-tempat-wisata-bandung-sekitarnya-5-destinasi` (683 — perbaiki kekeliruan Danau Toba/Ujung Gebang dulu); `2026-11-22-tempat-wisata-bandung-sekitarnya-1-hari-ritel-dan-langka` (622) |
| E. Backup (Cangkeman) | `2026-11-24-jajanan-bandung-panduan-menemukan-camilan-tradisional-khas-kota` | 650 | Panduan camilan tradisional konkret; cocok untuk esai/opini komunitas tentang satu hal yang sering dilewatkan saat menjelajah Bandung | `2026-11-23-jajanan-khas-bandung-camilan-tradisional` (625); `2026-11-21-kuliner-khas-bandung-7-rasa-yang-wajib-dicipi` (580) |

URL target (gunakan dengan slash di akhir):

- A: `https://kojoonigiri.biz.id/blogs/2026-11-22-kuliner-bandung-untuk-vegan-panduan-makan-khas-kota-kembang-tanpa-daging/`
- B: `https://kojoonigiri.biz.id/blogs/2026-11-24-jajanan-bandung-panduan-menemukan-camilan-tradisional-khas-kota/`
- C: `https://kojoonigiri.biz.id/blogs/2026-11-23-ide-bisnis-kuliner-bandung/`
- D: `https://kojoonigiri.biz.id/blogs/2026-11-25-tempat-makan-bandung-dalam-1-hari-rute-soto-martabak-dan-kopi-khas/`
- E: `https://kojoonigiri.biz.id/blogs/2026-11-24-jajanan-bandung-panduan-menemukan-camilan-tradisional-khas-kota/`

Verifikasi halaman (browser, 20 Desember): judul dan H1 cocok dengan slug; jumlah kata body sesuai tabel; tidak ada canonical/meta description; URL target/backup HTTP 200. Sembilan URL 404 di arsip bukan target; jangan dijadikan destinasi.

---

## 2. Prospek

| Outlet | URL | Guidelines dicek | Tanggal | Status | Placement | Rel | Anchor | Verifikasi |
|---|---|---|---|---|---|---|---|---|
| Makan Sedap | https://makansedap.id/kirim-artikel | Min 300 karakter; tulisan asli & belum tayang di media lain; 0–3 foto opsional; redaksi menyunting; gratis; balasan via email/WA; link dan kebijakan AI tidak diatur | 2026-12-18 (dicek ulang 20-12) | prepared | belum ditempatkan | tidak diatur; cek setelah terbit | "panduan makan khas Bandung untuk vegan" | belum terbit |
| BandungBergerak.id — Esai | https://bandungbergerak.id/kirim-karya | Esai 800–1.200 kata; Word; foto profil + foto/ilustrasi pendukung; pengantar dan pengenalan diri di email; topik apa pun; balasan ±1 minggu; gratis; link dan kebijakan AI tidak diatur | 2026-12-18 (dicek ulang 20-12) | prepared | belum ditempatkan | tidak diatur; cek setelah terbit | "panduan camilan tradisional khas Bandung" | belum terbit |
| AyoNetizen (Ayobandung.id) | https://www.ayobandung.id/ayo-netizen/0113/29042025/hal-yang-mesti-kamu-persiapkan-untuk-menulis-di-ayobandungid | Min 1.000 karakter (termasuk spasi); orisinal, bukan plagiat, bukan hasil AI; KTP, foto diri, bio ≤3 kalimat, WhatsApp; 2+ foto/ilustrasi max 2 MB; dashboard penulis atau email; butuh akun/identitas | 2026-12-18 (dicek ulang 20-12) | prepared (Widy menulis) | belum ditempatkan | tidak diatur; cek setelah terbit | "ide bisnis kuliner di Bandung" | belum terbit; identitas/KTP/NIK/NPWP/rekening/foto hanya Widy |
| TelusuRI | https://telusuri.id/submisi/ | 700–1.500 kata di luar keterangan foto; asli & belum terbit di media mana pun; PUEBI; tanpa kata klise ("puas", "surga", "eksotis", "hidden gem") dan tanpa listicle generik; 5–10 foto landscape/portrait minimal 1366×768; gratis; honorarium Rp100.000 per naskah; balasan ≤7 hari kerja; editing ≤1 minggu; hak cipta penulis; boleh reuse minimal 1 bulan setelah tayang; link tidak diatur | 2026-12-18 (dicek ulang 20-12) | prepared | belum ditempatkan | tidak diatur; cek setelah terbit | "rute makan Bandung dalam satu hari" | belum terbit; naskah 800–1.200 kata + 6–8 foto tetap harus disiapkan Widy |
| Cangkeman | https://cangkeman.id/ikut-nyangkem | Login Google; karya asli & belum terbit di media mana pun termasuk blog pribadi; rubrik Artikel; tanpa minimal kata di halaman; gratis; link tidak diatur | 2026-12-17 | backup | belum ditempatkan | tidak diatur; cek setelah terbit | "panduan camilan tradisional khas Bandung" | belum terbit; butuh akun Google |
| Travels ID | https://travels.id/id/guest-post/ | 500–1.500 kata; 100% orisinal, tanpa AI; maks 2 dofollow; gratis = tanpa link; berbayar $50/1 tahun, $100/3 tahun, $500 lifetime | 2026-12-17 | rejected | — | — | — | — |
| De Java | https://www.dejava.net/penulis-tamu | 700 kata; tautan nofollow; kirim `konten@dejava.net`; balasan ±1 minggu (hanya dari snippet) | 2026-12-17 | blocked | — | — | — | — |
| Mojok.co — Esai | https://mojok.co/kirim-artikel/ | Esai min 800 kata di body email; asli & belum terbit; hak cipta penulis; boleh reuse 1 minggu setelah tayang; konfirmasi ≤7 hari; rubrik utama Rp525.000 (belum pajak); kontributor baru wajib nama/alamat KTP, NIK, NPWP (jika ada), WhatsApp, email, rekening bank, medsos, foto, atribusi; link dan kebijakan AI tidak diatur | 2026-12-19 | prospect | belum ditempatkan | tidak diatur; cek setelah terbit | "ide bisnis kuliner di Bandung" | belum terbit; identitas/KTP/NIK/NPWP/rekening/foto hanya Widy |
| YoExplore | https://yoexplore.co.id/tulisan-tamu/ | Guest post min 1.000 kata + 1 gambar; asli; 1 backlink hanya ke profil medsos pribadi; tautan ke bisnis komersial/afiliasi dilarang | 2026-12-19 | dropped (tidak memenuhi kualifikasi) | — | — | — | — |
| Good News From Indonesia (GNFI) | https://www.goodnewsfromindonesia.id/page/menulis-gnfi | 500–1.000 kata (tanpa judul/sumber); orisinal, belum terbit, tanpa clickbait/komersial/SARA/hoaks; EYD; sapaan "Kawan GNFI"/"Kawan"; tautan/embed valid boleh; moderasi 3×24 jam; gratis; **kebijakan dofollow tidak diatur**; konten komersial dilarang | 2026-12-20 (baru) | prospect | belum ditempatkan | tidak diatur; cek setelah terbit | "panduan makan khas Bandung untuk vegan" | belum terbit; butuh konfirmasi bahwa tautan ke blog usaha dianggap tidak komersial; naskah 500–1.000 kata non-promosi |
| FoodieID | https://foodieid.com/write-for-us/ | Halaman 500 Internal Server Error; panduan tidak bisa diverifikasi (snippet pencarian menyebut dofollow backlink dan email) | 2026-12-20 (baru) | blocked | — | — | — | tidak terverifikasi; coba lagi nanti; jangan submit tanpa panduan |
| Sismanto.ID | https://sismanto.id/kirim-artikel-guest-post/ | 800–5.000 kata; orisinal, belum terbit, bukan AI mentah; 1 tautan eksternal relevan, atribut ditentukan redaksi; gratis, tanpa honorarium; kategori Travel; nilai Ahlussunnah wal Jamaah An-Nahdliyah; tidak promosi langsung; tinjauan 2–5 hari kerja | 2026-12-20 (baru) | dropped (relevansi rendah) | — | — | — | Bukan media kuliner/wisata; opini/keagamaan; 1 link; tidak diprioritaskan |
| Bandung Review — Citizen Journalism | https://bandungreview.com/citizenjournalism | 200–350 kata, dua bahasa (ID/EN), .doc/.docx, tema wisata Bandung, anggota terdaftar, kirim email dengan data pribadi | 2026-12-20 (baru) | backup (terlalu pendek) | — | — | — | 200–350 kata terlalu pendek untuk backlink ranking; bisa branding/community; butuh akun anggota/data pribadi |

**Alasan keputusan:**

- **GNFI prospect:** relevan (kuliner/wisata), gratis, kurasi jelas 3×24 jam, dan tautan/embed diizinkan. Namun aturannya melarang unsur komersial dan tidak menyebut dofollow; tautan ke blog usaha perlu konfirmasi redaksi. Karena itu prospek, bukan pitch siap kirim.
- **FoodieID blocked:** halaman 500; panduan tidak bisa diverifikasi. Snippet tidak cukup untuk menjanjikan dofollow atau syarat. Log blocked dan lanjut ke outlet lain.
- **Sismanto dropped:** relevansi rendah (opini/keagamaan, bukan media kuliner/wisata), hanya 1 tautan eksternal, dan tidak ada honorarium. Bukan prioritas untuk kampanye kuliner/wisata.
- **Bandung Review backup:** lokal dan relevan, tetapi 200–350 kata terlalu pendek untuk backlink ranking; nilainya branding/community. Jangan dihitung dalam kuota.
- **Makan Sedap, BandungBergerak, TelusuRI, Cangkeman:** relevan, gratis/editorial, dan tidak meminta KTP. TelusuRI adalah prospek kuat dengan standar editorial jelas dan honorarium, tetapi menuntut 5–10 foto dan naskah 700–1.500 kata; pitch di bawah hanya kerangka/outline, belum naskah lengkap.
- **AyoNetizen:** relevan dan gratis, tetapi mensyaratkan KTP/foto diri/akun. Semua langkah itu harus dikerjakan Widy; jangan kirim draf AI.
- **Mojok:** otoritas editorial tinggi dan honorarium jelas, tetapi mensyaratkan KTP/NIK/NPWP/rekening/foto untuk kontributor baru. Semua itu hanya Widy yang mengisi dan mengirim; agen tidak meminta atau mengumpulkan data pribadi. Sudut Esai masih perlu keputusan Widy; kandidat, bukan placement.
- **YoExplore dibuang:** aturannya hanya memberi 1 backlink ke profil medsos pribadi dan melarang tautan bisnis komersial/afiliasi. Blog ini adalah properti usaha, sehingga tidak bisa memakai aturan itu sebagai backlink dofollow. Juga ciri jaringan guest post; bukan pilihan yang relevan.
- **Travels ID ditolak:** dofollow hanya pada paket berbayar. Membayar per posting untuk tautan dofollow masuk pola paid link, di luar aturan ini.
- **De Java blocked:** halaman tidak dapat diambil (respons private/internal network); panduan hanya dari snippet pencarian. Jangan dianggap terverifikasi; minta link/akses langsung ke Widy.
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
> Saya ingin mengirim esai untuk kanal Esai tentang menjelajah Bandung dengan berjalan kaki dan berhenti di warung kecil: bukan daftar tempat, melainkan urutan kejadian — dari pagi sampai malam — dan apa yang membuat satu hari terasa enak atau batal di tengah kota.
>
> Saya membaca panduan Anda: esai 800–1.200 kata, opini atau narasi, sumber disebut dalam kalimat. Sudut yang saya ajukan: (1) dua rute yang berbeda kebutuhan pembeli/pendaki/wisatawan; (2) titik di mana jarak dan cuaca mengubah pengalaman; (3) hal yang tidak tertulis di peta — akses, tempat istirahat, dan harga camilan; (4) penutup yang jujur soal mana yang layak dicoba.
>
> Saya akan menyertakan satu tautan ke panduan camilan tradisional Bandung dengan anchor "panduan camilan tradisional khas Bandung". Esai ini asli, belum terbit di media lain, dan tidak berisi promosi.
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
> Saya ingin mengirimkan tulisan untuk kanal Ayo Netizen tentang ide bisnis kuliner di Bandung: bukan daftar rasa, melainkan delapan model usaha yang layak dicoba dan faktor yang paling sering membuatnya gagal.
>
> Sudut: (1) warung khas Sunda, kafe minimalis, kios bakso/mie kocok, jajanan kering, food truck, es krim/dawet, nasi goreng/mie goreng, dan jasa tumpeng/ojem; (2) bahan baku, sanitasi, modal, lokasi, promosi, dan konsistensi; (3) satu kisah kecil yang membuat salah satu model terasa realistis; (4) pesan singkat: mulai dari model yang paling dekat dengan sumber daya dan kebiasaan membeli warga.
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
**Anchor:** "panduan camilan tradisional khas Bandung".
**Catatan:** butuh akun Google; jangan kirim kalau karya pernah dipublish di blog pribadi/media sosial. Link policy tidak diatur — cek `rel` setelah terbit.

### 3.5 TelusuRI — itinerary baru

**Kanal:** email `editorial@telusuri.id`, format doc atau Google Docs, subjek `Itinerary – Rute Makan Bandung dalam Satu Hari`, lead di badan email, 6–8 foto terlampir.
**Penting:** TelusuRI mensyaratkan 700–1.500 kata, 5–10 foto, PUEBI, tanpa kata klise, dan naskah asli yang belum terbit. Rubrik Itinerary boleh feature/listicle, tetapi jangan listicle generik. Pitch di bawah adalah outline; naskah lengkap + foto tetap harus disiapkan Widy. Reuse boleh setelah minimal 1 bulan, bukan 1 minggu.

> Halo Tim TelusuRI,
>
> Saya Widy, penulis kuliner dan wisata dari Bandung Raya. Saya ingin mengusulkan naskah untuk rubrik Itinerary: rute makan Bandung dalam satu hari yang jujur soal waktu, kuota, dan ketersediaan stok — bukan daftar tempat yang hanya dikutip dari review.
>
> Sudut yang saya ajukan: (1) pagi soto Bandung di kawasan Hilir Sunda, dengan tips datang sekitar 20 menit setelah jam pulang; (2) martabak Sunda di dekat pusat kota, membedakannya dari martabak Manado dan memilih yang baru digoreng; (3) kopi tubruk sebagai penutup, dengan catatan kafein; (4) cara membaca menu dan harga serta mengantisipasi kebersihan; (5) rencana cadangan jika suatu tempat tutup atau terlalu ramai.
>
> Naskah 800–1.200 kata (di dalam rentang 700–1.500 Anda), PUEBI, tanpa listicle generik dan tanpa kata "surga", "eksotis", atau "hidden gem", dengan 6–8 foto landscape/portrait dan keterangan. Saya akan menyertakan satu tautan ke panduan rute kami "Tempat Makan Bandung dalam 1 Hari" dengan anchor "rute makan Bandung dalam satu hari", hanya sebagai rujukan bahwa rute itu sudah dipetakan. Jika link tidak diizinkan, saya hapus dan tetap menyebutkan judulnya.
>
> Apakah sudut dan panjang ini sesuai? Saya bisa menyesuaikan rubrik (Travelog/Interval) dan mengirim draf plus foto.
>
> Terima kasih,
> Widy — Kojo Onigiri

**Yang disiapkan:** outline 5 poin, draf 800–1.200 kata, 6–8 foto berhak jelas, bio singkat.
**Catatan:** jangan klaim pengalaman/wawancara yang belum ada; isi dengan catatan lapangan nyata. Link policy tidak diatur — cek `rel` setelah terbit. Jika nofollow, catat sebagai brand/traffic, bukan backlink ranking.

### 3.6 Mojok.co — Esai (prospect)

**Kanal:** email `redaksi@mojok.co`, subjek `Esai`, naskah di-copy-paste di body email (bukan lampiran), minimal 800 kata. Kontributor baru wajib data identitas + scan KTP/NIK/NPWP/foto. Semua itu hanya Widy yang mengisi dan mengirim; agen tidak meminta/mengumpulkan data pribadi.
**Destinasi:** `https://kojoonigiri.biz.id/blogs/2026-11-23-ide-bisnis-kuliner-bandung/`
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

### 3.7 Good News From Indonesia — prospek baru

**Kanal:** dashboard GNFI (daftar akun → "Tulis Artikel Sekarang" → pilih topik → unggah foto sampul minimal 1000px → tulis intro + label → status "Terbit" → submit; redaksi meninjau maks 3×24 jam, Senin–Jumat).
**Penting:** GNFI melarang unsur komersial dan tidak menyebut dofollow. Pitch di bawah non-promosi; tautan ke blog usaha hanya sebagai sumber kontekstual, dan harus dikonfirmasi ke redaksi dulu.
**Destinasi:** `https://kojoonigiri.biz.id/blogs/2026-11-22-kuliner-bandung-untuk-vegan-panduan-makan-khas-kota-kembang-tanpa-daging/`
**Anchor:** "panduan makan khas Bandung untuk vegan"

> Halo Tim GNFI,
>
> Saya Widy, penulis kuliner dan wisata dari Bandung Raya. Saya ingin menulis esai 500–1.000 kata tentang bagaimana kuliner khas Bandung tetap bisa dinikmati oleh pembaca yang menghindari daging: tanpa membangun narasi promo, tapi menjelaskan apa yang perlu ditanyakan ke warung — kaldu, bumbu, sambal, dan sayur — serta mengapa pertanyaan itu sering lebih berguna daripada label "vegan" di papan menu.
>
> Sudut yang saya ajukan: (1) tiga hidangan khas yang sering muncul dan versi tanpa daging; (2) cara membaca keterangan menu dan bertanya dengan sopan; (3) satu pengamatan kecil soal perbedaan antara "tanpa daging" dan "tanpa bahan hewani"; (4) penutup yang jujur: bukan semua warung bisa diandalkan, jadi kehati-hatian tetap bagian dari pengalaman.
>
> Tulisan asli, belum terbit, tanpa clickbait atau promosi, dan mengikuti gaya "Kawan GNFI". Saya akan menyertakan satu tautan kontekstual ke panduan kami dengan anchor "panduan makan khas Bandung untuk vegan", hanya sebagai rujukan praktis. Jika redaksi menilai tautan ini masih terasa komersial, saya hapus dan tetap menyebutkan judulnya.
>
> Apakah sudut dan panjang ini sesuai? Saya siap menyesuaikan dengan panduan SEO GNFI.
>
> Terima kasih,
> Widy — Kojo Onigiri

**Yang disiapkan:** outline 4 poin, draf 500–1.000 kata non-promosi, bio, dan gambar berhak jelas.
**Catatan:** cek `rel` setelah terbit; jika nofollow, catat brand/traffic, bukan backlink ranking. Jangan submit sebelum konfirmasi soal tautan/commercial.

---

## 4. Kuota mingguan dan langkah berikutnya

| Item | Jumlah |
|---|---|
| Kuota placement/minggu | 2–5 |
| Placed (terverifikasi live) | 0 |
| Submitted | 0 |
| Prepared siap kirim/review | 4 |
| Prospect (belum dipersiapkan penuh) | 1 (Mojok) + 1 baru (GNFI) |
| Backup | 1 (Cangkeman) + 1 baru (Bandung Review) |
| Ditolak/blocked | 2 (Travels ID, De Java) + 1 baru (FoodieID) |
| Dibuang (tidak memenuhi kualifikasi) | 1 (YoExplore) + 1 baru (Sismanto) |

- Hari ini hanya audit dan kumpulkan prospek. **Tidak ada yang di-submit**, karena submission butuh draf lengkap, foto, kontak email/WhatsApp, dan/atau akun/identitas Widy (khususnya AyoNetizen, Cangkeman, dan Mojok). Saya tidak membuat akun palsu atau mengisi data placeholder.
- Kuota masih tersisa (0/5 dipakai). Jika Widy mengirim empat pitch utama, total 4 placement — masih di kuota 2–5. GNFI baru masuk hitungan jika Widy memutuskan menyiapkan dan mengirimkannya; itu akan jadi kelima, masih di kuota.
- Mojok dan GNFI tidak dihitung sebagai prepared karena syarat identitas/KTP/NIK/NPWP/rekening/foto (Mojok) atau verifikasi tautan/commercial (GNFI). Agen tidak meminta atau mengumpulkan data pribadi.
- Setelah terbit: cek HTTP 200, anchor persis, posisi di halaman, dan `rel` (dofollow/nofollow). Perbarui log; jika nofollow, jangan hitung sebagai backlink ranking.
- Ukur akumulasi referral domains/referrals di Search Console/analytics setelah 2–4 minggu, bukan jam.
- Prioritas perbaikan site sebelum kampanye berikutnya: buat halaman statis untuk 9 post 404 (5 post lama dan 4 post 20 Desember), perbarui sitemap (hanya 10 URL), tambah canonical/meta description/OG, rapikan duplikat (91 post dalam 7 keluarga templat + 16 post lain), dan perkuat konten target dengan detail nyata. Tanpa itu, tautan ke arsip berisiko menjebak pembaca ke halaman tipis/duplikat atau URL 404.
