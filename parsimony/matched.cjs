// Match model + reasoning effort first, then base task. All retries are already pooled.
function matchedHarnesses(data, left, right) {
  const eligible = h => new Map(data.models.filter(m => m.color_group === h &&
    !m.few_tasks && !m.partial && Number.isFinite(m.human_task_net)).map(m => [m.agent.slice(0, m.agent.lastIndexOf('_')), m]));
  const a = eligible(left), b = eligible(right);
  const setups = [...a.keys()].filter(k => b.has(k)).sort();
  const languages = Object.values(data.matched_panels).map(panel => {
    const rows = panel.human.map((human, i) => {
      const pairs = [];
      setups.forEach((name, j) => {
        const x = panel.net[a.get(name).agent]?.[i], y = panel.net[b.get(name).agent]?.[i];
        if (Number.isFinite(x) && Number.isFinite(y)) pairs.push([j, x, y]);
      });
      return {human, pairs};
    });
    // Preserve the same usable language set on both sides.
    const totals = setups.map(() => 0);
    for (const row of rows) for (const [j] of row.pairs) totals[j] += row.human;
    for (const row of rows) row.pairs = row.pairs.filter(([j]) => totals[j] > 0);
    return rows.filter(r => r.pairs.length);
  });
  const distinct = languages.reduce((n, rows) => n + rows.length, 0);
  if (!distinct) return null;
  let n = 0, wins = 0, ties = 0, state = 42;
  // Each draw selects entire task rows, so a task repeated across setups stays together.
  function estimate(resample) {
    const combined = setups.map(() => [0, 0, 0]);
    for (const rows of languages) {
      const sums = setups.map(() => [0, 0, 0, 0]);
      for (let i = 0; i < rows.length; i++) {
        if (resample) state = (Math.imul(1664525, state) + 1013904223) >>> 0;
        const row = rows[resample ? Math.floor(state / 4294967296 * rows.length) : i];
        for (const [j, x, y] of row.pairs) {
          const s = sums[j];
          s[0] += x; s[1] += y; s[2] += row.human; s[3]++;
          if (!resample) { n++; wins += x < y; ties += x === y; }
        }
      }
      sums.forEach(([x, y, h, count], j) => {
        if (h <= 0) return;
        combined[j][0] += count * x / h;
        combined[j][1] += count * y / h;
        combined[j][2] += count;
      });
    }
    return combined.map(([x, y, count], j) => ({name: setups[j], x: x / count, y: y / count, count}))
      .filter(s => s.count);
  }
  const rows = estimate(false);
  const mean = f => rows.reduce((sum, s) => sum + f(s), 0) / rows.length;
  const draws = [];
  if (distinct >= 5) for (let i = 0; i < 1000; i++) {
    const sample = estimate(true);
    if (sample.length === rows.length) draws.push(sample.reduce((sum, s) => sum + s.x - s.y, 0) / rows.length);
  }
  draws.sort((x, y) => x - y);
  const display = rows.map(r => ({...r, name: a.get(r.name).short_name}));
  return {rows: display, distinct, n, wins, ties, x: mean(s => s.x), y: mean(s => s.y),
    solvedX: mean(s => a.get(s.name).resolve_rate), solvedY: mean(s => b.get(s.name).resolve_rate),
    range: draws.length >= 950 ? [.025, .975].map(q => draws[Math.floor(q * (draws.length - 1))]) : null};
}

function showMatched(data, $, fmt, esc) {
  const names = [...new Set(data.models.map(m => m.color_group))].sort();
  const left = $('matched-left'), right = $('matched-right');
  function update() {
    const r = left.value === right.value ? null : matchedHarnesses(data, left.value, right.value);
    $('matched-result').textContent = !r ? 'Choose two different harnesses with shared successful repairs.' :
      `${fmt(r.x, 2)}× vs ${fmt(r.y, 2)}× the human fix. Difference ${fmt(r.x - r.y, 3)}×` +
      (r.range ? ` (paired 95% range ${fmt(r.range[0], 3)} to ${fmt(r.range[1], 3)}×).` : ' (range unavailable).') +
      ` ${left.value} added less net code in ${fmt(100 * r.wins / r.n)}% of ${r.n} matches (${r.ties} ties) across ${r.distinct} tasks and ${r.rows.length} setups.` +
      ` Full solve rates for these setups were ${fmt(100 * r.solvedX)}% vs ${fmt(100 * r.solvedY)}% (${fmt(100 * (r.solvedX - r.solvedY))} percentage points).`;
    $('matched-breakdown').innerHTML = r ? r.rows.map(s =>
      `<li>${esc(s.name)} · ${s.count} tasks · ${fmt(s.x, 2)}× vs ${fmt(s.y, 2)}×</li>`).join('') : '';
  }
  for (const select of [left, right]) {
    select.innerHTML = names.map(name => `<option>${esc(name)}</option>`).join('');
    select.addEventListener('change', update);
  }
  left.value = 'Mistral Vibe'; right.value = 'mini-SWE-agent';
  $('matched').hidden = false;
  update();
}
