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
zing = lambda at: [put(tone(1500 + k * 250, .05, .18, 30), at + k * .04) for k in range(5)]
for at in [0.5, 3.7, 6.7, 9.7, 12.7]: zing(at)                                       # 눈빛 찌릿
put(tone(262, .5, .25, 4), 4.3)                                                      # 시무룩
for k in range(4): put(tone(1047, .12, .2, 12), 6.1 + k * .15)                       # 콜벨
for k, f in enumerate([659, 784, 1047]): put(tone(f, .2, .22, 10), 10.2 + k * .1)   # 신남
put(tone(392, .5, .22, 4), 13.3); put(tone(330, .6, .22, 4), 13.6)                  # 휴…
for k, f in enumerate([523, 659, 784]): put(tone(f, .5, .3, 5), 15.6 + k * .12)    # 마무리
a = np.clip(a, -1, 1)
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
