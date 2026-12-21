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
ding = lambda at: [put(tone(f, .25, .22, 8), at + k * .1) for k, f in enumerate([784, 1047])]
for at in [1.1, 4.1, 7.1, 10.1, 13.1]: ding(at)                                     # 1년 차 등장
for k in range(8): put(tone(1568, .1, .16, 15), 3.3 + k * .14)                       # 펌프 알람
for k in range(3): put(tone(440, .3, .18, 4), 6.4 + k * .35)                         # 전화 신호
for k in range(4): put(tone(1047, .12, .18, 12), 9.3 + k * .25)                      # 콜벨
put(tone(196, .5, .3, 3), 10.4)                                                      # 털썩
for k, f in enumerate([523, 659, 784]): put(tone(f, .5, .3, 5), 15.6 + k * .12)    # 마무리
a = np.clip(a, -1, 1)
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
