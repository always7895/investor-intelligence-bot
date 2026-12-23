import { describe, expect, it } from "vitest";
import catalog from "../../config/bottleneck-search-catalog-v1.json";
import layers from "../../config/bottleneck-layers-v3.json";
import rotation from "../../config/industry-rotation-v1.json";
import { DAILY_MAX, SEALED_LABEL_LENGTH, TOPIC_OF_INDUSTRY, withDaily } from "../src/v213/topic-daily";

const topics = catalog.topics as any[];
const labels = Object.keys(TOPIC_OF_INDUSTRY);
const show = (topic: any, items: any, hidden = (_: string) => false): [string, string, string][] => withDaily(topic, items, hidden, (s) => `name ${s}`).leaders.slice(topic.leaders.length);

describe("v19.5.0 daily bottleneck names on the topic page", () => {
  it("uses industry labels and topics that still exist", () => {
    const known = new Set([...rotation.industries, ...layers.layers].map((x) => x.name_zh));
    expect(labels.filter((l) => !known.has(l))).toEqual([]);
    expect(Object.values(TOPIC_OF_INDUSTRY).filter((t) => !topics.some((x) => x.id === t))).toEqual([]);
    expect(new Set(labels.map((l) => l.slice(0, SEALED_LABEL_LENGTH))).size).toBe(labels.length);
    expect(layers.layers.filter((l) => !TOPIC_OF_INDUSTRY[l.name_zh]).map((l) => l.id)).toEqual([]);
  });

  it("puts every daily name on the topic of its industry only, best score first", () => {
    let seed = 195;
    const rnd = (n: number) => (seed = (seed * 1103515245 + 12345) % 2147483648) % n;
    const all = [...labels, "半導體業", "C", "增資狀態未篩"];
    for (let round = 0; round < 200; round++) {
      const items: any = {};
      for (let i = rnd(40); i > 0; i--) items[`S${rnd(60)}`] = ["P", null, rnd(5) ? rnd(100) : null, null, null, all[rnd(all.length)]!.slice(0, SEALED_LABEL_LENGTH)];
      const hidden = (s: string) => s.endsWith("7");
      const topicOf = (s: string) => TOPIC_OF_INDUSTRY[labels.find((l) => l.slice(0, SEALED_LABEL_LENGTH) === items[s][5]) ?? ""];
      for (const topic of topics) {
        const shown = show(topic, items, hidden).map(([s]) => s);
        const due = Object.keys(items).filter((s) => topicOf(s) === topic.id && !hidden(s));
        expect(shown.length).toBe(Math.min(DAILY_MAX, due.length));
        expect(shown.every((s) => due.includes(s))).toBe(true);
        const scores = shown.map((s) => items[s][2] ?? -1);
        expect(scores).toEqual([...scores].sort((a, b) => b - a));
        const left = due.filter((s) => !shown.includes(s)).map((s) => items[s][2] ?? -1);
        expect(Math.max(-1, ...left)).toBeLessThanOrEqual(Math.min(...scores, 100));
      }
    }
  });

  it("says that a daily name was not checked by hand and never repeats a leader", () => {
    const semicap = topics.find((t) => t.id === "semicap_test");
    const label = "半導體前段微影蝕刻設備與特用材料";
    const items = { "6490.T": ["P", 9, 71, null, null, label], KLAC: ["P", 1, 99, null, null, label] };
    expect(show(semicap, items)).toEqual([["6490.T", "name 6490.T", `每日篩選自動列入，未經人工查核｜${label}`]]);
    // the seal cuts long labels and may know no name
    const board = { TTMI: ["P", 1, 72, null, null, "AI 高階載板、銅箔基板與高速 PCB".slice(0, SEALED_LABEL_LENGTH)] };
    expect(withDaily(topics.find((t) => t.id === "packaging"), board, () => false, () => undefined).leaders.at(-1)).toEqual(["TTMI", "TTMI", "每日篩選自動列入，未經人工查核｜AI 高階載板、銅箔基板與高速 PCB"]);
    expect(withDaily(semicap, undefined, () => false, String).leaders).toEqual(semicap.leaders);
  });
});
