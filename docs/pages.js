/* 첫 화면 그림, 코드 실험실 고르기, 용어 찾기, 적성 찾기 */
(function () {
  const $ = (s) => document.querySelector(s), $$ = (s) => [...document.querySelectorAll(s)];
  const press = (list, on) => list.forEach((b) => b.setAttribute('aria-pressed', b === on));

  // 첫 화면: 앱의 부분을 누르면 담당 직무를 보여 준다
  const panel = $('#panel');
  if (panel) {
    const data = JSON.parse(panel.textContent), who = $('.who'), parts = $$('.stage [data-j]');
    parts.forEach((b) => b.addEventListener('click', () => {
      const id = b.dataset.j, d = data[id];
      press(parts, b);
      who.querySelector('h2').textContent = d.name;
      const [one, ask] = who.querySelectorAll('p');
      one.textContent = d.one; ask.textContent = d.ask;
      const [code, more] = who.querySelectorAll('a');
      code.href = `code-${d.lab}.html`; code.textContent = '코드 해 보기: ' + d.title;
      more.href = 'jobs.html#' + id;
    }));
  }

  // 코드 실험실: 직무로 고르기
  const chips = $$('[data-job]');
  if (chips.length) {
    const show = (job) => {
      const on = chips.find((c) => c.dataset.job === job) || chips[0];
      press(chips, on);
      let n = 0;
      $$('.labs li').forEach((li) => { li.hidden = on.dataset.job && !li.dataset.jobs.split(' ').includes(on.dataset.job); if (!li.hidden) n++; });
      $('#lab-count').textContent = `예제 ${n}개`;
    };
    chips.forEach((c) => c.addEventListener('click', () => { show(c.dataset.job); history.replaceState(null, '', c.dataset.job ? '#' + c.dataset.job : location.pathname); }));
    show(location.hash.slice(1));
  }

  // 용어 사전: 글자로 찾기 + 분야로 고르기
  const term = $('#term');
  if (term) {
    const groups = $$('button[data-group]'), rows = $$('.terms > div');
    let group = '';
    const show = () => {
      const word = term.value.trim().toLowerCase();
      let n = 0;
      rows.forEach((r) => { r.hidden = (group && r.dataset.group !== group) || !r.textContent.toLowerCase().includes(word); if (!r.hidden) n++; });
      $('#term-count').textContent = n ? `용어 ${n}개` : '찾는 용어가 없습니다. 다른 말로 찾거나 분야를 전체로 바꿔 보세요.';
    };
    term.addEventListener('input', show);
    groups.forEach((g) => g.addEventListener('click', () => { group = g.dataset.group; press(groups, g); show(); }));
  }

  // 적성 찾기
  const form = $('#finder');
  if (form) {
    form.innerHTML = FINDER.map((f, i) => `<fieldset><legend>${i + 1}. ${f.q}</legend>${f.a.map((a, j) => `<label><input type="radio" name="f${i}" value="${j}"> ${a.t}</label>`).join('')}</fieldset>`).join('')
      + '<button class="btn">추천 직무 보기</button> <span role="status"></span>';
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const picks = FINDER.map((_, i) => form.querySelector(`[name=f${i}]:checked`)?.value);
      const left = picks.findIndex((p) => p === undefined), status = form.querySelector('[role=status]');
      if (left >= 0) { status.textContent = `${left + 1}번 질문에 답해 주세요.`; form.querySelector(`[name=f${left}]`).focus(); return; }
      status.textContent = '';
      // 직무마다 받을 수 있는 점수가 달라서, 받은 점수를 가능한 점수로 나눠 비교한다
      const max = {}, got = {}, why = {};
      FINDER.forEach((f, i) => f.a.forEach((a, j) => Object.entries(a.s).forEach(([job, n]) => {
        max[job] = (max[job] || 0) + n;
        if (String(j) === picks[i]) { got[job] = (got[job] || 0) + n; (why[job] ||= []).push(a.t); }
      })));
      const best = JOBS.filter((j) => got[j.id]).sort((a, b) => got[b.id] / max[b.id] - got[a.id] / max[a.id] || got[b.id] - got[a.id]).slice(0, 3);
      const box = $('#finder-result');
      box.innerHTML = '<h2>먼저 해 볼 직무</h2>' + best.map((j) => `<div class="pick"><h3><a href="jobs.html#${j.id}">${j.name}</a></h3><p>${j.one}</p><p><small>고른 답: ${why[j.id].join(', ')}</small></p>
        <div class="btns"><a class="btn small" href="code-${j.labs[0][0]}.html">${j.labs[0][1]}</a><a class="btn small ghost" href="${j.unit}.html">${j.unit}단원 보기</a></div></div>`).join('')
        + '<p>추천은 출발점일 뿐입니다. 코드를 하나씩 해 본 뒤 가장 시간 가는 줄 몰랐던 것을 적어 두세요. 목록에 없던 직무가 더 재미있을 수도 있습니다.</p>';
      box.focus({ preventScroll: true });
      box.scrollIntoView();
    });
  }
})();
