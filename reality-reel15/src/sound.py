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
for k in range(4): put(tone(80, .18, .5, 12), 0.4 + k * .55); put(tone(70, .15, .4, 14), 0.6 + k * .55)  # 쿵쾅
put(tone(1319, .12, .25, 15), 3.4); put(tone(1760, .2, .25, 10), 3.55)               # 카톡 알림
for k in range(6): put(tone(900 + (k % 2) * 200, .05, .15, 30), 6.4 + k * .3)        # 스크롤
put(tone(220, .8, .35, 2), 9.3); put(tone(207, .8, .3, 2), 9.4)                     # 충격
for k, f in enumerate([523, 659, 784, 1047]): put(tone(f, .3, .25, 6), 12.3 + k * .1)  # 환호
for k, f in enumerate([523, 659, 784]): put(tone(f, .5, .3, 5), 15.6 + k * .12)    # 마무리
a = np.clip(a, -1, 1)
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
