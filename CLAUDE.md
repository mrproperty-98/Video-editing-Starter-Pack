# Claude Video Starter — peraturan repo

Repo ni ialah "otak" untuk edit video TikTok (9:16) guna Claude. Baca fail ni sebelum buat apa-apa video.

## 1. Pilih akaun dulu
Setiap akaun TikTok ada brand kit sendiri dalam `styles/brands/<akaun>/`.
Sebelum buat video, tanya / pastikan video ni untuk akaun mana, dan guna **hanya** brand kit akaun tu.

| Akaun | Brand kit | Projek | Status |
|---|---|---|---|
| Akaun Saya | `styles/brands/akaun-saya/` | `projects/akaun-saya/` | isi `brand.md` dulu; avatar dalam `avatar/poses/` |

- Projek baru masuk `projects/<akaun>/<nama-video>/` (footage dalam `assets/`).
- Jangan campur brand: logo, warna, end card dan CTA satu akaun tak boleh masuk video akaun lain.
- Kalau brand kit belum diisi, tanya pemilik repo warna, font, logo dan CTA dulu. Jangan teka.

## 2. Aliran kerja (wajib ikut)
1. **Faham footage:** semak panjang, resolusi, audio. Kalau footage 16:9, reframe ke 9:16 (1080×1920).
2. **Cadangan dulu:** untuk video lebih ~15 saat, hantar satu mesej cadangan ringkas: hook, susunan babak,
   gaya caption, efek, mood muzik. Tunggu pemilik pilih. Video pendek atau arahan yang jelas → terus buat.
3. **Preview dulu:** sentiasa hantar **preview** (resolusi rendah/cepat) untuk disemak.
4. **"final render"** — buat render penuh kualiti **hanya** bila pemilik tulis "final render".
5. Video siap masuk `out/` (tidak di-commit ke git).

## 3. Talking head — apa yang Claude buat
- Buang senyap panjang, "erm", dan ayat yang silap/diulang (jump cut). Kekalkan suara asal.
- Subtitle auto ikut masa perkataan (word-by-word atau 2–4 perkataan sebaris), font brand.
- Hook teks besar dalam 3 saat pertama.
- Zoom punch-in pada ayat penting (jangan setiap ayat).
- B-roll / gambar produk bila sebut sesuatu yang boleh ditunjuk — guna footage pemilik sahaja.
- End card + CTA ikut brand kit.
- Jangan cipta visual, nombor, harga, testimoni atau screenshot palsu.

## 4. Bunyi — muzik + SFX dalam setiap video
- **Muzik:** satu muzik latar bawah suara (lebih kurang −18 dB, duck bila orang bercakap).
  Sumber: lagu yang pemilik bagi (`music/` atau `projects/.../assets/bgm/`), muzik dijana, atau CC0/CC BY (credit dalam `assets/bgm/CREDITS.md`).
  ❌ Jangan guna lagu artis atau sound yang di-rip dari TikTok. Trending sound → tambah sendiri dalam app TikTok.
- **SFX:** guna `sfx/` (lihat `sfx/manifest.csv`). Sikit tapi tepat — setiap SFX mesti ada sebab yang nampak di skrin.
- Urutan: `scripts/add-music.sh` dulu, lepas tu `scripts/add-sfx.sh`.

      scripts/add-music.sh in.mp4 music/track.mp3 dengan-muzik.mp4
      scripts/add-sfx.sh dengan-muzik.mp4 out/siap.mp4 woosh@0 pop@1.2 kaching@7:0.8

- Kenyaringan: −14 LUFS, true peak ≤ −1 dBTP bila ada suara.

## 5. Layout 9:16
- Saiz 1080×1920, 30 fps.
- Teks penting antara 230 px dan 1330 px dari atas, dan jauh dari 130 px sebelah kanan (butang TikTok).
- Jangan regangkan (stretch) footage.

## 6. Font
- `fonts/` ada Anton, Bebas Neue dan Poppins ExtraBold (lesen OFL — boleh guna komersial).
- Salin fail font ke `assets/fonts/` projek bila guna, dengan `@font-face`.

## 7. Skills
Senarai dan cara pasang dalam `SKILLS.md`. Ringkasnya:
- **HyperFrames** (`hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use`) — enjin utama: caption, teks, overlay, render.
- **FFmpeg Skill** — potong, trim, buang senyap, reframe, export, semak fail sebelum hantar (`check.py --platform tiktok`).
- **Effects** — efek talking head yang ikut muka (zoom, spotlight, kad glass, dll).
- **Bang Motion** — hanya bila diminta: opener, promo, kinetic typography.
Baca `SKILL.md` setiap skill sebelum guna. Peraturan repo ni menang kalau bercanggah dengan skill.

## 8. Connector
- **Google Drive:** footage boleh diambil terus dari Drive. Cuba tarik fail dulu sebelum minta pemilik upload semula.
- **Apify:** untuk tarik data video rujukan / trend (contoh: hook video viral dalam niche). Untuk **rujukan sahaja** —
  jangan muat turun dan repost video orang lain.

## 9. TikTok Community Guidelines (WAJIB)
Setiap video mesti lulus `guidelines/tiktok-community-guidelines.md` sebelum preview dan sebelum final render.
Sertakan blok "CG check" dalam setiap mesej preview. Kalau ragu, tanya pemilik.

## 10. Simpan style yang menjadi
Bila pemilik suka satu video dan bagi nama style (contoh "style kad glass"), simpan resipinya dalam
`styles/recipes/<nama-style>.md` (layout, font, warna, efek, SFX, masa) dan tambah satu baris di bawah.
Lepas tu, bila pemilik sebut nama style tu, ikut resipi tu.

| Nama style | Resipi | Projek rujukan |
|---|---|---|
| style avatar | `styles/recipes/style-avatar.md` | _(projek pertama korang)_ |
| style break phone | `styles/recipes/break-phone.md` | _(projek pertama korang)_ |

### Style "Avatar"
Bila pemilik sebut "style avatar": ikut `styles/recipes/style-avatar.md`. Avatar 3D badan penuh (atas stool) dari
`styles/brands/<akaun>/avatar/poses/` jadi pembentang, tukar pose ikut emosi, warna bilik tukar setiap beat, kinetic type
dan kad glass di kolum kosong. Kalau folder pose kosong, minta pemilik buat avatar dulu ikut `AVATAR.md`.
Jangan guna avatar akaun lain.

### Style "Break Phone"
Bila pemilik sebut "style break phone": ikut `styles/recipes/break-phone.md`. Rakaman muka pemilik sendiri dalam phone
senget, kepala keluar dari bingkai guna matte ISNet (`scripts/matte/`). Proses matte berat (~35 min untuk 43 s):
beritahu pemilik anggaran masa sebelum mula.

## 11. Benda berbayar
Kredit API, suara AI, avatar berbayar: tanya dulu, dan sentiasa tawarkan cara percuma.
Suara AI (contoh ElevenLabs): buat **satu take** sahaja setiap kali untuk jimat kredit.
