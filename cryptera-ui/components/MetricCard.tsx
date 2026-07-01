"use client";

import { LucideIcon } from "lucide-react";
import { colorStyles } from "@/constants";

interface MetricCardProps {
  title: string;
  value: string;
  unit?: string;
  icon: LucideIcon;
  color?: "cyan" | "emerald" | "purple";
}

export default function MetricCard({
  title,
  value,
  unit,
  icon: Icon,
  color = "cyan",
}: MetricCardProps) {
  const styles = colorStyles[color];

  return (
    <div className={`glass rounded-xl p-5 transition-all duration-300 group hover:border-primary/30 ${styles.glow}`}>
      <div className="flex items-center gap-3 mb-4">
        <div className={`w-10 h-10 rounded-lg flex items-center justify-center ${styles.iconBg}`}>
          <Icon className={`w-5 h-5 ${styles.iconColor}`} />
        </div>
        <span className="text-sm font-mono text-muted-foreground uppercase tracking-wider">{title}</span>
      </div>
  
      <div className="flex items-baseline gap-1.5">
        <span className={`text-4xl font-bold font-mono bg-gradient-to-r bg-clip-text text-transparent ${styles.gradient}`}>
          {value}
        </span>
        {unit && (
          <span className="text-lg font-mono text-muted-foreground">{unit}</span>
        )}
      </div>
    </div>
  );
}