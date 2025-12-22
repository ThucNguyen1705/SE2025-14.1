import React, { useEffect, useState } from "react";
import Input from "./ui/Input.jsx";
import Slider from "./ui/Slider.jsx";

const SAMPLERS = ["Euler a", "DPM++ 2M", "DPM++ SDE Karras", "Heun", "LCM"];
const ASPECT_RATIOS = [
  { label: "1:1 (vuông)", value: "1024x1024" },
  { label: "16:9 (ngang)", value: "1344x768" },
  { label: "3:2 (ngang)", value: "1216x832" },
  { label: "4:3 (ngang)", value: "1152x896" },
];

const DEFAULT_OPTS = {
  count: 1,
  sampler: "DPM++ 2M",
  steps: 25,
  guidance: 6.5,
  seed: null,
  aspectRatio: "1024x1024",
};

export default function ControlsPanel() {
  const [opts, setOpts] = useState(() =>
    JSON.parse(
      localStorage.getItem("sd.options") ||
      JSON.stringify(DEFAULT_OPTS)
    )
  );

  useEffect(() => {
    localStorage.setItem("sd.options", JSON.stringify(opts));
    window.dispatchEvent(new Event("opts:update"));
  }, [opts]);

  return (
    <div className="vstack">
      <strong>Tuỳ chọn</strong>

      <div className="grid" style={{ gridTemplateColumns: "1fr 1fr" }}>
        <div className="vstack">
          <label>Số lượng ảnh</label>
          <select
            value={opts.count}
            onChange={(e) =>
              setOpts({ ...opts, count: Number(e.target.value) })
            }
          >
            <option value="1">1 ảnh</option>
            <option value="2">2 ảnh</option>
            <option value="3">3 ảnh</option>
            <option value="4">4 ảnh</option>
          </select>
        </div>

        <div className="vstack">
          <label>Sampler</label>
          <select
            value={opts.sampler}
            onChange={(e) =>
              setOpts({ ...opts, sampler: e.target.value })
            }
          >
            {SAMPLERS.map((s) => (
              <option key={s} value={s}>
                {s}
              </option>
            ))}
          </select>
        </div>
      </div>

      <div className="grid" style={{ gridTemplateColumns: "1fr 1fr" }}>
        <div>
          <label>Bước (steps): {opts.steps}</label>
          <Slider
            min={4}
            max={75}
            step={1}
            value={opts.steps}
            onChange={(v) =>
              setOpts({ ...opts, steps: v })
            }
          />
        </div>

        <div>
          <label>Guidance (CFG): {opts.guidance}</label>
          <Slider
            min={1}
            max={15}
            step={0.5}
            value={opts.guidance}
            onChange={(v) =>
              setOpts({ ...opts, guidance: v })
            }
          />
        </div>
      </div>

      <div className="grid" style={{ gridTemplateColumns: "1fr 1fr", gap: "1rem" }}>
        <div className="vstack" style={{ flex: 1 }}>
          <label>Tỉ lệ ảnh</label>
          <select
            value={opts.aspectRatio}
            onChange={(e) =>
              setOpts({ ...opts, aspectRatio: e.target.value })
            }
          >
            {ASPECT_RATIOS.map((ar) => (
              <option key={ar.value} value={ar.value}>
                {ar.label}
              </option>
            ))}
          </select>
        </div>

        <div className="vstack" style={{ flex: 1 }}>
          <label>Seed (tuỳ chọn)</label>
          <Input
            placeholder="random"
            value={opts.seed ?? ""}
            onChange={(e) =>
              setOpts({
                ...opts,
                seed: e.target.value ? Number(e.target.value) : null,
              })
            }
          />
        </div>
      </div>
    </div>
  );
}
