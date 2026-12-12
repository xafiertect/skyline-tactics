import { useState } from "react";

export function DashboardPage() {
  const [activeTab, setActiveTab] = useState<"utility" | "operator" | "brief">("utility");

  return (
    <div className="min-h-screen bg-hud-canvas text-slate-100 flex flex-col">
      <header className="border-b border-hud-border bg-hud-panel/90 px-6 py-3 flex items-center justify-between">
        <div className="flex items-center gap-3">
          <span className="h-2.5 w-2.5 rounded-full bg-hud-crimson shadow-[0_0_10px_#FF4655]" />
          <h1 className="text-sm font-bold tracking-widest uppercase">Skyline Tactics</h1>
          <span className="text-xs text-slate-400 font-mono">GRID Tactical HUD · v0.1</span>
        </div>
        <div className="flex items-center gap-2 text-xs font-mono">
          <span className="px-2.5 py-1 rounded bg-slate-800 border border-hud-border">MAP: ASCENT</span>
          <span className="px-2.5 py-1 rounded bg-slate-800 border border-hud-border">SIDE: DEFENSE</span>
          <span className="px-2.5 py-1 rounded bg-emerald-950/60 text-hud-emerald border border-emerald-700/40">
            n = 17 ROUNDS (HIGH)
          </span>
        </div>
      </header>

      <main className="flex-1 grid grid-cols-1 lg:grid-cols-12 gap-4 p-4">
        <section className="lg:col-span-7 rounded-xl border border-hud-border bg-hud-panel p-4 flex flex-col justify-between">
          <div className="flex items-center justify-between mb-3">
            <h2 className="text-xs font-semibold uppercase tracking-wider text-hud-cyan">
              2D Tactical Minimap (Canvas + SVG Overlay)
            </h2>
            <span className="text-[11px] font-mono text-slate-400">Normalized UV [0.0 – 1.0]</span>
          </div>
          <div className="flex-1 min-h-[380px] rounded-lg border border-dashed border-slate-700 bg-slate-950/70 flex items-center justify-center text-slate-400 text-sm">
            Interactive VALORANT Minimap Canvas &amp; SVG Sightline Layer
          </div>
        </section>

        <aside className="lg:col-span-5 rounded-xl border border-hud-border bg-hud-panel p-4 flex flex-col gap-4">
          <div className="grid grid-cols-3 gap-2 text-xs font-semibold">
            {(["utility", "operator", "brief"] as const).map((tab) => (
              <button
                key={tab}
                onClick={() => setActiveTab(tab)}
                className={`py-2 rounded-lg border uppercase tracking-wide transition ${
                  activeTab === tab
                    ? "bg-hud-crimson/20 border-hud-crimson text-white"
                    : "bg-slate-900 border-hud-border text-slate-400 hover:text-slate-200"
                }`}
              >
                {tab}
              </button>
            ))}
          </div>

          <div className="rounded-lg border border-hud-border bg-slate-950/60 p-4 text-sm text-slate-300">
            {activeTab === "utility" && (
              <p>
                <strong className="text-hud-emerald">Gap Alert:</strong> Cypher Tripwire on A-Main
                (82% · 14/17 Buy Rounds). Mid-Link uncovered until 00:35.
              </p>
            )}
            {activeTab === "operator" && (
              <p>
                <strong className="text-hud-crimson">Predictive OP Alert:</strong> Interactive
                economy simulator &amp; 0–20s first-contact sightline profiler.
              </p>
            )}
            {activeTab === "brief" && (
              <p>
                <strong className="text-hud-cyan">Auto Pre-Match Brief:</strong> Evidence-grounded
                counter-strat synthesis with one-click PDF export.
              </p>
            )}
          </div>
        </aside>
      </main>
    </div>
  );
}
