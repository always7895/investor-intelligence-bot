#!/usr/bin/env python3
"""Per-symbol facts `x` in the sealed Top20 body."""
import json
import re
import sys
from datetime import date, timedelta
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import core_primitives as cp
_PC=cp.py_cat()
import earnings_dates
import global_universe as gu
import nonus_events
import publish_sealed_snapshot as pub
import revenue_consensus_quarterly as li
FIELDS = ('p12', 'r12', 'o12', 'oA', 'pe', 'dy', 'cx', 'pr', 'cu', 'ed', 'yB', 'ev')
PROFIT_MAX_DAYS, DIVIDEND_MAX_DAYS = 280, 400
PROFILE_MAX_DAYS, EVENT_MAX_DAYS = 45, 45
ORDER_SHARE_MIN = .2
PE_MAX, TEXT_MAX, URL_MAX, EVENTS_SHOWN = 1000, 60, 160, 2
BODY_MARGIN = 2000
PROFILE_FILE = 'company_profile_latest.json'
_CE_CFG = (cp.safe_read_json(Path(__file__).resolve().parents[1] / 'config/bottleneck-search-catalog-v1.json') or {}).get('card_extras_cfg') or {}
RPO_TAG = _PC['s4l']
RPO_TAGS = tuple(tuple(r) for r in _CE_CFG.get('rpo_tags') or ())
PROFIT_TAGS = tuple(tuple(r) for r in _CE_CFG.get('profit_tags') or ())
DIVIDEND_TAGS = tuple(tuple(r) for r in _CE_CFG.get('dividend_tags') or ())
REASONS = dict(_CE_CFG.get('reasons') or {})
GROWTH_LABELS = dict(_CE_CFG.get('growth_labels') or {})
NO_DIVIDEND, DIVIDEND_UNKNOWN = _PC['s4n'], _PC['s4o']
UNREAD_FILING = _PC['s4m']
HAN = re.compile('[一-鿿]')
def _num(value, digits=1):
 value = cp.finite_float(value)
 return None if value is None else round(value, digits) + 0.
def _reason(code):
 code = str(code or '')
 return REASONS.get(code) or (code[:40] if HAN.search(code) else _PC['s4p'])
def _whole(amount):
 return int(amount) if float(amount).is_integer() else amount
def _usd(currency, fx):
 v = (fx or {}).get(str(currency or '').upper()) if currency else None
 return 1. if currency == 'USD' else cp.pos_float(v.get('usd_per_unit') if isinstance(v, dict) else v)
def _rpo_rows(facts, today=None):
 if not isinstance(facts, dict):
  return [], 'USD'
 unit = li.unit_of(facts)
 best = []
 for tax, tag in RPO_TAGS:
  rows = [r for r in li._instants(facts, tag, unit=unit, taxonomy=tax)
   if today is None or (d := cp.parse_iso_day(r.get('end'))) is not None and d <= today]
  if len(rows) > len(best) or (rows and len(rows) == len(best) and rows[-1]['end'] > best[-1]['end']):
   best = rows
 return best, unit
def rpo_yoy(facts, today=None, rows=None):
 rows = _rpo_rows(facts, today=today)[0] if rows is None else rows
 if len(rows) < 2 or cp.pos_float(rows[-1]['val']) is None:
  return None
 last = date.fromisoformat(rows[-1]['end'])
 before = [r for r in rows[:-1] if abs((last - date.fromisoformat(r['end'])).days - 365) <= 45 and cp.pos_float(r['val']) is not None]
 if not before:
  return None
 prev = min(before, key=lambda r: abs((last - date.fromisoformat(r['end'])).days - 365))
 return cp.finite_float((rows[-1]['val'] / prev['val'] - 1) * 100)
