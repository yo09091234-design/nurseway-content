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
for k in range(4): put(tone(988, .15, .25, 10), 0.4 + k * .5)                       # 경고
A = lambda st, en: [put(tone(880, .15, .18, 10), st + k * .45) for k in range(int((en - st) / .45))]
B = lambda st, en: [put(tone(1175, .08, .18, 20), st + k * .18) for k in range(int((en - st) / .18))]
C = lambda st, en: put(tone(660, en - st, .14, .3), st)
A(3.3, 5.5); B(5.8, 8); C(8.3, 10.4)                                                 # 5호 · 7호 · 9호
A(10.6, 13); B(10.8, 13); C(11.0, 13)                                                # 합창
for k in range(3): put(tone(880 + k * 110, .1, .22, 20), 13.2 + k * .5)             # 확인
for k, f in enumerate([523, 659, 784]): put(tone(f, .5, .3, 5), 15.6 + k * .12)    # 마무리
put(tone(880, .15, .08, 10), 17.6)                                                   # 환청
a = np.clip(a, -1, 1)
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
