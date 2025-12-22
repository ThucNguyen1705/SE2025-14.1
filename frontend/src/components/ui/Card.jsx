import React from "react";

export default function Card({ className = "", ...rest }) {
  return <div className={`card ${className}`} {...rest} />;
}
