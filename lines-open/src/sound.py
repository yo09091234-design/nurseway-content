"""효과음 합성 (numpy). python3 sound.py out.wav — 장면 시간은 reel.html 의 setT 와 맞춰요."""
import sys, wave, numpy as np
SR = 44100; T = 20.5
a = np.zeros(int(SR * T))
def tone(f, d, vol=.4, dec=6):
    t = np.arange(int(SR * d)) / SR
    return vol * np.sin(2 * np.pi * f * t) * np.exp(-dec * t) * np.minimum(1, t * 200)
def put(s, at):
    i = int(at * SR); a[i:i + len(s)] += s[:len(a) - i]
pop = lambda: tone(1200, .08, .25, 40)
click = lambda at: (put(tone(420, .06, .35, 30), at), put(tone(260, .07, .3, 30), at + .05))
for at in [0.05, 3.2, 7.6, 12.6]: put(pop(), at)
for k in range(3): put(tone(880, .15, .22, 10), 0.4 + k * .25)          # 알람 삐삐
for at in [5.1, 8.9, 13.7, 15.0]: click(at)                              # 3-way 딸깍
for k in range(6): put(tone(660 + k * 40, .12, .12, 12), 9.4 + k * .42)   # 약 들어가는 소리
for k, f in enumerate([523, 659, 784, 1047]): put(tone(f, .5, .3, 5), 17.3 + k * .12)  # 마무리
a = np.clip(a, -1, 1)
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