def estimates(block, ttm, facts, today=None, ttm_ccy=None, fx=None):
 rev, orders, price, peer = (block.get(k) or {} for k in ('rev', 'ord', 'pg', 'pe'))
 out = {}
 if price and _num(price[1]) is not None:
  out.update(p12=_num(price[1]), pB=price[0])
 else:
  out.update(p12=None, p12R=_reason(rev.get('reason')))
 if rev.get('lv') and _num(rev.get('g12')) is not None:
  out.update(r12=_num(rev['g12']), rB=rev['lv'])
 elif peer and _num(peer.get('g')) is not None:
  out.update(r12=_num(peer['g']), rB=peer['sc'])
 else:
  out.update(r12=None, r12R=_reason(rev.get('reason')))
 base_ccy = ttm_ccy or rev.get('ccy') or orders.get('ccy')
 ttm = cp.pos_float(ttm)
 def _share(amt, ccy):
  if not (amt and ttm):
   return 0.
  if not base_ccy or not ccy or ccy == base_ccy:
   return cp.finite_float(amt / ttm) or 0.
  u1, u0 = _usd(ccy, fx), _usd(base_ccy, fx)
  return (cp.finite_float((amt * u1) / (ttm * u0)) or 0.) if u1 and u0 else 0.
 level, amount = orders.get('lv'), cp.pos_float(orders.get('m12'))
 rpo_rows, rpo_ccy = _rpo_rows(facts, today=today) if level in (4, 5) and ttm else ([], 'USD')
 rpo_amt = cp.pos_float(rpo_rows[-1]['val']) if rpo_rows else None
 rpo_fresh = bool(rpo_rows) and (today is None or 0 <= (today - date.fromisoformat(rpo_rows[-1]['end'])).days <= li.ANCHOR_MAX_DAYS)
 if level in (1, 3) and _share(amount, orders.get('ccy')) >= ORDER_SHARE_MIN:
  growth = _num(rpo_yoy(facts, today=today))
  out.update(o12=growth, oB='R', oA=[_whole(amount), orders['ccy']])
  if growth is None:
   out['o12R'] = _PC['s4q']
 elif rpo_fresh and _share(rpo_amt, rpo_ccy) >= ORDER_SHARE_MIN and (growth := _num(rpo_yoy(facts, today=today, rows=rpo_rows))) is not None:
  out.update(o12=growth, oB='R', oA=[_whole(rpo_amt), rpo_ccy])
 elif level == 5 and amount and ttm:
  implied = _num(li.sig((amount / ttm - 1) * 100)) if out['r12'] is None else out['r12']
  out.update(o12=implied, oB='V', oA=[_whole(amount), orders['ccy']])
 elif out['r12'] is not None:
  out.update(o12=out['r12'], oB='V')
  if amount := cp.pos_float(rev.get('m12') or peer.get('m12')):
   out['oA'] = [_whole(amount), rev.get('ccy') or peer.get('ccy')]
 elif held := block.get('ph'):
  out.update(o12=_num(held[1]), oB='V')
 else:
  out.update(o12=None, o12R=out['r12R'])
 return out
def _sec_flow(facts, tags, unit):
 best = None
 for taxonomy, tag in tags:
  concept = ((facts.get('facts') or {}).get(taxonomy) or {}).get(tag)
  rows = li._cands({'facts': {'us-gaap': {'NetIncomeLoss': concept}}}, 'ni', True, unit=unit) if concept else []
  ttm = li._ttm(rows[0]) if rows else None
  if ttm and (best is None or ttm[1] > best[1]):
   best = float(ttm[0]), ttm[1]
 return best
def _series_flow(series, name, asof):
 quarters = gu._pit_rows(series, 'quarterly' + name, asof)[-4:]
 found = []
 if len(quarters) == 4 and gu._quarter_gap_ok([d for d, _ in quarters]):
  found.append((sum(v for _, v in quarters), quarters[-1][0]))
 for prefix in ('trailing', 'annual'):
  if rows := gu._pit_rows(series, prefix + name, asof):
   found.append((rows[-1][1], rows[-1][0]))
 return max(found, key=lambda f: f[1]) if found else None
