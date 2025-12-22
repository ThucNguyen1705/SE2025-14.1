import React from "react";

export default function Button({ variant = "primary", className = "", ...rest }) {
  const base = "btn";
  const by = {
    primary: "btn primary",
    ghost: "btn ghost",
    outline: "btn outline"
  }[variant] || base;
  return <button className={`${by} ${className}`} {...rest} />;
}
