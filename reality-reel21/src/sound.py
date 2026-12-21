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
click = lambda at: [put(tone(3000, .02, .2, 80), at), put(tone(2200, .02, .18, 80), at + .05)]
for at in [6.0, 6.35, 6.7, 7.05]: click(at)                                        # 톡톡
put(tone(392, .4, .25, 5), 3.5); put(tone(330, .5, .22, 4), 3.9)                     # 음…
for k in range(6): put(tone(880 + k * 40, .05, .08, 20), 8.3 + k * .3)              # 두근
put(tone(1400, .12, .25, 15), 10.0)                                                  # 콕
for k, f in enumerate([659, 784, 1047]): put(tone(f, .3, .3, 7), 10.7 + k * .1)    # 성공!
for k in range(4): put(tone(1800 + k * 150, .05, .16, 30), 13.3 + k * .12)           # 반짝
for k, f in enumerate([523, 659, 784]): put(tone(f, .5, .3, 5), 15.6 + k * .12)    # 마무리
a = np.clip(a, -1, 1)
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
