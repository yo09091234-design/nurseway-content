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
ding = lambda at, f: [put(tone(f, .25, .22, 8), at), put(tone(f * 1.25, .3, .22, 8), at + .12)]
ding(3.3, 659); ding(5.8, 698); ding(8.3, 784)                                      # 부탁 1·2·3
for k in range(6): put(tone(1047, .12, .22, 12), 10.7 + k * .2)                      # 콜벨 연타
put(tone(330, .3, .25, 6), 13.4); put(tone(262, .5, .25, 4), 13.7)                   # 갸우뚱
for k, f in enumerate([523, 659, 784]): put(tone(f, .5, .3, 5), 15.6 + k * .12)    # 마무리
a = np.clip(a, -1, 1)
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
