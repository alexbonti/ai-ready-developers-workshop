let s = '';
process.stdin.on('data', (d) => (s += d)).on('end', () => {
  let j = {};
  try { j = JSON.parse(s); } catch {}
  const cw = j.context_window ?? {};
  let pct = cw.used_percentage;
  if (pct == null && cw.current_usage && cw.context_window_size) {
    const u = cw.current_usage;
    pct = (100 * ((u.input_tokens ?? 0) + (u.cache_creation_input_tokens ?? 0) + (u.cache_read_input_tokens ?? 0))) / cw.context_window_size;
  }
  const cost = j.cost?.total_cost_usd ?? 0;
  const model = j.model?.display_name ?? '';
  const ctx = pct == null ? '0%' : `${Math.round(pct)}%`;
  process.stdout.write(`${model}  |  context ${ctx}  |  cost $${cost.toFixed(2)}`);
});