def valuation(facts, series, cap_usd, fx, today):
 asof = today.isoformat()
 sources = []
 if facts:
  unit = li.unit_of(facts)
  fmap = facts.get('facts') or {}
  listed = any((fmap.get(t) or {}).get(c) for t, c in DIVIDEND_TAGS)
  sources.append((unit, _sec_flow(facts, PROFIT_TAGS, unit), _sec_flow(facts, DIVIDEND_TAGS, unit), listed))
 if series:
  series, unit, _ = gu._ccy_guard(series, asof)
  sources.append((unit, *(_series_flow(series, n, asof) for n in ('NetIncome', _PC['s4x'])), True))
 sources = [s for s in sources if s[1]]
 if not sources:
  return {'pe': None, 'peR': _PC['s4r'], 'dy': None, 'dyR': DIVIDEND_UNKNOWN}
 unit, profit, dividends, listed = max(sources, key=lambda s: s[1][1])
 age = lambda flow: (today - date.fromisoformat(flow[1])).days
 rate = _usd(unit, fx)
 blocked = '市值未取得' if not cap_usd else '缺匯率' if not rate else _PC['s4u'] if age(profit) > PROFIT_MAX_DAYS else None
 if blocked:
  return {'pe': None, 'peR': blocked, 'dy': None, 'dyR': blocked}
 out = {'pe': None, 'peP': profit[1][:7]}
 if profit[0] <= 0:
  out['peR'] = '近四季虧損'
 elif (pe := cap_usd / (profit[0] * rate)) > PE_MAX:
  out['peR'] = _PC['s4s']
 else:
  out['pe'] = _num(pe)
 paid = _num(abs(dividends[0]) * rate / cap_usd * 100, 2) if dividends and age(dividends) <= DIVIDEND_MAX_DAYS else None
 if paid:
  out.update(dy=paid, dyP=dividends[1][:7])
 else:
  out.update(dy=None, dyR=DIVIDEND_UNKNOWN if paid is None and listed else NO_DIVIDEND)
 return out
def market_yield(paid, quoted):
 if quoted == 0.0 and paid is None:
  return 0.0
 return quoted if quoted and not (paid and not .25 <= quoted / paid <= 4) else None
def cached_rows(root, name, now, max_days):
 doc = cp.safe_read_json(Path(root) / 'data/cache' / name)
 made = cp.parse_utc_iso(str(doc.get('generated_at') or ''), strict_z=True) if isinstance(doc, dict) else None
 if made is None or not timedelta(minutes=-5) <= now - made <= timedelta(days=max_days):
  return {}
 return doc['rows'] if isinstance(doc.get('rows'), dict) else {}
def _text(value, limit=TEXT_MAX):
 value = re.sub(r'\s+', ' ', value).strip() if isinstance(value, str) else ''
 return value if len(value) <= limit else value[:limit - 1].rstrip() + '…'
def profile(row):
 if not isinstance(row, dict):
  return {}
 out = {k: v for k in ('pr', 'cu') if (v := _text(row.get(k)))}
 growth, period = _num(row.get('cx')), _text(row.get('cxP'), 16)
 if growth is not None and abs(growth) < 100000 and period:
  out.update(cx=growth, cxP=period)
 out.update({k + 'R': v for k in ('pr', 'cu', 'cx') if k not in out and (v := _text(row.get(k + 'R'), 40))})
 return out
def sec_events(items, notices, labels):
 link = lambda path: f'https://www.sec.gov/Archives/edgar/data/{path}' if path else ''
 known = [(n[0], n[1], n[2]) for n in notices or () if n[1] in labels]
 for day, text, path, *_ in items or ():
  code = re.search(_PC['s4t'], str(text))
  if any(day == k[0] for k in known):
   continue
  if code and code[1] in labels:
   known.append((day, code[1], path))
  elif path:
   known.append((day, None, path))
 return [[day, '-' if code and labels[code]['tag'] == '利空' else '0',
  f"{labels[code]['zh']}（8-K）" if code else UNREAD_FILING, 'SEC', link(path)] for day, code, path in known]
def events(sec, others, today):
 rows = []
 for source, items in (('news', others), ('sec', sec)):
  for item in items or ():
   if not isinstance(item, (list, tuple)) or len(item) != 5 or item[1] not in ('+', '-', '0'):
    continue
   day, text, url = cp.parse_iso_day(item[0]), _text(item[2]), str(item[4] or '')
   if day is None or not text or not 0 <= (today - day).days <= EVENT_MAX_DAYS:
    continue
   url = url if url.startswith('https://') and len(url) <= URL_MAX else ''
   rows.append((source, [day.isoformat(), item[1], text, _text(item[3], 16), url]))
 if any(r[2] != UNREAD_FILING for _, r in rows):
  rows = [(s, r) for s, r in rows if r[2] != UNREAD_FILING]
 kept = []
 for source, row in rows:
  same = next((k for s, k in kept if k[0] == row[0] and (k[2] == row[2] or s != source or k[4] == row[4] != '')), None)
  if same is None:
   kept.append((source, row))
  elif row[1] == '-' != same[1]:
   same[:] = row
 return sorted((r for _, r in kept), key=lambda r: (r[0], r[1] != '0'), reverse=True)[:EVENTS_SHOWN]
