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
click = lambda at: put(tone(2600 + (at * 997 % 600), .02, .15, 90), at)
for k in range(24): click(0.2 + k * .1)                                                # 타닥타닥
ding = lambda at: [put(tone(880, .35, .28, 6), at), put(tone(698, .5, .28, 5), at + .3)]
ding(3.4)                                                                              # 콜벨
put(tone(392, .4, .25, 5), 5.9); put(tone(311, .5, .25, 4), 6.3)                     # 어?
for k in range(10): put(tone(1000, .05, .18, 30), 8.2 + k * .22)                      # 째깍
for k in range(40): click(10.6 + k * .055)                                             # 폭풍 타자
put(tone(1200, .08, .25, 30), 13.1)                                                    # 저장
for k, f in enumerate([523, 659, 784]): put(tone(f, .5, .3, 5), 15.6 + k * .12)    # 마무리
a = np.clip(a, -1, 1)
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
