/** Daily bottleneck names on a topic page (REQ-06). The checked list of the search catalog is updated by hand; the sealed
 *  daily list is not. A name of that list belongs to a topic when its industry label does. */

// industry label (config/industry-rotation-v1.json and bottleneck-layers-v3.json) -> topic of the search catalog.
// Quantum has no row: its topic is a warning list, not a supply bottleneck.
export const TOPIC_OF_INDUSTRY: Record<string, string> = {
  "企業級高容量儲存與快閃記憶體": "memory",
  "記憶體（HBM／DRAM／NAND）": "memory",
  "CPO 與高速光通訊": "optics",
  "光通訊與雷射（InP／EML／CPO）": "optics",
  "高速互連晶片、交換器與主動銅纜": "network_silicon",
  "網通晶片與互連（交換器／DSP／AEC）": "network_silicon",
  "先進封裝與高頻寬記憶體": "packaging",
  "AI 高階載板、銅箔基板與高速 PCB": "packaging",
  "先進封裝與載板（CoWoS／ABF／玻璃）": "packaging",
  "半導體前段微影蝕刻設備與特用材料": "semicap_test",
  "AI 資料中心液冷與散熱系統": "cooling_power_train",
  "散熱與機房電力鏈": "cooling_power_train",
  "電網高壓變壓器與配電開關設備": "grid",
  "電網設備（變壓器／開關設備）": "grid",
  "場域電力：燃氣渦輪、燃料電池與核能": "power_generation",
  "發電（燃氣渦輪／燃料電池／核能）": "power_generation",
  "AI 算力雲與高密度通電資料中心": "datacenter_capacity",
  "AI 資料中心與算力雲": "datacenter_capacity",
  "AI 算力晶片與客製化 ASIC": "compute",
  "AI 運算晶片": "compute",
  "矽光子晶圓代工與化合物半導體基板": "photonics_foundry",
  "矽光子晶圓代工與基板": "photonics_foundry",
  "人形與工業機器人精密傳動": "materials_robotics",
  "實體 AI 與機器人精密運動控制": "materials_robotics",
  "電氣化關鍵戰略金屬（銅／稀土／工業氣體）": "materials_robotics",
  "關鍵原料（銅／稀土）": "materials_robotics",
  "被動元件（MLCC）": "materials_robotics",
};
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