def listed_symbols(top20, cards, deep=(), evicted=()):
 second = lambda part: [r[1] for r in (top20.get(part) or {}).get('rows') or ()]
 groups = (second('gt20'), [r['ticker'] for r in top20.get('rows') or ()], cards,
  (top20.get('bnk') or {}).get('items') or (), second('rdr'), deep, evicted)
 return list(dict.fromkeys(str(s).upper() for g in groups for s in g))
def fit(top20, extras, limit):
 first = set(listed_symbols({**top20, 'bnk': None}, ()))
 rest = [s for s in extras if s not in first]
 steps = [(rest, ('prR', 'cuR', 'cxR')), (rest, ('ev',)), (rest, ('pr', 'cu')), (rest, tuple(FIELDS)), (first, ('prR', 'cuR', 'cxR'))]
 fast = 'x' not in top20
 base_pre = (pub._jd(top20)[:-1] + (',"x":{' if top20 else '"x":{')) if fast else ''
 base_len = len((base_pre + '}}').encode()) if fast else len(pub._jd({**top20, 'x': {}}).encode())
 frags = {s: pub._jd({s: v})[1:-1] for s, v in extras.items()}
 lens = {s: len(f.encode()) for s, f in frags.items()}
 tot = base_len + sum(lens.values()) + max(0, len(lens) - 1)
 for symbols, keys in steps:
  if tot <= limit:
   break
  for s in symbols:
   if s in extras and sum(extras[s].pop(k, None) is not None for k in keys):
    nf = pub._jd({s: extras[s]})[1:-1]
    nl = len(nf.encode())
    tot += nl - lens[s]
    frags[s], lens[s] = nf, nl
 if tot > limit:
  return None
 return (base_pre + ','.join(frags[s] for s in extras) + '}}') if fast else pub._jd({**top20, 'x': extras})
def _bar_mcap_usd(sym, nd, root, today, fx_f, adr_r, bars_cache, sp_map):
 if not isinstance(nd, dict):
  return None
 asof_s, cut = today.isoformat(), int(today.strftime('%Y%m%d'))
 q_ser, _, _ = gu._ccy_guard(nd, asof_s)
 sh_r = gu._pit_rows(q_ser, 'quarterlyOrdinarySharesNumber', asof_s) or gu._pit_rows(q_ser, 'annualOrdinarySharesNumber', asof_s)
 if not sh_r:
  return None
 sh_d, sh_v = sh_r[-1]
 sd = cp.parse_iso_day(str(sh_d)[:10])
 if not (cp.pos_float(sh_v) and sd and 0 <= (today - sd).days <= 450):
  return None
 pub._O(root, sym, a=bars_cache)
 bs = [r for r in (bars_cache or {}).get(sym) or () if isinstance(r, list) and len(r) >= 2 and isinstance(r[0], int) and r[0] <= cut and cp.pos_float(r[1])]
 if not bs:
  return None
 last_b = bs[-1]
 bd_s = str(last_b[0])
 bd = cp.parse_iso_day(f'{bd_s[:4]}-{bd_s[4:6]}-{bd_s[6:8]}') if len(bd_s) == 8 else None
 if not (bd and 0 <= (today - bd).days <= 14):
  return None
 cf = pub.quote_currency(sym)
 qf = gu.fx_usd(cf[0], fx_f) if cf else None
 if not qf:
  return None
 sf, sh_i = 1., int(str(sh_d).replace('-', '')[:8])
 for sp in (sp_map.get(sym) or {}).get('sp') or ():
  if isinstance(sp, list) and len(sp) >= 3 and sh_i < int(str(sp[0]).replace('-', '')[:8]) <= last_b[0] and sp[2]:
   sf *= sp[1] / sp[2]
 ar = cp.pos_float((adr_r or {}).get(sym)) or 1.
 return round(float(last_b[1]) * cf[1] * qf * (sh_v * sf / ar), 2)
