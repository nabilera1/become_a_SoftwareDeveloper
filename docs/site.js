/* 모든 쪽에서 쓰는 동작: 메뉴 열기, 밝은/어두운 화면 */
(function () {
  const menu = document.querySelector('.menu'), btn = document.querySelector('.menu-btn');
  btn.addEventListener('click', () => btn.setAttribute('aria-expanded', menu.classList.toggle('open')));
  document.querySelector('.theme-btn').addEventListener('click', () => {
    const el = document.documentElement;
    el.dataset.theme = el.dataset.theme === 'dark' ? 'light' : 'dark';
    try { localStorage.setItem('dev-theme', el.dataset.theme); } catch (_) { /* 저장이 막힌 브라우저 */ }
  });
})();
