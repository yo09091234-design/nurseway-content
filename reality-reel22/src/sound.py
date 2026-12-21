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
for at in [3.4, 3.9, 4.4]: put(tone(1320, .1, .2, 25), at); put(tone(990, .1, .18, 25), at + .1)  # 카톡
for k in range(10): put(tone(140, .2, .12, 8), 5.8 + k * .2)                        # 부릉
for k, f in enumerate([523, 659]): put(tone(f, .4, .25, 5), 8.3 + k * .15)         # 따뜻
for k in range(4): put(tone(1800 + k * 150, .05, .16, 30), 10.8 + k * .12)           # 반짝
for at in [13.3, 13.6]: click(at)                                                      # 똑똑
for k, f in enumerate([523, 659, 784]): put(tone(f, .5, .3, 5), 15.6 + k * .12)    # 마무리
a = np.clip(a, -1, 1)
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
