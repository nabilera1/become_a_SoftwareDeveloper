const score=document.querySelector('#score');
const buttons=[...document.querySelectorAll('[data-key]')];
function update(){
 const answered=buttons.filter(b=>b.dataset.result);
 score.textContent='객관식 5문제 중 '+answered.length+'문제 채점 · 정답 '+answered.filter(b=>b.dataset.result==='yes').length+'개';
}
for(const b of buttons){
 const a=b.closest('article'),status=a.querySelector('span');
 a.onchange=()=>{delete b.dataset.result;status.textContent='';update()};
 b.onclick=()=>{
  const input=a.querySelector(':checked');
  if(!input){status.textContent='보기를 선택하세요.';return}
  const ok=input.value===b.dataset.key;
  b.dataset.result=ok?'yes':'no';
  status.textContent=ok?'정답입니다.':'다시 생각해 보세요.';
  update();
 };
}
const jump=document.createElement("div");
jump.className="jump";
for(const h of document.querySelectorAll(".lesson h2")){
 const text=h.textContent.trim();
 if(!/^(IT 트렌드|실습 ·|포트폴리오 과제|확인 퀴즈)/.test(text))continue;
 h.id="part"+jump.children.length;
 const a=document.createElement("a");
 a.href="#"+h.id;a.textContent=text.split(" · ")[0];jump.append(a);
}
if(jump.children.length)document.querySelector("main h1").after(jump);
