// components/CiphertextOutput.tsx
"use client";

import { Terminal, Check, Copy } from "lucide-react";

interface CiphertextOutputProps {
  ciphertext: string;
  onCopy: () => void;
  copied: boolean;
  algorithm: string;
  mode: string;
}

export default function CiphertextOutput({
  ciphertext,
  onCopy,
  copied,
  algorithm,
  mode,
}: CiphertextOutputProps) {
  return (
    <div className="glass rounded-xl overflow-hidden">
      <div className="flex items-center justify-between px-5 py-3 bg-[oklch(0.05_0.01_260)] border-b border-border/30">
        <div className="flex items-center gap-3">
          <div className="flex gap-2">
            <span className="w-3 h-3 rounded-full bg-[oklch(0.65_0.25_25)]" />
            <span className="w-3 h-3 rounded-full bg-[oklch(0.80_0.18_90)]" />
            <span className="w-3 h-3 rounded-full bg-[oklch(0.75_0.17_160)]" />
          </div>
          <div className="flex items-center gap-2">
            <Terminal className="w-4 h-4 text-primary" />
            <span className="text-sm font-mono text-foreground">ciphertext_output.hex</span>
          </div>
        </div>
        
        <button
          onClick={onCopy}
          className={`flex items-center gap-2 px-3 py-1.5 rounded-lg text-xs font-mono transition-all duration-300 hover:bg-secondary/50 ${
            copied ? "text-accent" : "text-muted-foreground hover:text-foreground"
          }`}
        >
          {copied ? (
            <><Check className="w-4 h-4" /> COPIED</>
          ) : (
            <><Copy className="w-4 h-4" /> COPY</>
          )}
        </button>
      </div>
      
      <div className="bg-[oklch(0.05_0.01_260)] p-5">
        <pre className="font-mono text-sm leading-loose overflow-x-auto">
          <code className="block text-muted-foreground mb-3">
            <span className="text-primary">cryptera</span>
            <span className="text-accent">@</span>
            <span className="text-primary">secure</span>
            <span className="text-muted-foreground">:~ $ </span>
            <span className="text-foreground">{algorithm.toLowerCase()}-{mode.toLowerCase()} --encrypt --output hex</span>
          </code>
          <code className="block text-muted-foreground mb-2">
            {">"} {algorithm}-{mode} encrypted output:
          </code>
          
          <code className="block text-[oklch(0.75_0.20_145)] whitespace-pre-wrap break-all">
            {ciphertext}
          </code>
          <code className="block text-muted-foreground mt-3">
            <span className="text-primary">cryptera</span>
            <span className="text-accent">@</span>
            <span className="text-primary">secure</span>
            <span className="text-muted-foreground">:~ $ </span>
            <span className="terminal-cursor text-[oklch(0.75_0.20_145)]">_</span>
          </code>
        </pre>
      </div>
    </div>
  );
}