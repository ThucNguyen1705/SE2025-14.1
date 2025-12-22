import React, { useEffect, useState } from "react";

export default function HistoryPanel() {
  const [items, setItems] = useState(() => JSON.parse(localStorage.getItem("sd.history") || "[]"));

  useEffect(() => {
    const update = () => setItems(JSON.parse(localStorage.getItem("sd.history") || "[]"));
    window.addEventListener("history:update", update);
    return () => window.removeEventListener("history:update", update);
  }, []);

  return (
    <div className="vstack">
      <strong>Lịch sử</strong>
      {items.length === 0 ? (
        <small className="muted">Chưa có ảnh nào. Hãy gửi prompt đầu tiên!</small>
      ) : (
        <div className="thumb-grid">
          {items.slice(0, 9).map((it) => (
            <button key={it.id} className="thumb">
              <img src={it.url} alt="thumb" />
            </button>
          ))}
        </div>
      )}
    </div>
  );
}