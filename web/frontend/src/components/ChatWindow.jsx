import React, { useEffect, useRef, useState } from "react";
import { enhancePrompt, generateImage } from "../lib/api.js";
import Textarea from "./ui/Textarea.jsx";
import Button from "./ui/Button.jsx";
import localforage from "localforage"; // <--- Import thư viện

const DEFAULT_OPTS = {
  model: "sdxl",
  count: 1,
  sampler: "DPM++ 2M",
  steps: 25,
  guidance: 6.5,
  seed: null,
  size: "1024x1024",
  negative: "blurry, low quality, watermark, text, jpeg artifacts",
  enhancePrompt: true
};

export default function ChatWindow() {
  // Khởi tạo rỗng, dữ liệu sẽ được nạp sau bởi useEffect
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [busy, setBusy] = useState(false);
  const [isReady, setIsReady] = useState(false); // <--- Cờ quan trọng: Đánh dấu đã load xong DB
  const [previewUrl, setPreviewUrl] = useState(null);
  const bottomRef = useRef(null);

  // Opts nhỏ nên để localStorage cũng được, nhưng chuyển sang localforage luôn cho đồng bộ cũng tốt. 
  // Ở đây tôi giữ localStorage cho Opts để code đỡ rối, tập trung vào Messages/History (cái gây nặng).
  const [opts, setOpts] = useState(() => {
    const raw = JSON.parse(localStorage.getItem("sd.options") || "null") || {};
    return {
      ...DEFAULT_OPTS,
      ...raw,
      // backward-compat: ControlsPanel used aspectRatio
      size: raw.size || raw.aspectRatio || DEFAULT_OPTS.size,
      count: raw.count ?? DEFAULT_OPTS.count,
    };
  });

  // --- 1. LOAD DATA KHI KHỞI ĐỘNG ---
  useEffect(() => {
    const loadData = async () => {
      try {
        const savedMsgs = await localforage.getItem("sd.messages");
        if (savedMsgs) setMessages(savedMsgs);
      } catch (e) {
        console.error("Lỗi tải tin nhắn:", e);
      } finally {
        setIsReady(true); // Cho phép lưu dữ liệu từ lúc này
      }
    };
    loadData();
  }, []);

  // --- 2. TỰ ĐỘNG LƯU KHI CÓ TIN NHẮN MỚI ---
  useEffect(() => {
    if (isReady) { // Chỉ lưu khi đã load xong (tránh ghi đè mảng rỗng lên dữ liệu cũ)
      localforage.setItem("sd.messages", messages).catch(err => console.error("Lỗi lưu chat:", err));
    }
  }, [messages, isReady]);

  // Cuộn xuống dưới cùng khi có tin nhắn mới
  useEffect(() => {
    if (isReady) {
      bottomRef.current?.scrollIntoView({ behavior: "smooth" });
    }
  }, [messages, isReady]);

  // Sync Options (Giữ nguyên localStorage cho cái này vì nó nhẹ)
  useEffect(() => {
    const handler = () => {
      const raw = JSON.parse(localStorage.getItem("sd.options") || "null") || {};
      setOpts({
        ...DEFAULT_OPTS,
        ...raw,
        size: raw.size || raw.aspectRatio || DEFAULT_OPTS.size,
        count: raw.count ?? DEFAULT_OPTS.count,
      });
    };
    window.addEventListener("opts:update", handler);
    return () => window.removeEventListener("opts:update", handler);
  }, []);


  // --- 3. HÀM GỬI TIN NHẮN (Đã sửa logic lưu History) ---
  async function onSend() {
    if (!input.trim() || busy) return;
    const id = crypto.randomUUID();
    
    // Thêm tin nhắn User
    setMessages((m) => [...m, { id, role: "user", text: input }]);
    setBusy(true);

    try {
      const prompt = opts.enhancePrompt ? await enhancePrompt(input) : input;
      const { images } = await generateImage(prompt, opts);

      // Thêm tin nhắn Bot (kèm ảnh/ảnh)
      if (images.length <= 1) {
        const only = images[0];
        setMessages((m) => [...m, { id: crypto.randomUUID(), role: "assistant", imageUrl: only?.url, meta: only?.meta }]);
      } else {
        setMessages((m) => [
          ...m,
          {
            id: crypto.randomUUID(),
            role: "assistant",
            imageUrls: images.map((it) => it.url),
            metas: images.map((it) => it.meta),
          },
        ]);
      }

      // --- XỬ LÝ LỊCH SỬ (HISTORY) VỚI LOCALFORAGE ---
      try {
        // Lấy lịch sử cũ ra
        const oldHistory = (await localforage.getItem("sd.history")) || [];
        // Thêm cái mới vào đầu (mỗi ảnh 1 item)
        const now = Date.now();
        for (const it of images) {
          oldHistory.unshift({ id: crypto.randomUUID(), prompt: input, url: it.url, createdAt: now, meta: it.meta });
        }
        // Cắt bớt nếu quá dài (ví dụ giữ 50 cái) để app đỡ lag khi load
        const newHistory = oldHistory.slice(0, 50);
        
        // Lưu lại
        await localforage.setItem("sd.history", newHistory);
        
        // Bắn sự kiện để HistoryPanel cập nhật
        window.dispatchEvent(new Event("history:update"));
      } catch (e) {
        console.warn("Lỗi lưu lịch sử:", e);
      }

      setInput("");
    } catch (e) {
      setMessages((m) => [...m, { id: crypto.randomUUID(), role: "assistant", text: `⚠️ Lỗi: ${e?.message || e}` }]);
    } finally {
      setBusy(false);
    }
  }

  function clearChat() {
    setMessages([]); // useEffect sẽ tự động lưu mảng rỗng vào DB
  }

  function download(url) {
    if (!url) return;
    const a = document.createElement("a");
    a.href = url; a.download = `sd-image-${Date.now()}.png`; a.click();
  }

  function openPreview(url) {
    if (!url) return;
    setPreviewUrl(url);
  }

  // Nếu chưa load xong DB thì hiện loading hoặc return null
  if (!isReady) return <div className="p-4 text-center muted">Đang tải dữ liệu...</div>;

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
                <button type="button" className="chat-image" onClick={() => openPreview(m.imageUrl)} title="Xem ảnh">
                  <img src={m.imageUrl} alt="result" />
                </button>
                <div className="hstack">
                  <Button variant="outline" onClick={() => download(m.imageUrl)}>Tải ảnh</Button>
                  {m.meta?.seed && <small className="muted">seed: {m.meta.seed}</small>}
                </div>
              </div>
            )}
            {Array.isArray(m.imageUrls) && m.imageUrls.length > 0 && (
              <div className="vstack" style={{ gap: 8 }}>
                <div
                  className="thumb-grid"
                  style={{
                    gridTemplateColumns:
                      m.imageUrls.length === 4 || m.imageUrls.length === 2
                        ? "repeat(2, 1fr)"
                        : "repeat(3, 1fr)",
                  }}
                >
                  {m.imageUrls.map((url, idx) => (
                    <div key={`${m.id}-${idx}`} className="thumb-item">
                      <button type="button" className="thumb" onClick={() => openPreview(url)} title="Xem ảnh">
                        <img src={url} alt={`result-${idx + 1}`} />
                      </button>
                    </div>
                  ))}
                </div>
                <div className="hstack" style={{ flexWrap: "wrap" }}>
                  {m.imageUrls.map((url, idx) => (
                    <Button key={`${m.id}-dl-${idx}`} variant="outline" onClick={() => download(url)}>
                      Tải {idx + 1}
                    </Button>
                  ))}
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
          onKeyDown={(e) => {
            if(e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                onSend();
            }
          }}
        />
        <Button onClick={onSend} disabled={busy || !input.trim()}>
          {busy ? "Đang vẽ…" : "Gửi"}
        </Button>
      </div>

      {previewUrl && (
        <div className="img-preview-overlay" onClick={() => setPreviewUrl(null)} role="dialog" aria-modal="true">
          <div className="img-preview-card" onClick={(e) => e.stopPropagation()}>
            <img className="img-preview" src={previewUrl} alt="preview" />
            <div className="hstack" style={{ justifyContent: "flex-end" }}>
              <Button variant="outline" onClick={() => setPreviewUrl(null)}>Đóng</Button>
              <Button variant="primary" onClick={() => download(previewUrl)}>Tải ảnh</Button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}