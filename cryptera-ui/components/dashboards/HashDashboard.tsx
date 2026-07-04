import { X, Activity, Timer, Binary, Cpu } from "lucide-react";
import { Radar, RadarChart, PolarGrid, PolarAngleAxis, ResponsiveContainer, Tooltip } from "recharts";
import MetricCard from "../MetricCard";

interface HashDashboardProps {
  onClose: () => void;
  hashData: {
    algorithm: string;
    time: string;
    bits: string;
    complexity: string;
    results: Record<string, { digest?: string; time: number }>;
  };
}

export default function HashDashboard({ onClose, hashData }: HashDashboardProps) {
  const maxTime = Math.max(
    hashData.results["MD5"]?.time || 0,
    hashData.results["SHA256"]?.time || 0,
    hashData.results["SHA512"]?.time || 0,
    0.000001
  );

  const radarData = [
    {
      metric: "Viteză",
      MD5: Number((100 - (hashData.results["MD5"]?.time || 0) / maxTime * 100).toFixed(1)),
      SHA256: Number((100 - (hashData.results["SHA256"]?.time || 0) / maxTime * 100).toFixed(1)),
      SHA512: Number((100 - (hashData.results["SHA512"]?.time || 0) / maxTime * 100).toFixed(1)),
    },
    {
      metric: "Securitate",
      MD5: 30,
      SHA256: 85,
      SHA512: 100,
    },
    {
      metric: "Digest (biți)",
      MD5: 25,
      SHA256: 50,
      SHA512: 100,
    },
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
              <p className="text-xs font-mono text-muted-foreground">{">"} {hashData.algorithm} {"// HASH_COMPLETE"}</p>
            </div>
          </div>
          <button onClick={onClose} className="p-2 rounded-lg glass hover:bg-secondary/50 transition-colors group">
            <X className="w-5 h-5 text-muted-foreground group-hover:text-foreground transition-colors" />
          </button>
        </header>

        <div className="flex-1 overflow-y-auto p-6 space-y-6 scrollbar-none [&::-webkit-scrollbar]:hidden [-ms-overflow-style:none] [scrollbar-width:none]">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <MetricCard title="Timp de execuție" value={hashData.time} unit="s" icon={Timer} color="cyan" />
            <MetricCard title="Dimensiune Digest" value={hashData.bits} unit="biți" icon={Binary} color="emerald" />
            <MetricCard title="Complexitate" value={hashData.complexity} icon={Cpu} color="purple" />
          </div>

          <div className="glass rounded-xl p-5">
            <div className="flex items-center justify-between mb-4">
              <div>
                <h3 className="font-semibold text-foreground">Comparație algoritmi hash</h3>
                <p className="text-xs font-mono text-muted-foreground mt-1">{">"} RADAR_ANALYSIS // REALTIME_METRICS</p>
              </div>
              <div className="flex items-center gap-4 text-xs font-mono">
                <div className="flex items-center gap-2">
                  <span className="w-3 h-3 rounded-full bg-[oklch(0.80_0.18_185)]" />
                  <span className="text-muted-foreground">MD5</span>
                </div>
                <div className="flex items-center gap-2">
                  <span className="w-3 h-3 rounded-full bg-[oklch(0.75_0.17_160)]" />
                  <span className="text-muted-foreground">SHA-256</span>
                </div>
                <div className="flex items-center gap-2">
                  <span className="w-3 h-3 rounded-full bg-[oklch(0.70_0.18_300)]" />
                  <span className="text-muted-foreground">SHA-512</span>
                </div>
              </div>
            </div>
            <div className="h-72">
              <ResponsiveContainer width="100%" height="100%">
                <RadarChart data={radarData} margin={{ top: 10, right: 30, bottom: 10, left: 30 }}>
                  <PolarGrid stroke="oklch(0.30 0.03 260 / 0.5)" />
                  <PolarAngleAxis
                    dataKey="metric"
                    tick={{ fill: "oklch(0.60 0.01 250)", fontSize: 11, fontFamily: "Fira Code, monospace" }}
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
                  />
                  <Radar
                    name="MD5"
                    dataKey="MD5"
                    stroke="oklch(0.80 0.18 185)"
                    fill="oklch(0.80 0.18 185)"
                    fillOpacity={0.15}
                    strokeWidth={2}
                  />
                  <Radar
                    name="SHA-256"
                    dataKey="SHA256"
                    stroke="oklch(0.75 0.17 160)"
                    fill="oklch(0.75 0.17 160)"
                    fillOpacity={0.15}
                    strokeWidth={2}
                  />
                  <Radar
                    name="SHA-512"
                    dataKey="SHA512"
                    stroke="oklch(0.70 0.18 300)"
                    fill="oklch(0.70 0.18 300)"
                    fillOpacity={0.15}
                    strokeWidth={2}
                  />
                </RadarChart>
              </ResponsiveContainer>
            </div>
          </div>

          <div className="glass rounded-xl overflow-hidden">
            <div className="bg-[oklch(0.05_0.01_260)] p-5">
              <pre className="font-mono text-sm leading-loose overflow-x-hidden">
                <code className="block text-muted-foreground mb-3">
                  <span className="text-primary">cryptera</span><span className="text-accent">@</span><span className="text-primary">secure</span><span className="text-muted-foreground">:~ $ </span>
                  <span className="text-foreground">{hashData.algorithm.toLowerCase()} --hash --output hex</span>
                </code>
                <code className="block text-muted-foreground mb-2">{">"} {hashData.algorithm} hash output:</code>
                <code className="block text-[oklch(0.75_0.20_145)]">{hashData.results[hashData.algorithm]?.digest || "N/A"}</code>
              </pre>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}