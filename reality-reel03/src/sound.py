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
for k, f in enumerate([1047, 1319, 1568]): put(tone(f, .6, .12, 4), 0.3 + k * .25)   # 새벽 반짝
put(tone(330, .5, .2, 5), 3.6); put(tone(294, .7, .2, 4), 4.0)                  # 쉿, 조용
for k, f in enumerate([660, 740, 830]):                                          # 콜벨 세 개
    put(tone(f, .5, .35, 4), 5.7 + k * .35); put(tone(f * .8, .7, .35, 3), 5.9 + k * .35)
put(tone(1400, .08, .25, 40), 8.6)                                               # 채혈 딸깍
for k in range(3): put(tone(500 + k * 120, .12, .3, 18), 10.7 + k * .5)        # 커피 하나씩
for k, f in enumerate([523, 659, 784, 1047]): put(tone(f, .5, .2, 4), 13.1 + k * .15)  # 해 뜸
for k, f in enumerate([523, 659, 784]): put(tone(f, .5, .3, 5), 15.6 + k * .12)  # 마무리
a = np.clip(a, -1, 1)
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
