import { marked } from "marked";
import { ReactNode, useState } from "react";

export function Section({ title, takeaway, children }: { title: string; takeaway?: ReactNode; children: ReactNode }) {
  return (
    <section className="card">
      <h2>{title}</h2>
      {takeaway && <p className="takeaway">{takeaway}</p>}
      {children}
    </section>
  );
}

export function PageHead({ title, lede }: { title: string; lede: ReactNode }) {
  return (
    <header className="page-head">
      <h1>{title}</h1>
      <p className="lede">{lede}</p>
    </header>
  );
}

export function Stat({ value, label, sub, color }: { value: ReactNode; label: string; sub?: ReactNode; color?: string }) {
  return (
    <div className="stat" style={color ? { borderTopColor: color } : undefined}>
      <div className="stat-value">{value}</div>
      <div className="stat-label">{label}</div>
      {sub && <div className="stat-sub">{sub}</div>}
    </div>
  );
}

export function Stats({ children }: { children: ReactNode }) {
  return <div className="stats">{children}</div>;
}

export function More({ label = "Read more", children }: { label?: string; children: ReactNode }) {
  const [open, setOpen] = useState(false);
  return (
    <div className="more">
      <button className="link-btn" onClick={() => setOpen(!open)} aria-expanded={open}>
        {open ? "▾" : "▸"} {label}
      </button>
      {open && <div className="more-body">{children}</div>}
    </div>
  );
}

export function Md({ text }: { text: string }) {
  // Content is the project's own markdown (prompt log, specs), rendered as-is.
  return <div className="md" dangerouslySetInnerHTML={{ __html: marked.parse(text, { async: false }) as string }} />;
}

export function Chip({ color, children }: { color: string; children: ReactNode }) {
  return <span className="chip" style={{ background: color + "22", color, borderColor: color + "66" }}>{children}</span>;
}

export function Loading() {
  return <p className="muted">Loading data…</p>;
}

export function Code({ children }: { children: string }) {
  return <pre className="code"><code>{children}</code></pre>;
}

export function Toggle<T extends string>({ options, value, onChange }: {
  options: { value: T; label: string }[]; value: T; onChange: (v: T) => void;
}) {
  return (
    <div className="toggle" role="tablist">
      {options.map((o) => (
        <button key={o.value} role="tab" aria-selected={o.value === value}
          className={o.value === value ? "on" : ""} onClick={() => onChange(o.value)}>
          {o.label}
        </button>
      ))}
    </div>
  );
}
