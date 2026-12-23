Lanjutkan proyek website Silal Innovation Oasis (iO) di Webflow.

**Tujuan**
Website iO (bagian dari Silal) dibangun di Webflow site `Internal silal-io` (ID `6b28ece490b1ad214da5015c`) dan dipreview di https://silal-innovation-oasis.webflow.io. Nanti website ini diekspor, di-host di tempat lain, dan disambungkan ke Strapi. Karena itu build-nya harus rapi, BEM, memakai token sebagai Webflow Variables, memakai motion JS sendiri (GSAP), tanpa Webflow Interactions, dan aman untuk diekspor.

**Repo**
- `lainwebsite/silal-io`. Branch terbaru: `build/team`, berisi semua pekerjaan termasuk `build/home-about`.
- Kerjakan hanya di branch `build/*`.
- `main` dan branch lain adalah prototype Next.js milik klien: jangan disentuh, dan jangan di-merge ke arah mana pun.
- Jangan hapus `vercel.json`.

**Baca dulu sebelum mengerjakan apa pun**
1. `docs/claude-handoff.md`: state, ID, yang tersisa, jebakan Webflow, tools, dan cara cek.
2. `CLAUDE.md`: aturan, semua keputusan, dan change log.

**Yang sudah selesai (published ke webflow.io)**
- Home, About, Our Ecosystem, 404.
- Header + mobile menu.
- Footer desktop + mobile.
- Team (2 section sesuai Figma 1:6570) + Team detail (CMS "Team Members", credentials Rich Text, berisi data contoh).

Pekerjaan terakhir:
- Grid satu kolom diberi `1fr` agar tampil benar di Designer.
- Underline `go-link` sama dengan Vercel.
- Logo header mobile 46px.
- Menu terbuka sama dengan header.
- Foto leader di atas garis biru di mobile.
- Tab departemen: tablet 4 tile sejajar, HP 1 baris yang bisa di-swipe.

**Cara kerja wajib**
1. **Utamakan utility Webflow, hindari custom code.**
   - Semua nilai yang bisa masuk Style panel harus di sana: class, breakpoint main/medium/small/tiny, nilai yang di-link ke Variable.
   - Tidak boleh ada nilai yang masuk "Custom properties". Pakai `0px`, bukan `0`. Setiap grid wajib punya `grid-template-columns`. Pakai background longhand.
   - Custom code hanya untuk yang tidak bisa ditampung Webflow: pseudo-element, state `is-*`, hover dalam `@media (hover: hover)`, keyframes, dan script kecil.
2. **Kerjakan per section, agar hierarchy class jelas.** Satu section selesai dulu (desain → source → Webflow → cek), baru lanjut ke section berikutnya.
   - Root section: `section.<block>`. Di dalamnya `div.container`, lalu anak-anak `<block>__<element>`.
   - BEM hanya satu level. Komponen yang bersarang mendapat nama block sendiri.
   - Modifier ditulis sebagai combo class (`button button--ghost`), state memakai `is-*`, hook memakai `data-anim` / `data-cms`.
   - Pakai ulang utility global (`section`, `container`, `grid`, `stack`, `visually-hidden`, `eyebrow`, `button`, `go-link`) sebelum membuat class baru.
3. **Ubah `src/` dulu.** Jalankan `tools/build.py`, `tools/webflow-payload.py`, dan `tools/split-css.py`, baru terapkan ke Webflow lewat Webflow connector.
4. **Cek desain dulu, lalu riset, lalu tanya. Jangan menebak.**
   - Sumber desain: Figma `tLwjBWOwhQ9S7FP7kYavDL`, Vercel https://silal-io.vercel.app/full-site/…, dan zip artifact di `design-source/`.
   - Jangan ubah copy klien.
5. **Custom code site/page diganti utuh saat disimpan.** Baca ulang tepat sebelum menyimpan, dan hanya menambah isinya.
6. **Backup site sebelum perubahan besar.**
7. **Publish hanya ke webflow.io** (`customDomains: []`). Jangan pernah ke custom domain. Jangan sentuh site Webflow lain.
8. **Verifikasi sebelum bilang selesai.**
   - `tools/qa/compare.js`: staging dibandingkan dengan lokal di 1920/1440/768/390.
   - Screenshot di 390/768/1440.
   - 0 error di console.
9. **Catat setiap keputusan** dengan tanggal di `CLAUDE.md` (Decisions / Change log), lalu commit dan push ke branch kerja.
10. **Aturan umum:**
    - Tidak boleh ada script pihak ketiga baru.
    - Tidak boleh ada secret di repo, karena repo ini publik.
    - Jawab dalam bahasa Indonesia, singkat dan langsung.

**Masih terbuka, tanyakan ke aku**
- Hapus CMS item "Sample Profile" sekarang?
- Link kartu Team ke "Current Team Member": aku set di Designer, atau pakai workaround field URL?
- Merge `build/team` ke `build/home-about`?

**Utang teknis untuk save site-code berikutnya** (detail di handoff)
- Pindahkan CSS page head Ecosystem/Team/Team detail ke site head.
- Pindahkan script tap tab Team ke `motion.js`.
- Ganti `assetBase` ke commit assets terbaru.

**Halaman berikutnya**
<tulis di sini halaman/section yang mau dikerjakan + link Figma node>
