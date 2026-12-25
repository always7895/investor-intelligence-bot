import { describe, expect, it } from "vitest";
import { factRows, valuationText } from "../src/v213/card-extras";
import { buildMacroTop5OverviewFlex } from "../src/v213/macro-products";
import { chokeFor } from "../src/v213/v352-ux";

const makeCard = (rank: number, id: string, name: string, vc: string, sc = "可比 RPO 申報不足（0 家），積壓訂單未量化") => ({
  rank,
  industry_id: id,
  industry_name: name,
  current_state: "BLS 生產者物價指數年增 +5.0%。",
  outlook_12_36m: "資料階段：驗證中（雙來源確認）。",
  growth: {
    rate_pct: 50.0,
    units: "% YoY",
    period: "2026 Q3",
    type: "actual",
    publisher: "U.S. SEC EDGAR XBRL frames",
    date: "2026-09-30",
    source_id: "sec-xbrl-frames-revenue",
    url: "https://data.sec.gov/api/xbrl/frames/us-gaap/Revenues/USD/CY2026Q3.json",
  },
  demand_drivers: ["5 家申報成員季營收年增 +50.0%"],
  supply_constraint_chokepoint: sc,
  pricing: "BLS 生產者物價指數年增 +5.0%",
  value_chain_position: vc,
  beneficiaries_key_suppliers: ["MU"],
  catalysts: { m6: "訊號有效至 2027-05-09", y1: "每季重算", y2: "無" },
  risks_lifecycle: "目前沒有觸發的緩解訊號",
  opportunity_score: 70,
  confidence: { data_completeness: 80, source_independence: 100, verification_status: "OFFICIAL_DATA_COMPUTED" },
});

describe("v19.5.9 macro chokepoints, balanced pagination, withheld notice, and zero dividend", () => {
  it("resolves exact 1:1 chokepoints by industry_id without MLCC or RPO leakage", () => {
    const metals = chokeFor("純度成分股 FCX、SCCO、MP、LIN、APD、UUUU 6 家", "strategic_metals_copper_rare_earth");
    expect(metals).toContain("銅礦");
    expect(metals).not.toContain("MLCC");

    const hbm = chokeFor("純度成分股 MU、AMKR、KLIC、ONTO、CAMT、FORM 6 家", "advanced_packaging_hbm");
    expect(hbm).toContain("HBM");
    expect(hbm).not.toContain("製程檢測點");

    const pcb = chokeFor("純度成分股 TTMI、SANM、CLS、JBL 7 家", "ai_pcb_ccl_abf_substrates");
    expect(pcb).toContain("PCB");
    expect(pcb).not.toContain("RPO");
  });

  it("paginates 16 overflow industries evenly (#6–#13, #14–#21) and hides withheld notice when 0 signals withheld", () => {
    const top5 = [
      makeCard(1, "advanced_packaging_hbm", "先進封裝與高頻寬記憶體 (Advanced Packaging & HBM)", "純度成分股 MU、AMKR 6 家"),
      makeCard(2, "ai_compute_asic", "AI 算力晶片與客製化 ASIC (AI Silicon)", "純度成分股 NVDA、AVGO 5 家"),
      makeCard(3, "enterprise_storage_hdd_nand", "企業級高容量儲存與快閃記憶體 (Enterprise Storage)", "純度成分股 STX、WDC 5 家"),
      makeCard(4, "semicap_euv_etch_materials", "半導體前段微影蝕刻設備與特用材料 (Semicap)", "純度成分股 AMAT、LRCX 5 家"),
      makeCard(5, "high_speed_interconnect_dsp", "高速互連晶片、交換器與主動銅纜 (Interconnect)", "純度成分股 ANET、CRDO 5 家"),
    ];
    const overflow = Array.from({ length: 16 }, (_, i) =>
      makeCard(
        6 + i,
        i === 0 ? "ai_pcb_ccl_abf_substrates" : i === 4 ? "strategic_metals_copper_rare_earth" : `ind_${6 + i}`,
        `細分產業${6 + i} (Sub ${6 + i})`,
        "純度成分股 FCX、MP 6 家",
      ),
    );
    const msgs = buildMacroTop5OverviewFlex({
      title: "TOP5產業總覽",
      generated_at: "2026-12-25T13:00:00Z",
      horizon: "12-36M",
      phase_knowledge_withheld: { affected_industries: 0, signals: 0 },
      industries: top5,
      overflow_industries: overflow,
    });
    const raw = JSON.stringify(msgs);
    expect(raw).not.toContain("階段知悉時間覆蓋未確認");
    expect(raw).toContain("#6–13");
    expect(raw).toContain("#14–21");
    expect(raw).not.toContain("#21–21");
    expect(raw).not.toContain("瓶頸：可比 RPO 申報不足");
  });

  it("renders dy=0 clearly as un-paid dividend rather than missing data", () => {
    const f = { pe: null, peR: "近四季虧損", dy: 0, dyP: "2026-12" };
    expect(valuationText(f)).toContain("殖利率 未配息");
    const rows = Object.fromEntries(factRows(f));
    expect(rows["殖利率"]).toContain("0%（未配息）");
  });
});
