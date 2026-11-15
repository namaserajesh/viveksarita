// Lines to live by: the filters narrow the wall and say how many lines are left.
const items = [...document.querySelectorAll('#wall > li')];
const area = document.getElementById('wall-area');
const topic = document.getElementById('wall-topic');
const text = document.getElementById('wall-text');
const share = document.getElementById('wall-share');
const count = document.getElementById('wall-count');
const none = document.getElementById('wall-none');

function apply() {
  let shown = 0;
  for (const li of items) {
    const ok = (!area.value || li.dataset.areas.split(' ').includes(area.value))
      && (!topic.value || li.dataset.topics.split(' ').includes(topic.value))
      && (!text.value || li.dataset.text === text.value)
      && (!share.checked || li.dataset.share === '1');
    li.hidden = !ok;
    if (ok) shown++;
  }
  count.textContent = shown === 1 ? '1 line' : shown + ' lines';
  none.hidden = shown > 0;
}
[area, topic, text, share].forEach((c) => c.addEventListener('change', apply));
apply();   // a reload may bring back the browser's remembered choices