def compose(top20, cards, deep, report, root, now, prices, fund, *, index, tw=None, load=None, bars_cache=None,
 more_fund=None, classify=None, news=None, filed=None, evicted=(), held_out=None):
 today, fx = now.date(), ((prices or {}).get('fx') or {}).get('rates') or {}
 fx_f = cp.flat_fx(fx)
 if not fx_f and (Path(root) / 'data/cache/global_pit.sqlite').is_file():
  c0 = gu.open_runtime_store(Path(root))
  if c0 is not None:
   try:
    fx_f = {str(c).upper(): float(r) for c, _, r in c0.execute(_PC['sog']) if cp.pos_float(r)}
   finally:
    gu.close_safely(c0)
 if bars_cache is None:
  bars_cache = {}
 sp_map = (cp.safe_read_json(Path(root) / 'data/cache/universe_prices/latest.json') or {}).get('names') or {}
 symbols = listed_symbols(top20, cards, deep, evicted)
 extra = [s for s in symbols if s not in cards]
 fund = {**((more_fund(extra) if more_fund and extra else None) or {}), **(fund or {})}
 known = {str(r['ticker']).upper() for r in report['universe']}
 both = {**report, 'universe': [*report['universe'], *({'ticker': s} for s in symbols if s not in known)]}
 inputs = li.build_inputs(both, root, now, prices, fund, index=index, tw=tw, load=load, bars_cache=bars_cache)
 need_blk = {s: inputs[s] for s in symbols if not (cards.get(s) or {}).get(_PC['s4v'])}
 blocks = li.build_all(need_blk, today)['blocks'] if need_blk else {}
 adr_doc = cp.safe_read_json(Path(root) / 'config/option-adr-map-v1.json') or {}
 adr_r = {str(v['adr']).upper(): cp.pos_float(v.get('adr_ratio')) for v in (adr_doc.get('listings') or {}).values() if isinstance(v, dict) and v.get('adr') and cp.pos_float(v.get('adr_ratio'))}
 quotes = pub.add_yahoo_caps(pub.quote_map(prices, symbols, now) or {}, prices, fund, adr_r)
 labels = (cp.safe_read_json(Path(__file__).resolve().parents[1] / 'config/v352-8k-items-v1.json') or {}).get('items') or {}
 profiles = cached_rows(root, PROFILE_FILE, now, PROFILE_MAX_DAYS)
 dates = cp.try_do(lambda: earnings_dates.fields(root, now), {}, (OSError, ValueError, TypeError, KeyError))
 yields = cp.try_do(lambda: earnings_dates.dividend_yields(root, now), {}, (OSError, ValueError, TypeError, KeyError))
 notices = nonus_events.load(root)
 filings = {s: list((deep.get(s) or {}).get('ev') or ()) for s in symbols}
 if classify and (missing := {s for s in extra if '.' not in s and not filings[s]}):
  doc = cp.safe_read_json(Path(root) / 'data/cache/public_event_research_latest.json') or {}
  raw = [e for e in doc.get('events') or () if isinstance(e, dict) and str(e.get('symbol') or '').upper() in missing]
  for symbol, *item in classify(root, raw, now):
   filings[symbol].append(item)
 basis = (cp.safe_read_json(Path(root) / 'data/cache/active_pool.json') or {}).get('growth_basis') or {}
 fx_eff = fx or fx_f
 out = {}
 for s in symbols:
  facts = inputs[s].get('facts') or cp.try_call(lambda fp=(index.get(s) or (None, None))[1]: li._load_facts_with(fp, load), None, (OSError, ValueError, TypeError))
  base = li._base(inputs[s], today)[0]
  blk = (cards.get(s) or {}).get(_PC['s4v']) or blocks[s]
  if held_out is not None and isinstance(ph := blk.get('ph'), list) and ph and ph[0] in ('INV', 'MEM'):
   held_out.add(s)
  row = estimates(blk, sum(base) if base else None, facts,
   today, inputs[s].get('rev_ccy'), fx_eff)
  mc_v = ((quotes.get(s) or {}).get('q') or {}).get('mc') or (_bar_mcap_usd(s, fund.get(s), root, today, fx_f, adr_r, bars_cache, sp_map) if s in fund else None)
  row.update(valuation(facts, fund.get(s), mc_v, fx_eff, today))
  if (quoted := market_yield(row.get('dy'), yields.get(s))) is not None:
   row.update(dy=quoted, dyP=today.isoformat()[:7])
   row.pop('dyR', None)
  row.update(profile(profiles.get(s)))
  if label := GROWTH_LABELS.get(basis.get(s)):
   row['yB'] = label
  row.update(dates.get(s) or {})
  others = [*nonus_events.card_events(notices, s, now), *([news[s]] if news and news.get(s) else ())]
  if lines := events(sec_events(filings[s], (deep.get(s) or {}).get('k8') or ((filed or {}).get(s) or {}).get('k8'), labels), others, today):
   row['ev'] = lines
  elif note := nonus_events.card_note(notices, s, now):
   row['evN'] = note
  elif filed is not None and '.' not in s and s not in filed:
   row['evN'] = _PC['s4w']
  out[s] = row
 return out
