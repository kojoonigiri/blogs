# Kojoonigiri.biz.id — audit SEO/AEO 2026-12-26

## Lingkup

- Root `https://kojoonigiri.biz.id/` (landing Kojo Onigiri).
- Blog `/blogs/` dan 26 artikel di `content/posts/`.
- Sitemap, robots, dan halaman statis post.

Temuan live awal: root dan `/blogs/` memakai shell SPA yang sama; halaman post juga shell identik. Konten dimuat client-side dari GitHub API, sehingga title/meta OG/JSON-LD/canonical unik tidak ada di HTML. Sitemap duplikat `/blogs/` dan tanpa trailing slash. Robots tidak memakai directive `Sitemap`. Blog belum punya post properti/tanah, meski ada listing/backlink properti.

## Perbaikan yang disiapkan (lokal, belum push)

1. **26 halaman post statis** di `<slug>/index.html`:
   - title unik, meta description, canonical, OG/Twitter (title/description/image), `article:published_time/modified_time`.
   - JSON-LD `Article` + `BreadcrumbList` + `Organization`; image cover absolute (`/blogs/public/images/blog/...`).
   - isi artikel penuh dari Markdown, bukan shell SPA; header/footer dan CTA WhatsApp tetap.
   - related posts, tanggal, read time, author box "Tim Kojo Onigiri".
2. **`/blogs/index.html` statis** dengan 26 kartu artikel, meta/OG, canonical, JSON-LD `CollectionPage` + `ItemList` + `Organization`.
3. **`sitemap.xml`**: 1 entri `/blogs/` + 26 post dengan trailing slash; tanpa duplikasi/double slash. `update-sitemap.py` diperbaiki agar tidak mengulang bug ini.
4. **`robots.txt`** blog dengan `User-agent: *`, `Allow: /`, dan `Sitemap:` ke `/blogs/sitemap.xml`.

Verifikasi lokal: 26/26 post punya title unik, meta description, canonical, OG image, JSON-LD valid, tanpa SPA/loading; sitemap 27 URL unik dan semuanya path post ada; index memuat 26 kartu.

## Catatan EEAT/konten

- Author "Tim Kojo Onigiri" dipakai sebagai editorial/brand; belum ada halaman About/bio kredensial dan tanggal review. Tambahkan bio author, sertifikasi/pengalaman, dan update substantif bila ada.
- Banyak post masih pendek/generik (beberapa 272–292 kata); untuk topik kompetitif, perlu 800+ kata, sumber, dan struktur FAQ. Blog belum punya konten properti/tanah; itu penting untuk listing dan backlink.
- Konten food/wisata tidak otomatis mendukung listing properti; buat klaster properti terpisah dan hubungkan dengan internal link yang jujur.

## Langkah berikutnya

1. Konfirmasi push/deploy ke GitHub/live; cek ulang live HTML, JSON-LD (Rich Results Test), canonical, dan status URL.
2. Tambah halaman About/author dan data EEAT asli.
3. Publikasikan 1–2 artikel properti 800+ kata dengan foto asli; jangan kirim backlink sebelum ada destinasi statis.
4. Verifikasi data listing Rumah123/99.co (harga/aluar/luas/akses/ketersediaan) sebelum mengcopy atau mengedit. Lihat `social/rumah123-seo-aeo-listings.md`.
5. Monitoring: Search Console, GA4, AI Overview/mentions, dan inquiry; bedakan backlink dofollow/nofollow.

## Catatan deployment

Perubahan ini saya commit lokal sebagai commit lokal, tetapi push ke GitHub gagal karena token GitHub akun `kojoonigiri` tidak valid. Live belum ter-update; perlu push/autentikasi GitHub lewat kanal aman. Ada juga file modifikasi/untracked dari pekerjaan sebelumnya (`backlinks/kojoonigiri-log.md`, `social/backlink-rumah123.md`, helper scripts/xlsx) yang tidak saya gabungkan di commit.