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
put(tone(330, .15, .3, 20), 0.4); put(tone(262, .2, .3, 15), 0.6)                    # 현관 문
for k, f in enumerate([523, 659, 784, 1047]): put(tone(f, .15, .2, 10), 3.4 + k * .1)  # 다짐
put(tone(160, .6, .4, 4), 6.5)                                                       # 소파 털썩
for k in range(3): put(tone(1568, .1, .2, 15), 9.1 + k * .12)                        # 화들짝
put(tone(784, .4, .25, 6), 9.5); put(tone(1047, .5, .25, 6), 9.6)
put(tone(220, .3, .3, 10), 12.4)                                                     # 폰 툭
for k, f in enumerate([523, 659, 784]): put(tone(f, .5, .3, 5), 15.6 + k * .12)    # 마무리
a = np.clip(a, -1, 1)
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