def rank_gt20_by_potential(top20, extras, scores=None, held=None):
 gt20 = top20.get('gt20') if isinstance(top20, dict) else None
 rows = gt20.get('rows') if isinstance(gt20, dict) else None
 if not isinstance(rows, list) or not rows:
  return top20
 ex = {str(k).upper(): v for k, v in (extras or {}).items()}
 sc = {str(k).upper(): v for k, v in (scores or {}).items()}
 hl = {str(s).upper() for s in (held or ())}
 p12_of = lambda s: cp.finite_float((ex.get(s) or {}).get('p12'))
 if not any(p12_of(str(r[1]).upper()) is not None for r in rows if isinstance(r, list) and len(r) >= 2):
  return top20
 def key(item):
  idx, r = item
  sym = str(r[1]).upper() if isinstance(r, list) and len(r) >= 2 else ''
  p12, score = p12_of(sym), cp.finite_float(sc.get(sym))
  yoy = cp.finite_float(r[3]) if isinstance(r, list) and len(r) > 3 else None
  return (0 if p12 is not None else 1, -(p12 or 0.), 1 if sym in hl else 0,
   0 if score is not None else 1, -(score or 0.), 0 if yoy is not None else 1, -(yoy or 0.), idx)
 ordered = [r for _, r in sorted(enumerate(rows), key=key)]
 is_stub = ordered == rows and all(isinstance(r, list) and len(r) == 2 and r[0] == 1 for r in rows)
 ranked = rows if is_stub else [[i, *r[1:]] if isinstance(r, list) and len(r) >= 2 else r for i, r in enumerate(ordered, 1)]
 bnk = top20.get('bnk')
 items, bnk_changed = None, False
 if isinstance(bnk, dict) and isinstance(bnk.get('items'), dict):
  ranks = {str(r[1]).upper(): r[0] for r in ranked if isinstance(r, list) and len(r) >= 2}
  items = {}
  for k, v in bnk['items'].items():
   uk = str(k).upper()
   rk = ranks.get(uk) if uk in ranks else (ranks.get(uk[:-3]) if uk.endswith('.AS') else None)
   if rk is not None and isinstance(v, list) and len(v) >= 2 and v[0] == 'T' and v[1] != rk:
    items[k] = [v[0], rk, *v[2:]]
    bnk_changed = True
   else:
    items[k] = v
 if ranked == rows and not bnk_changed:
  return top20
 out = {**top20, 'gt20': {**gt20, 'rows': ranked}}
 if bnk_changed:
  out['bnk'] = {**bnk, 'items': items}
 return out
def attach(bodies, *args, **kwargs):
 try:
  top20 = json.loads(bodies[pub.VM_TOP20_KEY])
  shards = [json.loads(bodies[k]) for k in pub.VM_COMPANY_SHARD_KEYS if k in bodies]
  cards = {s: c for sh in shards for s, c in sh['cards'].items()}
  evicted = {s for sh in shards for s in (sh.get('evicted') or {})}
  deep = json.loads(bodies.get(pub.VM_COMPANY_DEEP_KEY) or '{}').get('cards') or {}
  held = set()
  extras = compose(top20, cards, deep, *args, evicted=evicted, held_out=held, **kwargs)
  pool = (cp.safe_read_json(Path(args[1]) / 'data/cache/active_pool.json') or {}) if len(args) >= 2 and args[1] else {}
  scores = {str(m['symbol']).upper(): m.get('score') for k in ('members', 'global_top20') for m in pool.get(k) or () if isinstance(m, dict) and m.get('symbol')}
  top20 = rank_gt20_by_potential(top20, extras, scores, held)
  text = fit(top20, extras, pub.VM_BLOB_MAX_BYTES - BODY_MARGIN)
  print(json.dumps({'card_extras': len(extras), 'bytes': len((text or '').encode())}))
  return {**bodies, pub.VM_TOP20_KEY: text} if text else bodies
 except Exception as error:
  print(json.dumps({'card_extras': 'FAILED', 'error': type(error).__name__}))
  return bodies
