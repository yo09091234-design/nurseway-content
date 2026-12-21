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
put(tone(392, .4, .25, 5), 0.3); put(tone(523, .3, .25, 6), 0.6)                     # 깜짝
for k in range(3): put(tone(220, .6, .1, 3), 3.2 + k * .7)                           # 후~
put(tone(1000, .5, .22, 6), 5.8); put(tone(750, .5, .22, 6), 6.1)                    # 어?
for k in range(8): put(tone(110 + (k % 2) * 20, .25, .12, 6), 8.1 + k * .28)       # 덜컹
for k in range(5): put(tone(900 - k * 60, .15, .12, 10), 10.8 + k * .4)            # 째깍
for k in range(4): put(tone(1800 + k * 150, .05, .16, 30), 13.3 + k * .12)           # 반짝
for k, f in enumerate([523, 659, 784]): put(tone(f, .5, .3, 5), 15.6 + k * .12)    # 마무리
a = np.clip(a, -1, 1)
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
