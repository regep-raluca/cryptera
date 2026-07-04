import { X, Activity, Timer, Binary, Cpu } from "lucide-react";
import { AreaChart, Area, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid } from "recharts";
import MetricCard from "../MetricCard";

interface RsaDashboardProps {
  onClose: () => void;
  rsaData: {
    algorithm: string;
    time: string;
    keySize: string;
    complexity: string;
    results: Record<string, { ciphertext: string; time: number }>;
  };
}

export default function RsaDashboard({ onClose, rsaData }: RsaDashboardProps) {
  const areaData = [
    { name: "RSA-1024", time: rsaData.results["RSA-1024"]?.time || 0 },
    { name: "RSA-2048", time: rsaData.results["RSA-2048"]?.time || 0 },
    { name: "RSA-4096", time: rsaData.results["RSA-4096"]?.time || 0 },
  ];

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
                  <span className="w-1.5 h-1.5 rounded-full bg-accent animate-pulse" /> LIVE
                </span>
              </h2>
              <p className="text-xs font-mono text-muted-foreground">{">"} {rsaData.algorithm} {"// ENCRYPTION COMPLETE"}</p>
            </div>
          </div>
          <button onClick={onClose} className="p-2 rounded-lg glass hover:bg-secondary/50 transition-colors group">
            <X className="w-5 h-5 text-muted-foreground group-hover:text-foreground transition-colors" />
          </button>
        </header>

        <div className="flex-1 overflow-y-auto p-6 space-y-6 scrollbar-none [&::-webkit-scrollbar]:hidden [-ms-overflow-style:none] [scrollbar-width:none]">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <MetricCard title="Timp de execuție" value={rsaData.time} unit="s" icon={Timer} color="cyan" />
            <MetricCard title="Dimensiune Cheie" value={rsaData.keySize} unit="biți" icon={Binary} color="emerald" />
            <MetricCard title="Complexitate" value={rsaData.complexity} icon={Cpu} color="purple" />
          </div>

          <div className="glass rounded-xl p-5">
            <div className="flex items-center justify-between mb-6">
              <div>
                <h3 className="font-semibold text-foreground">Timp execuție vs. Dimensiune cheie</h3>
                <p className="text-xs font-mono text-muted-foreground mt-1">{">"} TIME_VS_KEY_SIZE // REALTIME_METRICS</p>
              </div>
              <div className="flex items-center gap-2 text-xs font-mono">
                <span className="w-3 h-3 rounded-full bg-[oklch(0.80_0.18_185)]" />
                <span className="text-muted-foreground">Timp execuție (s)</span>
              </div>
            </div>
            <div className="h-64">
              <ResponsiveContainer width="100%" height="100%">
                <AreaChart data={areaData} margin={{ top: 10, right: 10, left: 0, bottom: 0 }}>
                  <defs>
                    <linearGradient id="rsaGradient" x1="0" y1="0" x2="0" y2="1">
                      <stop offset="5%" stopColor="oklch(0.80 0.18 185)" stopOpacity={0.3} />
                      <stop offset="95%" stopColor="oklch(0.80 0.18 185)" stopOpacity={0} />
                    </linearGradient>
                  </defs>
                  <CartesianGrid strokeDasharray="3 3" stroke="oklch(0.30 0.03 260 / 0.3)" vertical={false} />
                  <XAxis
                    dataKey="name"
                    tick={{ fill: "oklch(0.60 0.01 250)", fontSize: 11, fontFamily: "Fira Code, monospace" }}
                    axisLine={{ stroke: "oklch(0.30 0.03 260 / 0.5)" }}
                    tickLine={false}
                  />
                  <YAxis
                    tick={{ fill: "oklch(0.60 0.01 250)", fontSize: 11, fontFamily: "Fira Code, monospace" }}
                    tickFormatter={(v) => `${v}s`}
                    axisLine={{ stroke: "oklch(0.30 0.03 260 / 0.5)" }}
                    tickLine={false}
                  />
                  <Tooltip
                    contentStyle={{
                      backgroundColor: "oklch(0.12 0.02 260 / 0.95)",
                      border: "1px solid oklch(0.30 0.03 260 / 0.5)",
                      borderRadius: "12px",
                      fontFamily: "Fira Code, monospace",
                      fontSize: "12px",
                    }}
                    labelStyle={{ color: "oklch(0.80 0.18 185)", fontWeight: 600 }}
                    itemStyle={{ color: "oklch(0.95 0.01 250)" }}
                    formatter={(value) => [typeof value === "number" ? `${value.toFixed(4)}s` : value, "Timp execuție"]}
                  />
                  <Area
                    type="monotone"
                    dataKey="time"
                    name="Timp execuție"
                    stroke="oklch(0.80 0.18 185)"
                    strokeWidth={3}
                    fill="url(#rsaGradient)"
                    dot={{ fill: "oklch(0.80 0.18 185)", strokeWidth: 0, r: 5 }}
                    activeDot={{ r: 8, fill: "oklch(0.80 0.18 185)", stroke: "oklch(0.80 0.18 185 / 0.3)", strokeWidth: 8 }}
                    style={{ filter: "drop-shadow(0 0 8px oklch(0.80 0.18 185 / 0.5))" }}
                  />
                </AreaChart>
              </ResponsiveContainer>
            </div>
          </div>

          <div className="glass rounded-xl overflow-hidden">
            <div className="bg-[oklch(0.05_0.01_260)] p-5">
              <pre className="font-mono text-sm leading-loose overflow-x-hidden">
                  <code className="block text-muted-foreground mb-3">
                  <span className="text-primary">cryptera</span><span className="text-accent">@</span><span className="text-primary">secure</span><span className="text-muted-foreground">:~ $ </span>
                  <span className="text-foreground">{rsaData.algorithm.toLowerCase()} --encrypt --output hex</span>
                </code>
                <code className="block text-muted-foreground mb-2">{">"} {rsaData.algorithm} encrypted output:</code>
                <code className="block text-[oklch(0.75_0.20_145)]">{rsaData.results[rsaData.algorithm]?.ciphertext || "N/A"}</code>
                <code className="block text-muted-foreground mt-3">
                  <span className="text-primary">cryptera</span><span className="text-accent">@</span><span className="text-primary">secure</span><span className="text-muted-foreground">:~ $ </span>
                  <span className="terminal-cursor text-[oklch(0.75_0.20_145)]">_</span>
                </code>
              </pre>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}