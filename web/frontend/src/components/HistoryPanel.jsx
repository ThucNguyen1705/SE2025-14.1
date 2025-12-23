import React, { useEffect, useState } from "react";
import localforage from "localforage";
import Button from "./ui/Button.jsx";

export default function HistoryPanel() {
  const [items, setItems] = useState([]);
  const [previewUrl, setPreviewUrl] = useState(null);

  // Hàm load dữ liệu tách riêng để tái sử dụng
  const loadHistory = async () => {
    try {
      const history = await localforage.getItem("sd.history");
      setItems(history || []);
    } catch (err) {
      console.error("Lỗi tải lịch sử:", err);
    }
  };

  useEffect(() => {
    // 1. Load lần đầu khi mở web
    loadHistory();

    // 2. Lắng nghe sự kiện update từ ChatWindow
    const handleUpdate = () => loadHistory();
    window.addEventListener("history:update", handleUpdate);
    
    return () => window.removeEventListener("history:update", handleUpdate);
  }, []);

  const deleteHistoryItem = async (id) => {
    try {
      const history = (await localforage.getItem("sd.history")) || [];
      const next = history.filter((h) => h.id !== id);
      await localforage.setItem("sd.history", next);
      setItems(next);
      window.dispatchEvent(new Event("history:update"));
    } catch (err) {
      console.error("Lỗi xoá ảnh lịch sử:", err);
    }
  };

  const openPreview = (url) => {
    if (!url) return;
    setPreviewUrl(url);
  };

  return (
    <div className="vstack">
      <strong>Lịch sử</strong>
      {items.length === 0 ? (
        <small className="muted">Chưa có ảnh nào. Hãy gửi prompt đầu tiên!</small>
      ) : (
        <div className="history-scroll">
          <div className="thumb-grid">
            {items.map((it) => (
              <div key={it.id} className="thumb-item">
                <button
                  type="button"
                  className="thumb"
                  title={it.prompt || "Xem ảnh"}
                  aria-label="Xem ảnh lịch sử"
                  onClick={() => openPreview(it.url)}
                >
                  <img src={it.url} alt={it.prompt || "thumb"} />
                </button>
                <Button
                  type="button"
                  variant="outline"
                  className="thumb-delete"
                  aria-label="Xoá ảnh khỏi lịch sử"
                  title="Xoá"
                  onClick={(e) => {
                    e.preventDefault();
                    e.stopPropagation();
                    deleteHistoryItem(it.id);
                  }}
                >
                  ×
                </Button>
              </div>
            ))}
          </div>
        </div>
      )}

      {previewUrl && (
        <div
          className="img-preview-overlay"
          onClick={() => setPreviewUrl(null)}
          role="dialog"
          aria-modal="true"
        >
          <div className="img-preview-card" onClick={(e) => e.stopPropagation()}>
            <img className="img-preview" src={previewUrl} alt="preview" />
            <div className="hstack" style={{ justifyContent: "flex-end" }}>
              <Button variant="outline" onClick={() => setPreviewUrl(null)}>
                Đóng
              </Button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}