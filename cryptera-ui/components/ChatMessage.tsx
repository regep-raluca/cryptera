import { Shield, User } from "lucide-react";
import { Message } from "@/types";

interface ChatMessageProps {
  message: Message;
}

export default function ChatMessage({ message }: ChatMessageProps) {
  const isCryptera = message.sender === "cryptera";

  return (
    <div
      className={`flex gap-3 p-4 rounded-xl transition-all duration-300 ${
        isCryptera
          ? "glass border-primary/10"
          : "bg-primary/5 border border-primary/20 ml-6"
      }`}
    >
      <div
        className={`flex-shrink-0 w-9 h-9 rounded-lg flex items-center justify-center ${
          isCryptera
            ? "bg-primary/20 text-primary neon-glow-sm"
            : "bg-accent/20 text-accent"
          }`}
      >
        {isCryptera ? <Shield className="w-5 h-5" /> : <User className="w-5 h-5" />}
      </div>
      <div className="flex-1 min-w-0">
        <p
          className={`text-xs font-mono mb-1.5 uppercase tracking-wider ${
            isCryptera ? "text-primary/80" : "text-accent/80"
          }`}
        >
          {isCryptera ? "> CRYPTERA" : "> USER"}
        </p>
        <p className="text-foreground leading-relaxed text-sm whitespace-pre-wrap">
          {message.text}
        </p>
      </div>
    </div>
  );
}