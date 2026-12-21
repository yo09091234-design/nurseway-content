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
put(tone(330, .4, .25, 5), 0.7); put(tone(311, .6, .25, 4), 1.1)                  # 참음
for k in range(2): put(tone(1319, .35, .25, 6), 3.2 + k * .5); put(tone(1047, .35, .25, 6), 3.45)  # 딩동
for k in range(6): put(tone(988, .12, .3, 12), 6.2 + k * .3)                        # 삐삐
for k in range(2): put(tone(784, .15, .25, 12), 9.3 + k * .2)                       # 처방 알림
for k in range(5): put(tone(600 + k * 120, .06, .2, 30), 12.3 + k * .08)           # 휘익
for k, f in enumerate([523, 659, 784, 1047]): put(tone(f, .3, .25, 6), 13.6 + k * .1)  # 드디어
for k, f in enumerate([523, 659, 784]): put(tone(f, .5, .3, 5), 15.6 + k * .12)    # 마무리
a = np.clip(a, -1, 1)
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
