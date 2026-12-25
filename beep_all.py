"""Tahan tombol samping mouse = mic dan semua aplikasi di-mute, hanya beep yang bunyi."""
import os
from ctypes import POINTER, cast

import numpy as np
import sounddevice as sd
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
from pynput import mouse

TOMBOL = "x2"      # ganti "x2" kalau tidak bereaksi
FREKUENSI = 1000   # Hz
VOLUME = 1       # 0.0 - 1.0
SAMPLE_RATE = 48000
# aplikasi perekam/streaming, jangan di-mute
KECUALI = {"tiktok live studio.exe", "mediasdk_server.exe", "obs64.exe"}

ditahan = False
baru_diklik = False
beep_aktif = False
fase = 0


def saat_klik(x, y, button, pressed):
    global ditahan, baru_diklik
    if button.name == TOMBOL:
        ditahan = pressed
        if pressed:
            baru_diklik = True


def proses_audio(outdata, frames, time, status):
    global fase
    if beep_aktif:
        t = (np.arange(frames) + fase) / SAMPLE_RATE
        outdata[:, 0] = VOLUME * np.sin(2 * np.pi * FREKUENSI * t)
        fase += frames
    else:
        outdata.fill(0)


def ambil_mic():
    perangkat = AudioUtilities.GetMicrophone()
    antarmuka = perangkat.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
    return cast(antarmuka, POINTER(IAudioEndpointVolume))


def mute_semua(mic):
    """Mute mic + semua aplikasi selain script ini. Simpan kondisi awalnya."""
    tersimpan = [(mic, mic.GetMute())]
    for sesi in AudioUtilities.GetAllSessions():
        if sesi.Process and (sesi.Process.pid == os.getpid()
                             or sesi.Process.name().lower().startswith("python")):
            sesi.SimpleAudioVolume.SetMute(0, None)  # pastikan beep tidak di-mute
            continue
        if sesi.Process and sesi.Process.name().lower() in KECUALI:
            continue
        volume = sesi.SimpleAudioVolume
        tersimpan.append((volume, volume.GetMute()))
    for volume, _ in tersimpan:
        volume.SetMute(1, None)
    return tersimpan


def pulihkan(tersimpan):
    for volume, awal in tersimpan:
        volume.SetMute(awal, None)


def main():
    global beep_aktif, baru_diklik
    mic = ambil_mic()
    tersimpan = []

    listener = mouse.Listener(on_click=saat_klik)
    listener.start()

    try:
        with sd.OutputStream(samplerate=SAMPLE_RATE, channels=1, latency="low",
                             callback=proses_audio):
            print(f"Aktif. Tahan tombol mouse '{TOMBOL}' untuk sensor. Ctrl+C untuk keluar.")
            while True:
                sensor = ditahan or baru_diklik
                baru_diklik = False
                if sensor and not beep_aktif:
                    tersimpan = mute_semua(mic)
                    beep_aktif = True
                elif not sensor and beep_aktif:
                    beep_aktif = False
                    pulihkan(tersimpan)
                    tersimpan = []
                sd.sleep(50 if sensor else 10)
    except KeyboardInterrupt:
        print("\nDimatikan.")
    finally:
        pulihkan(tersimpan)
        listener.stop()


if __name__ == "__main__":
    main()