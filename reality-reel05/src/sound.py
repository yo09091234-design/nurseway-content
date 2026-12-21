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
for k, f in enumerate([523, 659, 392]): put(tone(f, .25, .25, 8), 0.15 + k * .3)  # D E N
for k in range(6): put(tone(1047, .12, .3, 15), 3.2 + k * .28)                     # 알람 삐삐
for k, f in enumerate([784, 988]): put(tone(f, .3, .2, 6), 6.9 + k * .15)          # 쌩쌩
put(tone(330, .8, .25, 3), 9.2); put(tone(262, 1.0, .25, 2), 9.7)                  # 졸린 소리
for k in range(4): put(tone(880 + k * 110, .1, .22, 20), 12.1 + k * .5)            # 하나씩
put(tone(196, .8, .35, 3), 14.2)                                                    # 털썩
for k, f in enumerate([523, 659, 784]): put(tone(f, .5, .3, 5), 15.6 + k * .12)    # 마무리
a = np.clip(a, -1, 1)
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
