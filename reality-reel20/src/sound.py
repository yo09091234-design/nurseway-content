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
for at in [0.05, 3, 5.5, 8, 10.5, 13, 15.5]: put(pop(), at)
click = lambda at: [put(tone(3000, .02, .2, 80), at), put(tone(2200, .02, .18, 80), at + .05)]
for at in [0.5, 1.0, 3.4, 3.7, 4.0, 11.0]: click(at)                                 # 딸깍
put(tone(392, .4, .25, 5), 5.9); put(tone(311, .5, .25, 4), 6.2)                     # 어?
for k in range(5): put(tone(1600 - k * 200, .06, .18, 30), 8.3 + k * .06)            # 슝
for k in range(4): put(tone(1800 + k * 150, .05, .16, 30), 13.3 + k * .12)           # 와르르
for k, f in enumerate([523, 659, 784]): put(tone(f, .5, .3, 5), 15.6 + k * .12)    # 마무리
a = np.clip(a, -1, 1)
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
