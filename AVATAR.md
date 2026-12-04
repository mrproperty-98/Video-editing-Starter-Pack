# Buat avatar 3D guna ChatGPT

Avatar ni untuk **style avatar** (dan mana-mana video yang guna pembentang avatar). Hasil akhir: 7 pose PNG latar telus
dalam `styles/brands/<akaun>/avatar/poses/`.

## Langkah 1: Gambar rujukan
Sediakan 1–2 gambar muka korang yang jelas (cahaya depan, tak pakai filter). Pakai baju yang korang nak avatar pakai.

## Langkah 2: Watak utama (pose talk)
Dalam ChatGPT, upload gambar dan tampal:

> Create a 3D stylized character of the person in this photo, same face, glasses and hairstyle. Pixar-like 3D render,
> realistic proportions. Wearing [baju, contoh: navy blazer, black shirt, black shoes]. Full body, sitting on a black
> bar stool with a chrome base, facing the camera, both palms open, calm smile. Plain pure white background, soft studio
> light, no shadow on the background, no text. Portrait 2:3.

Ulang sampai muka betul-betul mirip. **Simpan gambar ni**: semua pose lain mesti ikut watak yang sama.

## Langkah 3: Pose lain (dalam chat yang sama)
Upload balik gambar watak tadi dan minta satu pose setiap kali, kekalkan baju, stool, latar putih dan sudut kamera:

| Nama fail | Prompt pose |
|---|---|
| `open` | both palms up, excited, mouth open |
| `explain` | one hand raised, other hand forward, explaining |
| `steeple` | fingertips touching in a steeple, confident grin |
| `think` | hand on chin, slight frown, thinking |
| `idea` | index finger up, a small yellow light bulb above the finger |
| `point` | pointing at the camera, wink |

> Same character, same outfit, same bar stool, same camera angle and size, plain pure white background. New pose: [pose].

Tip: boleh minta 3 pose sebaris dalam satu gambar ("a sheet of 3 poses side by side, evenly spaced").

## Langkah 4: Masukkan ke repo
1. Upload gambar ke sesi Claude (atau letak link Drive).
2. Prompt:
   > Ni avatar akaun [akaun]. Buang latar, samakan saiz dan kedudukan, simpan sebagai pose dalam
   > styles/brands/[akaun]/avatar/poses/ (talk, open, explain, steeple, think, idea, point). Buat PR.
3. Claude guna `scripts/avatar/cut_stool_sheet.py` (sheet) atau `scripts/avatar/cutout.py` (satu gambar).

## Peraturan
- Avatar korang sendiri sahaja. Jangan buat avatar orang lain atau watak kartun terkenal.
- Video yang guna avatar 3D: ON label "AI-generated" masa upload TikTok.
