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
put(tone(660, .9, .45, 3), 5.7); put(tone(523, 1.2, .45, 3), 6.15)          # 콜벨 띵동
for k in range(6): put(tone(960, .15, .3, 4), 8.15 + k * .3)                 # 모니터 알람 삐삐삐
t = np.arange(int(SR * .9)) / SR
ring = .22 * (np.sin(2*np.pi*440*t) + np.sin(2*np.pi*480*t)) * (np.sin(2*np.pi*20*t) > 0)
put(ring, 10.7); put(ring, 11.9)                                             # 전화벨
put(tone(392, .6, .3, 4), 13.4); put(tone(330, .9, .3, 3), 13.8)             # 식었다 (뚱땅)
for k, f in enumerate([523, 659, 784]): put(tone(f, .5, .3, 5), 15.6 + k * .12)  # 마무리
a = np.clip(a, -1, 1)
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
