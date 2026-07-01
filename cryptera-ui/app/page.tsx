"use client";

import { useState, useRef, useEffect } from "react";
import { Hexagon, Shield, Send, Upload, X } from "lucide-react";

import { Message, DashboardType, RasaResponse } from "@/types";
import { suggestions } from "@/constants";
import WelcomeInput from "@/components/WelcomeInput";
import ChatMessage from "@/components/ChatMessage";

import SymmetricDashboard from "@/components/dashboards/SymmetricDashboard";
import HashDashboard from "@/components/dashboards/HashDashboard";
import RsaDashboard from "@/components/dashboards/RsaDashboard";

export default function CrypteraChatbot() {
  const [messages, setMessages] = useState<Message[]>([
    {
      id: "init",
      text: "Sesiune inițializată. Sunt Cryptera, ghidul tău în universul criptografiei. Explorează definiții clare de concepte sau lansează benchmark-uri de performanță direct în dashboard.",
      sender: "cryptera",
    },
  ]);
  const [input, setInput] = useState("");
  const [activeDashboard, setActiveDashboard] = useState<DashboardType>("NONE");

  const [benchmarkData, setBenchmarkData] = useState({
    time: "0",
    size: "0",
    complexity: "O(n)",
    algorithm: "AES",
    mode: "CBC",
    results: {} as Record<string, { time: number }>,
    inputText: "CryptoDemo"
  });

  const [hashData, setHashData] = useState({
    algorithm: "SHA256",
    time: "0",
    bits: "0",
    complexity: "O(n)",
    results: {} as Record<string, { digest?: string; time: number }>,
    inputText: "CryptoDemo"
  });

  const [rsaData, setRsaData] = useState({
    algorithm: "RSA-4096",
    time: "0",
    keySize: "0",
    complexity: "O(n³)",
    results: {} as Record<string, { ciphertext: string; time: number }>,
    inputText: "CryptoDemo"
  });

  const messagesEndRef = useRef<HTMLDivElement>(null);
  const [isLoading, setIsLoading] = useState(false);
  const [copied, setCopied] = useState(false);
  const [ciphertext, setCiphertext] = useState("Așteptare date pentru criptare...");
  const sessionId = useRef(`user_${Date.now()}`);
  const fileInputRef = useRef<HTMLInputElement>(null);
  const [fileContent, setFileContent] = useState<string | null>(null);
  const [, setFileName] = useState<string | null>(null);
  const [uploadError, setUploadError] = useState<string | null>(null);
  const [showFileChips, setShowFileChips] = useState(false);

  const handleCopy = () => {
    navigator.clipboard.writeText(ciphertext);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  useEffect(() => {
    if (messagesEndRef.current) {
      setTimeout(() => { messagesEndRef.current?.scrollIntoView({ behavior: "smooth" }); }, 80);
    }
  }, [messages, activeDashboard, isLoading]);

  const handleSend = async (overrideText?: string) => {
    const textDeTrimis = typeof overrideText === 'string' ? overrideText : input;
    if (!textDeTrimis.trim()) return;
    
    const uniqueUserId = `user_${Date.now()}_${Math.random().toString(36).substr(2, 5)}`;
    setMessages((prev) => [...prev, { id: uniqueUserId, text: textDeTrimis, sender: "user" }]);
    if (!overrideText) setInput("");
    setFileContent(null);
    setFileName(null);

    try {
      setIsLoading(true);
      const response = await fetch("http://localhost:5005/webhooks/rest/webhook", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          sender: sessionId.current,
          message: textDeTrimis,
          metadata: fileContent ? { file_content: fileContent } : {}
        }),
      });
      const data = await response.json();

      data.forEach((botResponse: RasaResponse, index: number) => {
        const uniqueBotId = `bot_${Date.now()}_${index}`;
        if (botResponse.text) {
          setMessages((prev) => [...prev, { id: uniqueBotId, text: botResponse.text || "", sender: "cryptera" }]);
        }

        if (botResponse.custom && botResponse.custom.command === "open_crypto_dashboard") {
          const results = botResponse.custom.results || {};
          const algo = botResponse.custom.algorithm || "AES";
          const mode = botResponse.custom.mode || "CBC";
          const algoMode = `${algo}-${mode}`;
          const algoData = results[algoMode] || {};
          
          setBenchmarkData({
            time: algoData.time?.toString() || "0",
            size: algoData.encrypted_size_bytes?.toString() || "0",
            complexity: algoData.complexity || "O(n)",
            algorithm: algo,
            mode: mode,
            results: results as Record<string, { time: number }>,
            inputText: botResponse.custom.input_text || "CryptoDemo"
          });
          setActiveDashboard("SYMMETRIC"); 
          setCiphertext(algoData.ciphertext || "Date indisponibile");
        } else if (botResponse.custom && botResponse.custom.command === "open_hash_dashboard") {
          const HoboResults = botResponse.custom.results || {};
          const algo = botResponse.custom.algorithm || "SHA256";
          const algoData = HoboResults[algo] || {};
          setHashData({
            algorithm: algo,
            time: algoData.time?.toString() || "0",
            bits: algoData.bits?.toString() || "0",
            complexity: "O(n)",
            results: HoboResults as Record<string, { digest?: string; time: number }>,
            inputText: botResponse.custom.input_text || "CryptoDemo"
          });
          setActiveDashboard("HASH"); 
        } else if (botResponse.custom && botResponse.custom.command === "open_rsa_dashboard") {
          const results = botResponse.custom.results || {};
          const algo = botResponse.custom.algorithm || "RSA-4096";
          const algoData = results[algo] || {};
          setRsaData({
            algorithm: algo,
            time: algoData.time?.toString() || "0",
            keySize: algoData.key_size?.toString() || "0",
            complexity: "O(n³)",
            results: results as Record<string, { ciphertext: string; time: number }>,
            inputText: botResponse.custom.input_text || "CryptoDemo"
          });
          setActiveDashboard("RSA"); 
        }
      });
    } catch (error) {
      console.error(error);
      setMessages((prev) => [...prev, { id: `err_${Date.now()}`, text: "Nu am putut contacta serverul. Verifică dacă RASA rulează.", sender: "cryptera" }]);
    } finally {
      setIsLoading(false);
    }
  };

  const handleFileUpload = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;
    
    if (!file.name.endsWith('.txt')) {
      setUploadError('Doar fișiere .txt sunt acceptate.');
      return;
    }
    if (file.size > 5 * 1024) {
      setUploadError('Fișierul depășește limita de 5KB.');
      return;
    }

    const reader = new FileReader();
    reader.onload = (event) => {
      setFileContent((event.target?.result as string).trim());
      setFileName(file.name);
      setShowFileChips(true);
      setMessages((prev) => [...prev, { id: `up_${Date.now()}`, text: `Am încărcat fișierul "${file.name}". Ce operație dorești să aplici?`, sender: "cryptera" }]);
    };
    reader.readAsText(file);
    e.target.value = '';
  };

  const showWelcome = messages.length === 1;
  const isAnyDashboardOpen = activeDashboard !== "NONE"; 

  return (
    <main className="relative min-h-screen bg-background overflow-hidden">
      <div className="fixed inset-0 pointer-events-none opacity-20" style={{ backgroundImage: `linear-gradient(oklch(0.80 0.18 185 / 0.15) 1px, transparent 1px), linear-gradient(90deg, oklch(0.80 0.18 185 / 0.15) 1px, transparent 1px)`, backgroundSize: "60px 60px" }} />
      <div className="fixed inset-0 pointer-events-none" style={{ background: `radial-gradient(ellipse at 50% 0%, oklch(0.80 0.18 185 / 0.08) 0%, transparent 50%), radial-gradient(ellipse at 0% 100%, oklch(0.70 0.18 300 / 0.05) 0%, transparent 40%), radial-gradient(ellipse at 100% 100%, oklch(0.75 0.17 160 / 0.05) 0%, transparent 40%)` }} />

      <header className="relative z-20 flex items-center justify-center py-8">
        <div className="flex flex-col items-center text-center">
          {!showWelcome && (
            <div className="relative mb-3 animate-in fade-in duration-300">
              <Hexagon className="w-10 h-10 text-primary" strokeWidth={1.5} />
              <Shield className="w-5 h-5 text-primary absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2" />
            </div>
          )}
          <h1 className="text-4xl font-bold tracking-tight gradient-text pb-1">Cryptera</h1>
          <p className="font-mono text-xs text-muted-foreground tracking-widest mt-2">{"// SECURE PROTOCOLS & ANALYTICS v1.0"}</p>
        </div>
      </header>

      <div className="relative z-10 px-4 md:px-6 lg:px-8 pb-8">
        <div className={`mx-auto transition-all duration-700 ease-in-out ${isAnyDashboardOpen ? "max-w-7xl flex gap-6" : "max-w-3xl"}`}>
          
          <div className={`transition-all duration-700 ease-in-out ${isAnyDashboardOpen ? "w-[30%]" : "w-full"} ${showWelcome ? "relative min-h-[75vh] h-full" : ""}`}>
            {showWelcome ? (
              <div className="w-full max-w-2xl mx-auto flex flex-col items-center h-full">
                <div className="relative mb-8 mt-4">
                  <div className="absolute inset-0 blur-3xl bg-primary/20 rounded-full scale-150" />
                  <div className="relative w-24 h-24 rounded-full glass flex items-center justify-center neon-glow">
                    <Hexagon className="w-12 h-12 text-primary" strokeWidth={1} />
                    <Shield className="w-6 h-6 text-primary absolute" />
                  </div>
                </div>
                <h2 className="text-2xl font-semibold text-foreground mb-4 text-center tracking-tight">
                  Bine ai venit la <span className="gradient-text">Cryptera</span>
                </h2>
                <p className="text-muted-foreground text-sm text-center max-w-md mx-auto leading-relaxed">
                  Asistentul tău pentru criptografie. Explorează algoritmi, analizează moduri de operare și rulează benchmark-uri comparative live.
                </p>
                
                  <div className="absolute bottom-0 left-1/2 -translate-x-1/2 flex flex-col items-center gap-4 w-full px-4 max-w-2xl">                  <div className="flex flex-wrap gap-3 justify-center w-full">
                    {suggestions.map((s) => (
                      <button key={s} onClick={() => handleSend(s)} className="px-5 py-3 text-base rounded-lg font-mono bg-secondary/40 backdrop-blur-sm border border-border/60 text-primary/90 hover:text-primary hover:bg-secondary/60 hover:border-primary/50 hover-glitch transition-all duration-300">{s}</button>
                    ))}
                  </div>
                  <WelcomeInput input={input} onChange={(e) => setInput(e.target.value)} onKeyDown={(e) => e.key === "Enter" && handleSend()} onSend={handleSend} />
                  <p className="text-center text-xs text-muted-foreground font-mono pt-2">
                    <span className="text-primary">Cryptera</span> poate genera informații incorecte. Verifică întotdeauna sursele.
                  </p>
                </div>
              </div>
            ) : (
              <div className={`flex flex-col glass rounded-2xl overflow-hidden transition-all duration-500 ${isAnyDashboardOpen ? "h-[calc(100vh-180px)]" : "h-[calc(100vh-200px)]"}`}>
                {isAnyDashboardOpen && (
                  <header className="flex items-center gap-3 px-5 py-4 border-b border-border/50 bg-secondary/30 backdrop-blur-sm">
                    <div className="w-9 h-9 rounded-full glass flex items-center justify-center neon-glow-sm"><Shield className="w-4 h-4 text-primary" /></div>
                    <div>
                      <h2 className="font-semibold text-foreground text-sm">Cryptera</h2>
                      <p className="text-xs font-mono text-muted-foreground">ACTIVE_SESSION</p>
                    </div>
      
                    <div className="ml-auto flex items-center gap-2">
                      <span className="w-2 h-2 rounded-full bg-accent animate-pulse" />
                      <span className="text-xs text-muted-foreground font-mono">ONLINE</span>
                    </div>
                  </header>
                )}

                <div className="flex-1 overflow-y-auto p-4 space-y-4 scrollbar-none [&::-webkit-scrollbar]:hidden [-ms-overflow-style:none] [scrollbar-width:none]">
                  {messages.map((msg) => (
                    <ChatMessage key={msg.id} message={msg} />
                  ))}
                  
                  {isLoading && (
                    <div className="flex gap-3 p-4 rounded-xl glass border-primary/10">
                      <div className="flex-shrink-0 w-9 h-9 rounded-lg flex items-center justify-center bg-primary/20 text-primary neon-glow-sm"><Shield className="w-5 h-5" /></div>
                      <div className="flex flex-col justify-center">
                        <p className="text-xs font-mono mb-1.5 uppercase tracking-wider text-primary/80">{">"} CRYPTERA</p>
                        <div className="flex items-center gap-1.5">
                          <span className="w-2 h-2 rounded-full bg-primary animate-bounce [animation-delay:-0.3s]" />
                          <span className="w-2 h-2 rounded-full bg-primary animate-bounce [animation-delay:-0.15s]" />
                          <span className="w-2 h-2 rounded-full bg-primary animate-bounce" />
                          <span className="ml-2 text-xs text-muted-foreground font-mono">PROCESSING...</span>
                        </div>
                      </div>
                    </div>
                  )}
                  <div ref={messagesEndRef} />
                </div>

                {!showFileChips && (
                  <div className="flex flex-wrap gap-3 px-4 pb-2 pt-2">
                    {suggestions.map((s) => (
                      <button key={s} onClick={() => handleSend(s)} className="px-4 py-2 text-sm rounded-lg font-mono bg-secondary/40 border border-border/60 text-primary/90 hover:text-primary hover:bg-secondary/60 hover:border-primary/50 hover-glitch transition-all">{s}</button>
                    ))}
                  </div>
                )}

                {showFileChips && (
                  <div className="flex flex-wrap gap-2 px-4 pb-2 pt-2">
                    {["Criptează cu AES", "Criptează cu DES", "Criptează cu 3DES",
                      "Calculează MD5", "Calculează SHA256", "Calculează SHA512",
                      "Criptează cu RSA-1024", "Criptează cu RSA-2048", "Criptează cu RSA-4096"].map((chip) => (
                      <button key={chip} onClick={() => { setShowFileChips(false); handleSend(chip); }} className="px-4 py-2 text-sm rounded-lg font-mono bg-primary/20 border border-primary/40 text-primary hover:bg-primary/30 transition-all">{chip}</button>
                    ))}
                  </div>
                )}

                <div className="p-4">
                  <div className="flex gap-3 items-center">
                    <input type="text" value={input} onChange={(e) => setInput(e.target.value)} onKeyDown={(e) => e.key === "Enter" && handleSend()} placeholder="Introdu o întrebare despre criptografie..." className="flex-1 px-4 py-3 rounded-xl bg-input/80 border border-border/60 text-foreground placeholder:text-muted-foreground focus:outline-none focus:border-primary/60 transition-all font-sans" />
                    <input type="file" accept=".txt" ref={fileInputRef} onChange={handleFileUpload} className="hidden" />
                    <button onClick={() => fileInputRef.current?.click()} className="w-12 h-12 rounded-xl border border-border/60 bg-secondary/40 text-muted-foreground flex items-center justify-center hover:bg-secondary/60 hover:text-primary transition-all"><Upload className="w-5 h-5" /></button>
                    <button onClick={() => handleSend()} disabled={!input.trim()} className="w-12 h-12 rounded-xl bg-primary text-primary-foreground flex items-center justify-center hover:bg-primary/90 disabled:opacity-40 transition-all active:scale-95"><Send className="w-5 h-5" /></button>
                  </div>
                </div>

                {uploadError && (
                  <div className="mx-4 mb-2 px-4 py-2 rounded-lg bg-red-500/10 border border-red-500/30 text-red-400 text-xs font-mono flex items-center justify-between">
                    <span>{uploadError}</span>
                    <button onClick={() => setUploadError(null)} className="ml-2 hover:text-red-300">
                      <X className="w-3 h-3" />
                    </button>
                  </div>
                )}

                <p className="text-center text-xs text-muted-foreground font-mono pb-3">
                  <span className="text-primary">Cryptera</span> poate genera informații incorecte. Verifică întotdeauna sursele.
                </p>
              </div>
            )}
          </div>

          {activeDashboard === "SYMMETRIC" && <SymmetricDashboard onClose={() => setActiveDashboard("NONE")} ciphertext={ciphertext} onCopy={handleCopy} copied={copied} benchmarkData={benchmarkData} />}
          {activeDashboard === "HASH" && <HashDashboard onClose={() => setActiveDashboard("NONE")} hashData={hashData} />}
          {activeDashboard === "RSA" && <RsaDashboard onClose={() => setActiveDashboard("NONE")} rsaData={rsaData} />}

        </div>  
      </div>
    </main>
  );
}