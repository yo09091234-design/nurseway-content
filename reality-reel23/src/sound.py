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
ding = lambda at: [put(tone(880, .35, .28, 6), at), put(tone(698, .5, .28, 5), at + .3)]
for at in [0.4, 1.6]: ding(at)                                                         # 콜벨
for at in [3.4, 4.5]: ding(at)                                                         # 띵동
put(tone(1000, .6, .25, 4), 5.9)                                                       # 땡 (전자레인지)
for k in range(6): put(tone(1500, .07, .2, 20), 8.3 + k * .18)                        # 삐삐삐
for k in range(3): put(tone(300 - k * 30, .5, .12, 4), 10.8 + k * .6)                 # 쿨쿨
for k in range(12): put(tone(2000, .04, .2, 30), 13.1 + k * .1)                       # 알람
for k, f in enumerate([523, 659, 784]): put(tone(f, .5, .3, 5), 15.6 + k * .12)    # 마무리
a = np.clip(a, -1, 1)
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
