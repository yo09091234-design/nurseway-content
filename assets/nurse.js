// 널스웨이 간호사 캐릭터 (SVG). nurse(mood, w) → SVG 문자열. mood: happy | tired | shock | smile
// 스크럽(널스웨이 파랑) + 청진기 + 명찰 + 펜, 묶은 머리. 릴스 reel.html 에서 <script src="../../assets/nurse.js"> 로 불러요.
window.nurse = function (mood = 'smile', w = 300) {
  const skin = '#FFDCC4', skinD = '#F3C3A6', hair = '#3A2A26', scrub = '#2A86C6', scrubD = '#1F6FA8';
  const eyes = {
    smile: '<path d="M118 172 q10 -10 20 0" stroke="#2B2B2B" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M162 172 q10 -10 20 0" stroke="#2B2B2B" stroke-width="5" fill="none" stroke-linecap="round"/>',
    happy: '<path d="M116 170 q12 -14 24 0" stroke="#2B2B2B" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M160 170 q12 -14 24 0" stroke="#2B2B2B" stroke-width="6" fill="none" stroke-linecap="round"/>',
    tired: '<path d="M116 170 h24 M160 170 h24" stroke="#2B2B2B" stroke-width="5" stroke-linecap="round"/><ellipse cx="128" cy="176" rx="9" ry="5" fill="#2B2B2B"/><ellipse cx="172" cy="176" rx="9" ry="5" fill="#2B2B2B"/><path d="M116 186 q12 7 24 0 M160 186 q12 7 24 0" stroke="#B9A0C8" stroke-width="4" fill="none" stroke-linecap="round"/>',
    shock: '<circle cx="128" cy="172" r="10" fill="#fff" stroke="#2B2B2B" stroke-width="4"/><circle cx="172" cy="172" r="10" fill="#fff" stroke="#2B2B2B" stroke-width="4"/><circle cx="128" cy="173" r="4.5" fill="#2B2B2B"/><circle cx="172" cy="173" r="4.5" fill="#2B2B2B"/>',
  }[mood];
  const mouth = {
    smile: '<path d="M138 205 q12 12 24 0" stroke="#C0505A" stroke-width="5" fill="none" stroke-linecap="round"/>',
    happy: '<path d="M134 200 q16 26 32 0 z" fill="#C0505A"/>',
    tired: '<path d="M136 208 q7 -6 14 0 q7 6 14 0" stroke="#C0505A" stroke-width="4.5" fill="none" stroke-linecap="round"/>',
    shock: '<ellipse cx="150" cy="208" rx="9" ry="12" fill="#C0505A"/>',
  }[mood];
  const extra = mood === 'tired' ? '<path d="M200 128 q8 14 0 22 q-8 -8 0 -22z" fill="#8FD3FF"/>' :
                mood === 'shock' ? '<path d="M66 110 l-14 -14 M78 96 l-6 -20 M222 110 l14 -14 M210 96 l6 -20" stroke="#E0674F" stroke-width="5" stroke-linecap="round"/>' : '';
  return `<svg width="${w}" height="${w * 4 / 3}" viewBox="0 0 300 400" xmlns="http://www.w3.org/2000/svg">
  <!-- 머리 뒤, 묶은 머리 -->
  <circle cx="150" cy="62" r="30" fill="${hair}"/>
  <ellipse cx="150" cy="160" rx="80" ry="88" fill="${hair}"/>
  <!-- 몸: 스크럽 -->
  <path d="M60 400 L66 318 Q72 270 120 258 L180 258 Q228 270 234 318 L240 400 Z" fill="${scrub}"/>
  <path d="M66 318 Q60 300 44 330 L36 392 L66 400 Z" fill="${scrubD}"/>
  <path d="M234 318 Q240 300 256 330 L264 392 L234 400 Z" fill="${scrubD}"/>
  <!-- 목과 V넥 -->
  <rect x="132" y="228" width="36" height="40" rx="10" fill="${skinD}"/>
  <path d="M118 258 L150 304 L182 258 Z" fill="${skin}"/>
  <path d="M116 256 L150 308 L184 256" stroke="${scrubD}" stroke-width="7" fill="none" stroke-linejoin="round"/>
  <!-- 청진기 -->
  <path d="M112 262 Q100 320 132 338" stroke="#33414D" stroke-width="7" fill="none" stroke-linecap="round"/>
  <path d="M188 262 Q200 300 186 330" stroke="#33414D" stroke-width="7" fill="none" stroke-linecap="round"/>
  <circle cx="186" cy="338" r="12" fill="#C9D3DB" stroke="#33414D" stroke-width="5"/>
  <!-- 명찰과 펜 -->
  <rect x="88" y="340" width="40" height="26" rx="5" fill="#fff"/><rect x="94" y="348" width="28" height="4" rx="2" fill="${scrub}"/><rect x="94" y="356" width="18" height="3" rx="1.5" fill="#A9BCCB"/>
  <rect x="200" y="346" width="34" height="32" rx="4" fill="${scrubD}"/><rect x="210" y="330" width="6" height="22" rx="3" fill="#E0674F"/><rect x="220" y="334" width="6" height="18" rx="3" fill="#fff"/>
  <!-- 얼굴 -->
  <ellipse cx="72" cy="176" rx="12" ry="16" fill="${skinD}"/><ellipse cx="228" cy="176" rx="12" ry="16" fill="${skinD}"/>
  <ellipse cx="150" cy="170" rx="76" ry="80" fill="${skin}"/>
  <!-- 앞머리 -->
  <path d="M74 160 Q70 92 150 86 Q232 92 226 160 Q214 120 176 116 Q160 132 120 128 Q92 132 74 160 Z" fill="${hair}"/>
  <!-- 볼 -->
  <ellipse cx="108" cy="198" rx="14" ry="8" fill="#FFB3B3" opacity=".7"/><ellipse cx="192" cy="198" rx="14" ry="8" fill="#FFB3B3" opacity=".7"/>
  ${eyes}${mouth}${extra}
  </svg>`;
};
