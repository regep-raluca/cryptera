import { useState } from "react";
import { Terminal, Send } from "lucide-react";

interface WelcomeInputProps {
  input: string;
  onChange: (e: React.ChangeEvent<HTMLInputElement>) => void;
  onKeyDown: (e: React.KeyboardEvent) => void;
  onSend: () => void;
}

export default function WelcomeInput({
  input,
  onChange,
  onKeyDown,
  onSend,
}: WelcomeInputProps) {
  const [isFocused, setIsFocused] = useState(false);

  return (
    <div className={`w-full glass rounded-xl p-1.5 flex gap-2 items-center transition-all duration-300 ${
      isFocused ? "neon-glow" : ""
    }`}>
      <div className="flex items-center justify-center w-9 h-9 text-primary/60">
        <Terminal className="w-4 h-4" />
      </div>
      <input
        type="text"
        value={input}
        onChange={onChange}
        onKeyDown={onKeyDown}
        onFocus={() => setIsFocused(true)}
        onBlur={() => setIsFocused(false)}
        placeholder="Introdu o întrebare despre criptografie..."
        className="flex-1 bg-transparent border-0 text-base py-2.5 text-foreground placeholder:text-muted-foreground focus:outline-none font-sans"
      />
      <button
        onClick={onSend}
        disabled={!input.trim()}
        className="w-10 h-10 rounded-lg bg-primary text-primary-foreground flex items-center justify-center hover:bg-primary/90 disabled:opacity-40 neon-glow-sm transition-all"
      >
        <Send className="w-4 h-4" />
      </button>
    </div>
  );
}
