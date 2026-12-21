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
put(tone(196, .5, .35, 3), 0.6); put(tone(185, .9, .35, 2), 1.1)                    # 두둥
for k, f in enumerate([659, 784]): put(tone(f, .3, .2, 6), 3.7 + k * .2)            # 여유
for k in range(3): put(tone(1319, .3, .25, 7), 6.2 + k * .8); put(tone(1047, .3, .25, 7), 6.45 + k * .8)  # 콜벨
for k in range(8): put(tone(988, .12, .22, 12), 10.0 + k * .25)                     # 알람
put(tone(147, 1.2, .35, 1.5), 12.3)                                                  # 정적
for k, f in enumerate([523, 659, 784]): put(tone(f, .5, .3, 5), 15.6 + k * .12)    # 마무리
a = np.clip(a, -1, 1)
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
