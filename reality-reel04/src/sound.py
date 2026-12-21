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
put(tone(988, .3, .25, 6), 3.2); put(tone(1319, .4, .25, 6), 3.35)            # 자신감 반짝
for k in range(3): put(tone(880 + k * 110, .1, .25, 20), 5.65 + k * .35)       # 체크 체크 체크
put(tone(196, .5, .45, 3), 8.2); put(tone(185, 1.0, .45, 2), 8.7)                # 두둥
for k in range(3): put(tone(880 + k * 110, .1, .2, 20), 10.65 + k * .35)       # 체크
put(tone(220, .6, .35, 4), 11.75)                                                # 앗 (낮은 소리)
for k, f in enumerate([523, 659, 784]): put(tone(f, .4, .2, 5), 13.2 + k * .12) # 다짐
for k, f in enumerate([523, 659, 784]): put(tone(f, .5, .3, 5), 15.6 + k * .12)  # 마무리
a = np.clip(a, -1, 1)
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
