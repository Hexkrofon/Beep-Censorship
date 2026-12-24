"""Tahan tombol samping mouse = mic dibisukan di Windows dan beep berbunyi."""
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

ditahan = False
fase = 0


def saat_klik(x, y, button, pressed):
    global ditahan
    if button.name == TOMBOL:
        ditahan = pressed


def proses_audio(outdata, frames, time, status):
    global fase
    if ditahan:
        t = (np.arange(frames) + fase) / SAMPLE_RATE
        outdata[:, 0] = VOLUME * np.sin(2 * np.pi * FREKUENSI * t)
        fase += frames
    else:
        outdata.fill(0)


# mic default Windows
perangkat = AudioUtilities.GetMicrophone()
antarmuka = perangkat.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
mic = cast(antarmuka, POINTER(IAudioEndpointVolume))
status_awal = mic.GetMute()

listener = mouse.Listener(on_click=saat_klik)
listener.start()

try:
    with sd.OutputStream(samplerate=SAMPLE_RATE, channels=1, latency="low",
                         callback=proses_audio):
        print(f"Aktif. Tahan tombol mouse '{TOMBOL}' untuk sensor. Ctrl+C untuk keluar.")
        sebelumnya = False
        while True:
            sekarang = ditahan
            if sekarang != sebelumnya:
                mic.SetMute(1 if sekarang else status_awal, None)
                sebelumnya = sekarang
            sd.sleep(5)
except KeyboardInterrupt:
    print("\nDimatikan.")
finally:
    mic.SetMute(status_awal, None)
    listener.stop()