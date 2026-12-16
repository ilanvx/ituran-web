/* Articles archive: filter by category, year, or a month taken from old date-archive links (news.html#d=2019-11). */
(function () {
  var list = document.getElementById('nlist');
  if (!list) return;
  var items = [].slice.call(list.children);
  var year = document.getElementById('nyear');
  var count = document.getElementById('ncount');
  var empty = document.getElementById('nempty');
  var month = '';
  var MONTHS = ['ינואר','פברואר','מרץ','אפריל','מאי','יוני','יולי','אוגוסט','ספטמבר','אוקטובר','נובמבר','דצמבר'];

  function fromHash() {
    var m = /d=(\d{4})(?:-(\d{2}))?/.exec(location.hash);
    if (!m) { month = ''; return; }
    year.value = m[1];
    month = m[2] ? m[1] + '-' + m[2] : '';
  }

  function apply() {
    var cat = (document.querySelector('input[name="ncat"]:checked') || {}).value || '';
    var y = year.value, shown = 0;
    items.forEach(function (li) {
      var d = li.getAttribute('data-d');
      var ok = (!cat || li.getAttribute('data-c').indexOf(' ' + cat + ' ') > -1) &&
               (!y || d.slice(0, 4) === y) && (!month || d === month);
      li.hidden = !ok;
      if (ok) shown++;
    });
    var label = month ? ' מ' + MONTHS[+month.slice(5) - 1] + ' ' + month.slice(0, 4) : (y ? ' משנת ' + y : '');
    count.textContent = shown + ' כתבות' + label;
    empty.hidden = shown > 0;
  }

  document.querySelectorAll('input[name="ncat"]').forEach(function (r) { r.addEventListener('change', apply); });
  year.addEventListener('change', function () {
    month = '';
    if (location.hash) history.replaceState(null, '', location.pathname + location.search);
    apply();
  });
  window.addEventListener('hashchange', function () { fromHash(); apply(); });
  fromHash();
  apply();
})();
