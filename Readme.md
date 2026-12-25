# Sensor Beep untuk Streaming

Tahan tombol samping mouse untuk menyensor suaramu dengan bunyi beep secara manual. Dibuat untuk Windows.

## Isi

| File | Saat tombol ditahan |
|---|---|
| `beep_mic.py` | Mic default di-mute, beep berbunyi. Suara game dan musik tetap terdengar. |
| `beep_all.py` | Mic dan suara aplikasi lain di-mute, hanya beep yang terdengar. |
| `beep_audio.py` | Suara aplikasi lain di-mute, beep berbunyi. Mic tetap menyala. |

Jalankan salah satu saja.

## Instalasi

Butuh Python 3. Install library-nya:

```powershell
pip install sounddevice numpy pynput pycaw comtypes
```

## Cara Pakai

Jadikan mic yang kamu pakai sebagai mic default (Settings > System > Sound > Input), lalu buka terminal di folder program.

Sensor mic saja:

```powershell
python beep_mic.py
```

Sensor suara aplikasi saja:

```powershell
python beep_audio.py
```

Sensor semua suara:

```powershell
python beep_all.py
```

Tahan tombol mouse sebelum berkata kasar, lalu lepas setelah selesai. Tekan `Ctrl+C` untuk keluar.

Di OBS atau TikTok LIVE Studio, pastikan audio desktop/sistem menangkap output default Windows, tempat beep berbunyi.

## Pengaturan

Ubah di bagian atas file:

| Variabel | Nilai sekarang | Keterangan |
|---|---|---|
| `TOMBOL` | `"x2"` | Tombol samping mouse. Kalau tidak bereaksi, coba `"x1"`. |
| `FREKUENSI` | `1000` | Nada beep (Hz). |
| `VOLUME` | `1` (`beep_mic.py`, `beep_all.py`), `0.2` (`beep_audio.py`) | Rentang 0.0 - 1.0. Nilai 1 sangat keras, disarankan `0.2`. |
| `KECUALI` | TikTok LIVE Studio, MediaSDK_Server, OBS | Aplikasi yang tidak ikut di-mute (`beep_all.py` dan `beep_audio.py`). Tulis nama proses dengan huruf kecil. |

## Kalau Beep Tidak Terekam

1. Jalankan satu script saja.
2. Coba `beep_mic.py`. Kalau beep terekam di sini tetapi tidak di `beep_all.py`, kemungkinan ada aplikasi perekam yang ikut di-mute.
3. Lihat nama proses yang punya sesi audio, lalu tambahkan aplikasi perekamnya ke `KECUALI`:

```powershell
python -c "from pycaw.pycaw import AudioUtilities as A; [print(s.Process.name() if s.Process else 'System Sounds') for s in A.GetAllSessions()]"
```

4. Di OBS, hapus hotkey Push-to-mute yang memakai tombol mouse yang sama.

## Keterbatasan

- Proses Python lain dan aplikasi di `KECUALI` tetap bersuara saat tombol ditahan.
- Sensor manual: kata yang sudah terucap sebelum tombol ditekan tidak bisa ditarik lagi.
- `beep_all.py` dan `beep_audio.py` hanya me-mute aplikasi di output default Windows. Kamu juga tidak mendengar suara game selama tombol ditahan.
- Aplikasi yang mengambil audio secara langsung bisa mengabaikan mute Windows.
- Tombol samping tetap menjalankan fungsi aslinya (misalnya Back/Forward di browser).
- Jangan menutup terminal saat tombol masih ditahan, supaya audio tidak tertinggal dalam keadaan mute.

Selalu tes dengan merekam di OBS sebelum live.