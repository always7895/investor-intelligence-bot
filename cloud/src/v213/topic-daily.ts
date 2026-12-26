import { bnkCatalog } from "./shared-kit";
/** Daily bottleneck names on a topic page (REQ-06). The checked list of the search catalog is updated by hand; the sealed
 *  daily list is not. A name of that list belongs to a topic when its industry label does. */

// industry label (config/industry-rotation-v1.json and bottleneck-layers-v3.json) -> topic of the search catalog.
// Quantum has no row: its topic is a warning list, not a supply bottleneck.
export const TOPIC_OF_INDUSTRY: Record<string, string> = bnkCatalog.ts_ui.topic_of_industry;
export const SEALED_LABEL_LENGTH = 16; // the seal cuts the label here (bottleneck_search_block in scripts/v342_sec_seal.py)
export const DAILY_MAX = 5;

const bySealedLabel = new Map(Object.entries(TOPIC_OF_INDUSTRY).map(([label, topic]) => [label.slice(0, SEALED_LABEL_LENGTH), { label, topic }]));

type Topic = { id: string; leaders: [string, string, string][] };

/** The topic with the best scored daily names behind its checked leaders. `items` is `bnk.items` of the sealed Top20 body. */
export function withDaily<T extends Topic>(topic: T, items: Record<string, any> | undefined, isHidden: (symbol: string) => boolean, nameOf: (symbol: string) => string | undefined): T {
  const listed = new Set(topic.leaders.map(([symbol]) => symbol.toUpperCase()));
  const daily = Object.entries(items ?? {})
    .filter(([symbol, row]) => bySealedLabel.get(row[5])?.topic === topic.id && !listed.has(symbol.toUpperCase()) && !isHidden(symbol))
    .sort(([a, x], [b, y]) => (y[2] ?? -1) - (x[2] ?? -1) || (a < b ? -1 : 1))
    .slice(0, DAILY_MAX)
    .map(([symbol, row]): [string, string, string] => [symbol, nameOf(symbol) ?? symbol, `每日篩選自動列入，未經人工查核｜${bySealedLabel.get(row[5])!.label}`]);
  return { ...topic, leaders: [...topic.leaders, ...daily] };
}
