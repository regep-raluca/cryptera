"use client";

import { X, Activity, Timer, Binary, Cpu } from "lucide-react";
import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, Cell } from "recharts";
import MetricCard from "../MetricCard";
import CiphertextOutput from "../CiphertextOutput";

interface SymmetricDashboardProps {
  onClose: () => void;
  ciphertext: string;
  onCopy: () => void;
  copied: boolean;
  benchmarkData: {
    time: string;
    size: string;
    complexity: string;
    algorithm: string;
    mode: string;
    results: Record<string, { time: number }>;
  };
}

const CHART_KEYS = ["AES-CBC", "AES-ECB", "DES-CBC", "DES-ECB", "3DES-CBC", "3DES-ECB"];

const FAMILY_COLOR: Record<string, string> = {
  "AES-CBC": "oklch(0.80 0.18 185)",
  "AES-ECB": "oklch(0.80 0.18 185)",
  "DES-CBC": "oklch(0.75 0.17 160)",
  "DES-ECB": "oklch(0.75 0.17 160)",
  "3DES-CBC": "oklch(0.70 0.18 300)",
  "3DES-ECB": "oklch(0.70 0.18 300)",
};

interface ChartDatum {
  name: string;
  time: number;
}

interface CustomTooltipProps {
  active?: boolean;
  payload?: { payload: ChartDatum }[];
}

function CustomTooltip({ active, payload }: CustomTooltipProps) {
  if (!active || !payload || payload.length === 0) return null;
  const datum = payload[0].payload;
  return (
    <div
      style={{
        backgroundColor: "oklch(0.12 0.02 260 / 0.95)",
        border: "1px solid oklch(0.30 0.03 260 / 0.5)",
        borderRadius: "12px",
        fontFamily: "Fira Code, monospace",
        fontSize: "12px",
        padding: "10px 14px",
        minWidth: "170px",
      }}
    >
      <div style={{ color: "white", fontWeight: 600, marginBottom: "6px" }}>{datum.name}</div>
      <div style={{ color: "oklch(0.80 0.18 185)" }}>Timp execuție: {datum.time}s</div>
    </div>
  );
}

export default function SymmetricDashboard({
  onClose,
  ciphertext,
  onCopy,
  copied,
  benchmarkData,
}: SymmetricDashboardProps) {
  const activeKey = `${benchmarkData.algorithm}-${benchmarkData.mode}`;

  return (
    <div className="w-[70%] animate-in slide-in-from-right-10 duration-700">
      <div className="flex flex-col h-[calc(100vh-180px)] glass rounded-2xl overflow-hidden scanlines">
        
        <header className="flex items-center justify-between px-6 py-4 border-b border-border/50 bg-secondary/30 backdrop-blur-sm">
          <div className="flex items-center gap-4">
            <div className="w-10 h-10 rounded-xl glass flex items-center justify-center neon-glow-sm">
              <Activity className="w-5 h-5 text-primary" />
            </div>
            <div>
              <h2 className="font-semibold text-foreground flex items-center gap-2">
                Benchmark Analytics
                <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-full bg-accent/20 text-accent text-xs font-mono">
                  <span className="w-1.5 h-1.5 rounded-full bg-accent animate-pulse" />
                  LIVE
                </span>
              </h2>
              <p className="text-xs font-mono text-muted-foreground">
                {">"} {benchmarkData.algorithm}-{benchmarkData.mode} {"// EXECUTION_COMPLETE"}
              </p>
            </div>
          </div>
          <button onClick={onClose} className="p-2 rounded-lg glass hover:bg-secondary/50 transition-colors group">
            <X className="w-5 h-5 text-muted-foreground group-hover:text-foreground transition-colors" />
          </button>
        </header>

        <div className="flex-1 overflow-y-auto p-6 space-y-6 scrollbar-none [&::-webkit-scrollbar]:hidden [-ms-overflow-style:none] [scrollbar-width:none]">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <MetricCard title="Timp de execuție" value={benchmarkData.time} unit="s" icon={Timer} color="cyan" />
            <MetricCard title="Dimensiune Criptotext" value={benchmarkData.size} unit="bytes" icon={Binary} color="emerald" />
            <MetricCard title="Complexitate" value={benchmarkData.complexity} icon={Cpu} color="purple" />
          </div>

          <div className="glass rounded-xl p-5">
            <div className="flex items-center justify-between mb-6">
              <div>
                <h3 className="font-semibold text-foreground">Comparație performanță</h3>
                <p className="text-xs font-mono text-muted-foreground mt-1">{">"} TIME_VS_ALGORITHM // REALTIME_METRICS</p>
              </div>

              <div className="flex items-center gap-4 text-xs font-mono">
                <div className="flex items-center gap-2">
                  <span className="w-3 h-3 rounded-full bg-[oklch(0.80_0.18_185)]" />
                  <span className="text-muted-foreground">AES</span>
                </div>
                <div className="flex items-center gap-2">
                  <span className="w-3 h-3 rounded-full bg-[oklch(0.75_0.17_160)]" />
                  <span className="text-muted-foreground">DES</span>
                </div>
                <div className="flex items-center gap-2">
                  <span className="w-3 h-3 rounded-full bg-[oklch(0.70_0.18_300)]" />
                  <span className="text-muted-foreground">3DES</span>
                </div>
              </div>
            </div>
            <div className="h-72">
              <ResponsiveContainer width="100%" height="100%">
                <BarChart data={CHART_KEYS.map((name) => ({
                  name,
                  time: benchmarkData.results[name]?.time || 0,
                }))}>
                  <XAxis dataKey="name" tick={{ fill: "oklch(0.60 0.01 250)", fontSize: 11, fontFamily: "Fira Code, monospace" }} axisLine={{ stroke: "oklch(0.30 0.03 260 / 0.5)" }} />
                  <YAxis tick={{ fill: "oklch(0.60 0.01 250)", fontSize: 11, fontFamily: "Fira Code, monospace" }} tickFormatter={(v) => `${v}s`} axisLine={{ stroke: "oklch(0.30 0.03 260 / 0.5)" }} />
                  <Tooltip
                    cursor={{ fill: "oklch(0.30 0.03 260 / 0.3)" }}
                    content={<CustomTooltip />}
                  />
                  <Bar dataKey="time" name="Timp execuție" radius={[6, 6, 0, 0]}>
                    {CHART_KEYS.map((name) => {
                      const isActive = name === activeKey;
                      return (
                        <Cell
                          key={name}
                          fill={FAMILY_COLOR[name]}
                          fillOpacity={isActive ? 1 : 0.35}
                          style={
                            isActive
                              ? { filter: `drop-shadow(0 0 8px ${FAMILY_COLOR[name]} / 0.5))` }
                              : undefined
                          }
                        />
                      );
                    })}
                  </Bar>
                </BarChart>
              </ResponsiveContainer>
            </div>
          </div>

          <CiphertextOutput ciphertext={ciphertext} onCopy={onCopy} copied={copied} algorithm={benchmarkData.algorithm} mode={benchmarkData.mode} />
        </div>
      </div>
    </div>
  );
}
