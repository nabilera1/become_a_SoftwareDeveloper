/* 코드 칸: 색 입히기, 고치기, 실행, 멈추기, 복사
   파이썬은 Pyodide(브라우저용 파이썬)를 py-worker.js 안에서 돌린다. 따로 돌리므로 끝나지 않는 반복문도 멈출 수 있다.
   HTML 예제는 이 사이트와 분리된 작은 화면(iframe) 안에서 연다. */
async function PT_copy(text) {
  try { await navigator.clipboard.writeText(text); return true; } catch (_) { /* 아래 방법으로 다시 */ }
  const t = document.createElement('textarea');
  t.value = text; t.style.cssText = 'position:fixed;opacity:0';
  document.body.append(t); t.select();
  const ok = document.execCommand('copy');
  t.remove();
  return ok;
}
(function () {
  let worker = null, ready = false, current = null;

  function stop(note) {
    if (worker) worker.terminate();
    worker = null; ready = false;
    if (current) { current.end(note, 'sys'); current = null; }
  }
  function python(job) {
    if (current) stop('다른 코드를 실행해서 멈췄습니다.');
    current = job;
    if (!worker) {
      job.note('파이썬을 준비하고 있습니다. 처음 한 번은 조금 걸립니다.');
      try { worker = new Worker('py-worker.js'); } catch (_) { worker = null; current = null; job.end('이 화면에서는 실행할 수 없습니다. 웹 주소로 접속하거나 파일을 내려받아 실행하세요.', 'err'); return; }
      worker.onerror = () => { const j = current; worker = null; ready = false; current = null; j?.end('파이썬을 불러오지 못했습니다. 인터넷 연결을 확인하고 다시 실행하세요.', 'err'); };
      worker.onmessage = ({ data }) => {
        if (!current) return;
        if (data.type === 'ready') { ready = true; current.note(''); } else if (data.type === 'out') current.print(data.text, data.kind);
        else if (data.type === 'over') stop('출력이 너무 길어 멈췄습니다. 반복이 끝나는 조건을 확인하세요.');
        else if (data.type === 'fail') { worker.terminate(); worker.onerror(); } else if (data.type === 'end') { const j = current; current = null; j.end(data.empty ? '실행했습니다. 출력한 내용은 없습니다.' : '', 'sys'); }
      };
    }
    worker.postMessage({ code: job.code, file: job.file, input: job.input });
  }

  document.querySelectorAll('.cell').forEach((cell) => {
    const lang = cell.dataset.lang, area = cell.querySelector('textarea'), pre = cell.querySelector('pre'), out = cell.querySelector('.out');
    const run = cell.querySelector('.run'), first = area.value;
    const paint = () => { pre.innerHTML = hljs.highlight(area.value + '\n', { language: lang === 'html' ? 'xml' : 'python' }).value; };
    cell.classList.add('on');
    paint();
    area.addEventListener('input', () => { paint(); askInput(); });
    let leave = false;
    area.addEventListener('keydown', (e) => {
      if (e.key === 'Escape') { leave = true; return; }
      if (e.key === 'Tab' && !leave && !e.shiftKey) { e.preventDefault(); area.setRangeText('    ', area.selectionStart, area.selectionEnd, 'end'); paint(); }
      if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) { e.preventDefault(); if (run.textContent === '실행') run.click(); }
      leave = false;
    });

    // input()을 쓰는 코드로 고치면 넣을 값을 적는 칸이 나타난다
    const give = document.createElement('label');
    give.className = 'give'; give.hidden = true;
    give.innerHTML = 'input()에 넣을 값 (한 줄에 하나씩)<textarea rows="2"></textarea>';
    out.before(give);
    const askInput = () => { give.hidden = lang !== 'python' || !/\binput\s*\(/.test(area.value); };
    askInput();

    cell.querySelector('.reset').addEventListener('click', () => { area.value = first; paint(); askInput(); });
    const copy = cell.querySelector('.copy');
    copy.addEventListener('click', async () => { copy.textContent = await PT_copy(area.value) ? '복사했습니다' : '복사 실패'; setTimeout(() => (copy.textContent = '복사'), 1500); });

    run.addEventListener('click', () => {
      if (run.textContent === '멈추기') { stop('실행을 멈췄습니다.'); return; }
      out.hidden = false;
      out.replaceChildren();
      if (lang === 'html') {
        const frame = document.createElement('iframe');
        frame.title = cell.dataset.file + ' 실행 화면';
        frame.setAttribute('sandbox', 'allow-scripts allow-forms');
        frame.srcdoc = area.value;
        out.append(frame);
        run.textContent = '실행';
        return;
      }
      const note = document.createElement('div'), text = document.createElement('div');
      note.className = 'sys';
      out.append(note, text);
      run.textContent = '멈추기';
      python({
        code: area.value, file: cell.dataset.file, input: give.hidden ? '' : give.querySelector('textarea').value,
        note: (t) => { note.textContent = t; },
        print(t, kind) {
          const s = document.createElement('span');
          s.className = kind; s.textContent = t;
          text.append(s);
          out.scrollTop = out.scrollHeight;
        },
        end(t, kind) { note.textContent = ''; run.textContent = '실행'; if (t) { const s = document.createElement('div'); s.className = kind; s.textContent = t; out.append(s); } },
      });
    });
  });

  // 읽기용 코드에 색을 입히고, 틀을 모아 둔 쪽에는 복사 버튼을 붙인다
  document.querySelectorAll('main pre > code').forEach((c) => {
    if (/language-(python|bash|html)/.test(c.className)) hljs.highlightElement(c);
    if (!c.closest('.copyable')) return;
    const p = c.parentNode, w = document.createElement('div'), b = document.createElement('button');
    w.className = 'code-box'; b.type = 'button'; b.className = 'btn small ghost'; b.textContent = '복사';
    p.replaceWith(w); w.append(p, b);
    b.addEventListener('click', async () => { b.textContent = await PT_copy(c.textContent) ? '복사했습니다' : '복사 실패'; setTimeout(() => (b.textContent = '복사'), 1500); });
  });
})();
