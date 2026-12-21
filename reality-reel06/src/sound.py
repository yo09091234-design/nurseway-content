"""효과음 합성 (numpy). python3 sound.py out.wav — 장면 시간은 reel.html 의 S 와 맞춰요."""
import sys, wave, numpy as np
SR = 44100; T = 19
a = np.zeros(SR * T)
def tone(f, d, vol=.4, dec=6):
    t = np.arange(int(SR * d)) / SR
    return vol * np.sin(2 * np.pi * f * t) * np.exp(-dec * t) * np.minimum(1, t * 200)
def put(s, at):
    i = int(at * SR); a[i:i + len(s)] += s[:len(a) - i]
pop = lambda: tone(1200, .08, .25, 40)
for at in [0.05, 3, 6, 9, 12, 15.5]: put(pop(), at)
for k in range(4): put(tone(880, .12, .25, 10) + 0, 0.2 + k * .25)                 # 따르릉
for k in range(3): put(tone(700 + k * 60, .12, .2, 15), 3.6 + k * .5)              # 연습
for k in range(2): put(tone(425, .9, .22, 1), 6.3 + k * 1.3)                       # 뚜르르
put(tone(196, .5, .4, 3), 10.4); put(tone(185, 1.0, .4, 2), 10.9)                  # 두둥
for k in range(4): put(tone(880 + k * 110, .1, .22, 20), 12.2 + k * .5)            # S B A R
for k, f in enumerate([523, 659, 784]): put(tone(f, .5, .3, 5), 15.6 + k * .12)    # 마무리
a = np.clip(a, -1, 1)
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
