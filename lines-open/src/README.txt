다시 만들기 (node + playwright, ffmpeg, numpy 필요)
- 실습 캡처: node grab.js <threeway.html> <aline.html>  (사이트 public/sims 파일을 써도 돼요)
- 게시물·스토리: python3 build.py  → ../01~03.png, ../story.png
- 릴스: node shoot.js reel.html <프레임폴더> 30 20.5 → python3 sound.py fx.wav →
  ffmpeg -framerate 30 -i <프레임폴더>/%04d.jpg -i fx.wav -c:v libx264 -pix_fmt yuv420p -crf 20 -c:a aac -shortest ../nurseway-3way-aline-open-reel.mp4
