/* 검색 + 카테고리 필터 */
(function () {
  var grid = document.getElementById('grid');
  if (!grid) return;

  var cards = Array.prototype.slice.call(grid.querySelectorAll('[data-post]'));
  var chips = Array.prototype.slice.call(document.querySelectorAll('[data-filter]'));
  var input = document.getElementById('q');
  var note = document.getElementById('result-note');
  var empty = document.getElementById('empty');
  var active = 'all';

  function normalize(value) {
    return (value || '').toLowerCase().replace(/\s+/g, '');
  }

  function apply() {
    var q = normalize(input ? input.value : '');
    var shown = 0;

    cards.forEach(function (card) {
      var okCat = active === 'all' || card.getAttribute('data-cat') === active;
      var haystack = normalize(card.getAttribute('data-search') + ' ' + card.textContent);
      var okText = !q || haystack.indexOf(q) !== -1;
      var show = okCat && okText;
      card.hidden = !show;
      if (show) shown += 1;
    });

    if (note) {
      note.textContent = q || active !== 'all'
        ? shown + '편을 찾았습니다.'
        : '전체 ' + cards.length + '편';
    }
    if (empty) empty.hidden = shown !== 0;
    grid.hidden = shown === 0;
  }

  chips.forEach(function (chip) {
    chip.addEventListener('click', function () {
      active = chip.getAttribute('data-filter') || 'all';
      chips.forEach(function (c) {
        c.classList.toggle('is-on', c === chip);
      });
      apply();
    });
  });

  if (input) {
    input.addEventListener('input', apply);
    input.addEventListener('search', apply);
  }

  document.addEventListener('keydown', function (e) {
    if (e.key === '/' && input && document.activeElement !== input) {
      e.preventDefault();
      input.focus();
    }
  });

  apply();
})();
