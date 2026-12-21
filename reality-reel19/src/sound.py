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
typing = lambda at, n: [put(tone(2400 + (k % 3) * 300, .03, .12, 60), at + k * .09) for k in range(n)]
typing(0.4, 14); typing(3.4, 12); typing(8.3, 16)                                   # 키보드
put(tone(330, .4, .25, 5), 5.8); put(tone(262, .5, .25, 4), 6.1)                     # 헉
put(tone(880, .12, .2, 15), 10.7); put(tone(660, .2, .2, 10), 10.85)                 # 말 걸기
for k, f in enumerate([523, 659, 784, 1047]): put(tone(f, .3, .25, 6), 13.3 + k * .1)  # 로그아웃!
for k, f in enumerate([523, 659, 784]): put(tone(f, .5, .3, 5), 15.6 + k * .12)    # 마무리
a = np.clip(a, -1, 1)
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
