import React from "react";
import ChatWindow from "./components/ChatWindow.jsx";
import ControlsPanel from "./components/ControlsPanel.jsx";
import HistoryPanel from "./components/HistoryPanel.jsx";
import Card from "./components/ui/Card.jsx";

export default function App() {
  return (
    <div>
      <header className="container header">
        <div className="hstack">
  <img
    src="/vietnam.jpg"
    alt="Logo"
    style={{ width: 40, height: 28 }}
  />
  <div>
    <h1>SE 2025-14.1</h1>
    <small className="muted">Tranh nghệ thuật phong cảnh Việt Nam</small>
  </div>
</div>
        
      </header>

      <main className="container grid grid-cols-3">
        <Card className="span-2 pad">
          <ChatWindow />
        </Card>
        <div className="vstack side-panel">
          <Card className="pad">
            <ControlsPanel />
          </Card>
          <Card className="pad">
            <HistoryPanel />
          </Card>
        </div>
      </main>

      <footer className="container" style={{ padding: "20px 20px 40px" }}>
        <small className="muted">
          Kết nối backend: sửa <code>API_BASE</code> trong <code>src/lib/api.js</code>.
        </small>
      </footer>
    </div>
  );
}
