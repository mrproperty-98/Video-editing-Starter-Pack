# Resipi style: Break Phone (talking head dalam phone senget, kepala keluar dari bingkai)

> **Trigger:** bila pemilik sebut **"style break phone"**, bina video ikut resipi ni.
> Video ni guna **rakaman muka dan suara pemilik sendiri** (contoh selfie dalam kereta). Tiada avatar, tiada suara AI.
> ⚠️ Proses matte berat: lebih kurang **35 minit untuk video 43 saat** pada CPU. Rancang masa.

## 1. Apa dia
- Komposisi **HyperFrames**, 9:16, 1080×1920, 30 fps, 40–45 saat.
- Rakaman dimainkan dalam **phone tanpa jenama, senget −3°**, di bahagian bawah set studio yang cerah.
  **Kepala/topi pemilik keluar melepasi bingkai atas phone** (frame break). Di atas phone: kinetic words, satu kata kunci
  besar setiap beat, poster dan gambar produk sebenar akaun.
- **Lapisan (z):** `back` (set cerah, bayang lantai, logo, gelang halftone) → `#cam` › `#phone` (badan bezel, skrin
  dengan salinan A, salinan B yang keluar) → `front` (kinetic text, kata kunci, pixel burst, garisan, kursor, kad, form) → audio.

## 2. Proses footage (`scripts/breakphone/cut.py` + `scripts/matte/`)
Salin `scripts/breakphone/cut.py` ke `projects/<akaun>/<nama>/tools/cut.py`.
1. **Transkrip** rakaman mentah: `npx hyperframes transcribe … -m small -l ms` (ulang `-m medium` pada bahagian kabur).
   Semak nombor dan nama lebih dari sekali. Jangan tunjuk angka yang tak pasti: tanya pemilik.
2. **Senarai potong** dalam `SEGS` (saat sumber yang **disimpan**): buang senyap awal/akhir dan jeda > 0.3 s (simpan ~0.1 s
   setiap sisi; cari senyap dengan `silencedetect=noise=-30dB:d=0.18`).
   `python3 tools/cut.py cut RAW.mp4` → `assets/media/screen.mp4` (1080×1920) + `assets/audio/vo.wav`.
3. **Matte (ISNet):** sekali sahaja `bash scripts/matte/get-isnet.sh`, kemudian
   `python3 -I ../../../scripts/matte/isnet_matte.py ~/.cache/isnet/isnet-general-use.onnx assets/media/screen.mp4 tools/matte.mp4 3`
   dan `python3 -I ../../../scripts/matte/fill_holes.py tools/matte.mp4 tools/matte_f.mp4` (topi bercorak jadi padat).
   `python3 tools/cut.py fg` → `assets/media/fg.webm` (atas 1080×1080, VP9 + alpha).
   - ISNet mesti nampak **seluruh frame**; crop bahagian atas sahaja buat topi jadi lut sinar.
4. Semak matte dengan contact sheet (`fps=1/2,crop=1080:860:0:0,tile=11x2`) sebelum bina.

## 3. Phone (frame break)
- Phone lebar 700 px (65%), kiri 190, atas `PT`; radius badan 84, bezel gradien gelap dengan rim nipis, bayang besar;
  skrin 656×1166 pada 22,22, radius 62. Skala footage 656/1080 = 0.6074.
- Senget pada `#phone`: `transformPerspective 2160, rotationX 5, rotation −3`; terapung lembut (y −8, rotation −2.4, sine yoyo).
- **Salinan A** (`screen.mp4`) diklip oleh skrin. **Salinan B** (`fg.webm`) dalam kotak klip yang berakhir tepat di tepi atas
  skrin, jadi hanya bahagian di atas tepi yang nampak, dilukis atas bezel. Wrapper B ada
  `drop-shadow(0 11px 14px rgba(0,0,0,.4))` (bayang yang beri rasa kedalaman).
- Kedua-dua salinan dapat tween sama: `y: 0 → −OFF` selama 17 frame, `back.out(1.7)` pada 0.05 s.
- **Geometri:** atas topi dalam px skrin `h = hat_top_src × 0.6074` (ukur baris atas median matte). Tinggi keluar
  `b ≈ 200–230 px`. `OFF = h + b`. `PT = 1920 − 1166 − 22 + OFF` supaya footage masih sampai bawah kanvas.
- `#cam` (seluruh kanvas, origin 50% 100%): zoom 0.74–0.84 bila poster atau form perlu ruang, punch-in 1.04–1.05 pada
  nombor besar, 1.0 selain itu. Di hujung phone turun 120 px dan pudar, form gelongsor ke tengah.

## 4. Grafik (lapisan depan)
- `kline`: setiap perkataan terbang masuk dari offset rawak (±90 x, −70…50 y, ±14°, skala .6, blur 10 → 0) ikut masa
  perkataan, Inter 700 50–64 px; perkataan penting dapat garis bawah atau blok highlight. Satu baris (≤ ~30 aksara).
- `big`: kata kunci Anton 110–330 px, slam (skala 1.7 + blur → 1, goncang kecil) atau naik; blok highlight.
- `pixels`: letupan petak kabur warna aksen yang berkelip guna `steps()`.
- `halftone`: gelang titik SVG di belakang nombor besar, berputar perlahan.
- `stroke`: garisan SVG dilukis (`stroke-dashoffset`).
- Kursor masuk dan klik kata kunci; kaunter 0 → 50% untuk peratus.
- `card`: kad gambar putih dengan tag Anton, dan tindanan poster 3D senget guna **poster sebenar akaun**.
- CTA: kad form glass dengan logo, medan contoh ditaip ("Nama anda", "01X-XXX XXXX", jangan nombor yang nampak sebenar), butang.
- Layout: teks 230–1150 px dari atas, jauh dari 160 px kanan; tiada benda penting atas kepala.
- Guna `hyperframes-registry` dulu untuk blok siap (pixel burst, halftone, kinetic text) sebelum bina sendiri.

## 5. Bunyi
- Suara = rakaman asal pemilik (potong sahaja, jangan ganti suara, jangan percepatkan).
- Muzik latar (lesen jelas) ditambah selepas render dengan `scripts/add-music.sh`, kemudian SFX dengan `scripts/add-sfx.sh`.
  Sasaran −14 LUFS, ≤ −1 dBTP.
- SFX: glitch pada pixel burst, hit pada slam kata kunci, boom pada nombor hook, woosh pada garisan, mouse-click pada
  kursor, pop pada kad, kaching pada harga, keyboard-typing pada form.

## 6. Peraturan
- Render preview dengan `-q draft`, final dengan `-q delivery` hanya bila pemilik tulis **"final render"**.
- Semak setiap preview dengan FFmpeg Skill `check.py --platform tiktok` dan contact sheet; sertakan blok CG check.
- Footage, matte dan suara jangan masuk git; bina semula dari rakaman mentah ikut §2.
