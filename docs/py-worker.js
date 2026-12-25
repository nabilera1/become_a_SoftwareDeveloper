/* 브라우저 안에서 파이썬을 실행하는 일꾼. run.js 가 부른다. */
const PYODIDE = 'https://cdn.jsdelivr.net/pyodide/v0.26.4/full/';
let py;
const LIMIT = 60000;                 // 이보다 길게 출력하면 멈춘다 (끝나지 않는 반복문 대비)
let size = 0, box = '', boxKind = '', sent = 0;
function flush() { if (box) postMessage({ type: 'out', text: box, kind: boxKind }); box = ''; sent = performance.now(); }
function say(text, kind) {
  if (size > LIMIT) return;
  if (kind !== boxKind) flush();
  boxKind = kind; box += text; size += text.length;
  if (size > LIMIT) { flush(); postMessage({ type: 'over' }); } else if (box.length > 4000 || performance.now() - sent > 60) flush();
}

async function start() {
  importScripts(PYODIDE + 'pyodide.js');
  py = await loadPyodide({ indexURL: PYODIDE });
}
const loading = start();

onmessage = async ({ data }) => {
  try { await loading; } catch (_) { postMessage({ type: 'fail' }); return; }
  let empty = true;
  size = 0; box = '';
  const lines = data.input ? data.input.split('\n') : [];
  py.setStdout({ batched: (t) => { empty = false; say(t + '\n', 'std'); } });
  py.setStderr({ batched: (t) => { empty = false; say(t + '\n', 'err'); } });
  py.setStdin({ stdin: () => { if (!lines.length) return undefined; const v = lines.shift(); say(v + '\n', 'typed'); return v; } });
  try {
    const quiet = { messageCallback() {}, errorCallback() {} };
    await py.loadPackagesFromImports(data.code, quiet);
    if (/\bhashlib\b/.test(data.code) && !py.loadedPackages.hashlib) {      // pbkdf2_hmac 은 따로 불러와야 쓸 수 있다
      await py.loadPackage('hashlib', quiet);
      py.runPython('import importlib, hashlib; importlib.reload(hashlib)');
    }
  } catch (_) { postMessage({ type: 'fail' }); return; }
  postMessage({ type: 'ready' });
  const globals = py.toPy({ __name__: '__main__' });
  try {
    await py.runPythonAsync(data.code, { globals, filename: data.file });
    py.runPython('import sys; sys.stdout.flush(); sys.stderr.flush()');
  } catch (e) {
    empty = false;
    try { py.runPython('import sys; sys.stdout.flush()'); } catch (_) { /* 이미 멈춘 상태 */ }
    // 파이썬 안쪽 줄은 빼고 내 코드에서 난 부분만 보여 준다
    const all = String(e.message).trimEnd().split('\n'), at = all.findIndex((l) => l.includes(`File "${data.file}"`));
    say((at > 0 ? ['Traceback (most recent call last):', ...all.slice(at)] : all).join('\n') + '\n', 'err');
    if (/^EOFError/.test(all[all.length - 1])) say('input()에 넣을 값이 모자랍니다. 위 칸에 한 줄에 하나씩 적고 다시 실행하세요.\n', 'sys');
  }
  globals.destroy();
  flush();
  postMessage({ type: 'end', empty });
};
