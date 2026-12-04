# Resipi style: Avatar (avatar 3D duduk atas stool + kinetic type + bilik tukar warna)

> **Trigger:** bila pemilik sebut **"style avatar"**, bina video ikut resipi ni.
> Pemilik **tak perlu rakam muka**: avatar 3D dia yang jadi pembentang, suara guna voiceover (rakaman sendiri atau suara AI).
> Avatar dibuat guna ChatGPT (lihat `AVATAR.md`) dan disimpan dalam `styles/brands/<akaun>/avatar/poses/`.

## 1. Apa dia
- Komposisi **HyperFrames**, 9:16, 1080×1920, 30 fps, 35–60 saat, satu idea, satu CTA.
- Pembentang = **avatar 3D badan penuh duduk atas stool bar**. Sekeliling dia: label, kaunter, blok kata kunci dan kad glass
  yang pop masuk. Antara bahagian bercakap, ada **insert skrin penuh** atas kertas grid.
- **Hook (~6 saat pertama):** pose `talk` dengan gerakan bob lembut ikut suara sahaja. Mula badan penuh, kemudian zoom ke separuh badan.
  **Tiada animasi mulut, mata atau tangan**: avatar kekal still, hanya badan bergerak sedikit (lebih cepat dibina).
- **Lepas hook:** tukar pose ikut emosi setiap beat (jadual bawah).
- **Warna latar tukar setiap beat**, ikut warna brand akaun, tak pernah ulang warna sama berturut-turut.

## 2. Set avatar (minimum 6 pose + talk)
Semua fail dalam `styles/brands/<akaun>/avatar/poses/`, PNG latar telus, **saiz dan kedudukan sama** supaya pose bertukar
tanpa melompat. Potong guna:

    python3 scripts/avatar/cut_stool_sheet.py styles/brands/<akaun>/avatar/source/sheet.png styles/brands/<akaun>/avatar/poses open explain steeple

(sheet = beberapa pose sebaris atas latar putih; nama ikut kiri ke kanan). Untuk satu gambar sahaja:
`python3 -I scripts/avatar/cutout.py ~/.cache/isnet/isnet-general-use.onnx in.png out.png` (model: `bash scripts/matte/get-isnet.sh`).

| Fail | Pose | Guna untuk |
|---|---|---|
| `talk.png` | tapak tangan terbuka, senyum tenang | hook sahaja |
| `open.png` | dua tapak tangan ke atas, teruja | fakta mengejutkan, "korang tahu tak…" |
| `explain.png` | satu tangan angkat, satu ke depan | terangkan point, senarai, langkah |
| `steeple.png` | hujung jari bertemu, yakin | rumusan, tip pakar, "jadi…" |
| `think.png` | tangan di dagu, berkerut | masalah, keraguan, soalan |
| `idea.png` | jari ke atas, mentol | penyelesaian, "sebenarnya…" |
| `point.png` | tunjuk ke kamera | CTA, panggil penonton ("kau") |

Peraturan:
- Satu pose satu beat. Pertukaran: squash 1.03/0.96 selama 0.12 s, kemudian `back.out(1.4)`.
- `point` dan `idea` boleh dicermin (`scaleX:-1`) supaya jari menghala ke kad. Pose lain jangan.
- Gerakan bercakap **lembut**: loudness suara purata ~0.6 s, y ≤ 7 px, sway ±0.6°, scaleY ≤ 1.008.
- Jangan buat animasi mulut, mata atau tangan pada avatar. Gerakan hanya bob lembut, tukar pose dan kamera.

## 3. Rupa
- Warna dan font dari `styles/brands/<akaun>/brand.md`.
- **Bilik:** warna rata brand yang tween 0.4 s setiap beat. Atasnya: bayang daun samar (opacity ~0.2), cahaya putih
  lembut di belakang avatar, bayang lantai, grain 7%.
- **Kamera** (`#cam`, origin di kepala): hook 1.0 → 1.85 (separuh badan); beat pose ≈1.25–1.38 dengan avatar dianjak
  ±200 px untuk buka ruang kolum kad; CTA balik 1.0. Push perlahan +3.5% dalam setiap beat; punch-in 1.06 pada 2–3 kata kunci.
- **Kinetic type / kad** dalam kolum kosong (lebar 120–950 px, tinggi 230–1330 px):
  label Inter 800 huruf besar 34–40 px; kata kunci Anton dalam blok warna aksen; kad glass (gelap 72% + blur, radius 28 px)
  untuk carta, dokumen bertanda, toggle iOS, kotak komen.
- **Insert skrin penuh** 1–2 kali: kertas grid cerah (notifikasi phone + cop) atau grid gelap. Wipe masuk/keluar; tukar pose
  dan kamera disembunyikan bawah insert.
- **Caption:** tengah, bawah pada y 1300: baris kecil Inter 800 (46 px) dalam **pil gelap** + blok kata kunci Anton.
  Tiada caption bila beat dah tunjuk perkataan sama secara besar.
- **End card:** logo/nama akaun, @username, butang FOLLOW (bunyi `pop`), nota kecil "Suara & avatar dijana AI" jika guna AI.

## 4. Bunyi
- Suara dinormalkan −16 LUFS; master akhir −14 LUFS, true peak ≤ −1 dBTP.
- SFX dari `sfx/`, setiap satu ada sebab: woosh pada zoom, counter pada kaunter, pop pada blok kata, notification pada UI phone,
  hit pada cop, toggle pada toggle, mouse-click pada kad. Plus muzik latar bawah suara.

## 5. Langkah bina
1. Projek baru `projects/<akaun>/<nama>/`.
2. Suara: rakaman sendiri atau **satu take** suara AI → `assets/audio/vo.mp3`.
   `python3 ../../../scripts/avatar/prep_audio.py assets/audio/vo.mp3` → `vo-norm.wav` + `tools/env.json` (loudness per frame untuk bob).
   `npx hyperframes transcribe` untuk masa setiap perkataan.
3. Salin pose yang perlu dari `styles/brands/<akaun>/avatar/poses/` ke `assets/poses/`.
4. Bina komposisi: jadual beat (warna bilik, pose + flip, kamera, caption, SFX) dalam satu skrip `tools/build.py`
   yang jana `index.html`, supaya senang ubah.
5. `npx hyperframes check --json` (safe zone, teks minimum 28 px), snapshot setiap beat, render draft untuk **preview**.
   Render penuh hanya bila pemilik tulis **"final render"**.
6. Mesej preview sertakan blok CG check; ON label AI-generated masa upload jika guna avatar/suara AI.
