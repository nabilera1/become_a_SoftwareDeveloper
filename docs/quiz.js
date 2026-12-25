/* 단원의 퀴즈: 객관식 채점, 내 답 복사, 쪽 안 바로 가기 */
(function () {
  const score = document.querySelector('#score');
  const buttons = [...document.querySelectorAll('[data-key]')];
  function update() {
    const done = buttons.filter((b) => b.dataset.result);
    score.textContent = `객관식 5문제 중 ${done.length}문제 채점, 정답 ${done.filter((b) => b.dataset.result === 'yes').length}개`;
  }
  for (const b of buttons) {
    const box = b.closest('article'), status = box.querySelector('[role=status]');
    box.addEventListener('change', () => { delete b.dataset.result; status.textContent = ''; update(); });
    b.addEventListener('click', () => {
      const input = box.querySelector(':checked');
      if (!input) { status.textContent = '보기를 선택하세요.'; return; }
      const ok = input.value === b.dataset.key;
      b.dataset.result = ok ? 'yes' : 'no';
      status.className = ok ? 'yes' : 'no';
      status.textContent = ok ? '정답입니다.' : '다시 생각해 보세요.';
      update();
    });
  }

  // 답을 저장하지 않는 대신, 한 번에 복사해 과제로 낼 수 있게 한다
  const copy = document.querySelector('#copy-answers');
  copy.addEventListener('click', async () => {
    const lines = [document.querySelector('h1').textContent.trim(), '이름: ', ''];
    document.querySelectorAll('article[data-q]').forEach((a) => {
      const pick = a.querySelector(':checked'), text = a.querySelector('textarea');
      const mine = pick ? pick.parentNode.textContent.trim() : text ? text.value.trim() : '';
      lines.push(a.querySelector('h3').textContent, '답: ' + (mine || '(쓰지 않음)'), '');
    });
    copy.textContent = await PT_copy(lines.join('\n')) ? '복사했습니다' : '복사하지 못했습니다';
    setTimeout(() => (copy.textContent = '내 답 모두 복사하기'), 1800);
  });

  const jump = document.createElement('nav');
  jump.className = 'jump';
  jump.setAttribute('aria-label', '이 쪽의 내용');
  for (const h of document.querySelectorAll('.lesson h2')) {
    const text = h.textContent.trim();
    if (!/^(IT 트렌드|실습 ·|포트폴리오 과제|이어서 해 볼|확인 퀴즈)/.test(text)) continue;
    h.id = 'part' + jump.children.length;
    const a = document.createElement('a');
    a.href = '#' + h.id;
    a.textContent = text.split(' · ')[0];
    jump.append(a);
  }
  document.querySelector('main h1').after(jump);
})();
