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
ring = lambda at, n, f, v: [put(tone(f, .1, v, 15), at + k * .14) for k in range(n)]
ring(0.3, 8, 1568, .2)                                                                # 알람
ring(3.1, 6, 1568, .14); ring(5.6, 4, 1568, .14); put(tone(392, .2, .3, 20), 6.3)    # 1번 · 2번(탁)
ring(8.1, 6, 1568, .16)                                                              # 3번
ring(10.6, 10, 1760, .25); put(tone(196, .5, .35, 3), 11.2)                          # 4번 벌떡
for k in range(5): put(tone(600 + k * 120, .06, .2, 30), 13.3 + k * .08)            # 휘익
for k, f in enumerate([523, 659, 784]): put(tone(f, .5, .3, 5), 15.6 + k * .12)    # 마무리
a = np.clip(a, -1, 1)
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
