다시 만들기 (node + playwright, ffmpeg, numpy 필요)
1) node shoot.js reel.html <프레임폴더> 30 19
2) python3 sound.py fx.wav
3) ffmpeg -framerate 30 -i <프레임폴더>/%04d.jpg -i fx.wav -c:v libx264 -pix_fmt yuv420p -crf 20 -c:a aac -shortest ../nurseway-reality-12-first-month-vs-1year.mp4
다음 편: reel.html 의 S 배열(시간, 자막, 장면)과 sound.py 의 효과음 시간만 바꿔요.
