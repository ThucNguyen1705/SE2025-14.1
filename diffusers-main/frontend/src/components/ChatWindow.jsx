import React, { useEffect, useRef, useState } from "react";
import { enhancePrompt, generateImage } from "../lib/api.js";
import Textarea from "./ui/Textarea.jsx";
import Button from "./ui/Button.jsx";

const DEFAULT_OPTS = {
  model: "sdxl",
  sampler: "DPM++ 2M",
  steps: 25,
  guidance: 6.5,
  seed: null,
  size: "1024x1024",
  negative: "blurry, low quality, watermark, text, jpeg artifacts",
  enhancePrompt: true
};

export default function ChatWindow() {
  const [messages, setMessages] = useState(() => JSON.parse(localStorage.getItem("sd.messages") || "[]"));
  const [input, setInput] = useState("");
  const [busy, setBusy] = useState(false);
  const bottomRef = useRef(null);

  const [opts, setOpts] = useState(() => JSON.parse(localStorage.getItem("sd.options") || JSON.stringify(DEFAULT_OPTS)));

  useEffect(() => localStorage.setItem("sd.messages", JSON.stringify(messages)), [messages]);
  useEffect(() => bottomRef.current?.scrollIntoView({ behavior: "smooth" }), [messages]);

  useEffect(() => {
    const handler = (e) => setOpts(JSON.parse(localStorage.getItem("sd.options") || JSON.stringify(DEFAULT_OPTS)));
    window.addEventListener("opts:update", handler);
    return () => window.removeEventListener("opts:update", handler);
  }, []);

  async function onSend() {
    if (!input.trim() || busy) return;
    const id = crypto.randomUUID();
    setMessages((m) => [...m, { id, role: "user", text: input }]);
    setBusy(true);
    try {
      const prompt = opts.enhancePrompt ? await enhancePrompt(input) : input;
      const { url, meta } = await generateImage(prompt, opts);
      setMessages((m) => [...m, { id: crypto.randomUUID(), role: "assistant", imageUrl: url, meta }]);
      const history = JSON.parse(localStorage.getItem("sd.history") || "[]");
      history.unshift({ id: crypto.randomUUID(), prompt: input, url, createdAt: Date.now(), meta });
      localStorage.setItem("sd.history", JSON.stringify(history.slice(0, 60)));
      window.dispatchEvent(new Event("history:update"));
      setInput("");
    } catch (e) {
      setMessages((m) => [...m, { id: crypto.randomUUID(), role: "assistant", text: `⚠️ Lỗi: ${e?.message || e}` }]);
    } finally {
      setBusy(false);
    }
  }

  function clearChat() {
    setMessages([]);
  }

  function download(url) {
    if (!url) return;
    const a = document.createElement("a");
    a.href = url; a.download = "sd-image.png"; a.click();
  }

  return (
    <div className="chat">
      <div className="header">
        <div className="hstack">
          <strong>Chat vẽ tranh</strong>
          <span className="badge">Stable Diffusion</span>
        </div>
        <div className="hstack">
          <Button variant="outline" onClick={clearChat}>Xoá trò chuyện</Button>
        </div>
      </div>

      <div className="chat-list">
        {messages.length === 0 && (
          <div className="card pad" style={{ textAlign: "center", borderStyle: "dashed" }}>
            <div style={{ fontSize: 36, marginBottom: 6 }}>🎨</div>
            <div className="vstack">
              <strong>Mô tả bức tranh bạn muốn thấy</strong>
              <small className="muted">Ví dụ: “A watercolor Shiba astronaut floating in a teacup galaxy”</small>
            </div>
          </div>
        )}

        {messages.map((m) => (
          <div key={m.id} className={`bubble ${m.role === "user" ? "user" : "ai"}`}>
            {m.text && <div>{m.text}</div>}
            {m.imageUrl && (
              <div className="vstack" style={{ gap: 8 }}>
                <img src={m.imageUrl} alt="result" />
                <div className="hstack">
                  <Button variant="outline" onClick={() => download(m.imageUrl)}>Tải ảnh</Button>
                  {m.meta?.seed && <small className="muted">seed: {m.meta.seed}</small>}
                </div>
              </div>
            )}
          </div>
        ))}
        <div ref={bottomRef} />
      </div>

      <div className="hstack" style={{ marginTop: 10 }}>
        <Textarea
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder='Mô tả ảnh… (ví dụ: "a cozy cat café in neon cyberpunk, sdxl")'
        />
        <Button onClick={onSend} disabled={busy || !input.trim()}>
          {busy ? "Đang vẽ…" : "Gửi"}
        </Button>
      </div>
    </div>
  );
}
