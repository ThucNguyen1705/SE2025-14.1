import React from "react";

export default function Switch({ checked, onChange }) {
  return (
    <button
      onClick={() => onChange(!checked)}
      aria-pressed={checked}
      className="btn outline"
      style={{
        width: 48, height: 28, padding: 0, position: "relative",
        background: checked ? "var(--primary)" : "transparent", color: "white"
      }}
    >
      <span
        style={{
          position: "absolute", top: 3, left: checked ? 26 : 3,
          width: 22, height: 22, background: "white", borderRadius: 999
        }}
      />
    </button>
  );
}
