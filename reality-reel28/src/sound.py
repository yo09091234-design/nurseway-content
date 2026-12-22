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
for k, f in enumerate([784, 988, 1175]): put(tone(f, .22, .25, 9), 0.3 + k * .12)        # 기분 좋은 출근
for k in range(4): put(tone(1568, .12, .25, 18), 3.3 + k * .2)                            # 콜벨
put(tone(660, .15, .2, 12), 5.8); put(tone(880, .15, .2, 12), 6.0)                        # 투약
for k in range(4): put(tone(988 if k % 2 == 0 else 784, .18, .25, 8), 8.3 + k * .22)      # 알람
put(tone(392, .4, .25, 5), 10.8); put(tone(311, .5, .25, 4), 11.2)                        # 차갑다
for k, f in enumerate([523, 659, 784, 1047]): put(tone(f, .25, .3, 8), 13.2 + k * .1)     # 안정
for k, f in enumerate([523, 659, 784]): put(tone(f, .5, .3, 5), 15.6 + k * .12)           # 마무리
a = np.clip(a, -1, 1)
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
