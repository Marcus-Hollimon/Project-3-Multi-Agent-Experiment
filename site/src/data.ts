import { useEffect, useState } from "react";

// Every number on the site comes from these files, written by harness/build_site_data.py.
export type Range = { mean: number; min: number; max: number; values: number[] } | null;
export type SystemSummary = { runs: string[]; n: number } & Record<string, Range | string[] | number>;
export type Results = {
  benchmarks: Record<string, Record<string, SystemSummary>>;
  official: string[];
  metrics: { key: string; label: string }[];
  featured: Finding | null & Record<string, unknown>;
};
export type Usage = { cost_usd: number; input_tokens: number; output_tokens: number;
  cache_read_input_tokens: number; cache_creation_input_tokens: number; agents: number; wall_seconds: number; compactions: number };
export type Run = {
  id: string; system: string; benchmark: string; official: boolean; started: string; git_commit: string;
  note: string; status: string; truncated: boolean; wall_seconds: number;
  metrics: Record<string, number | null | string[] | Record<string, unknown>> | null;
  claims: Record<string, number | null | string> | null;
  usage: { total: Usage; by_stage: Record<string, Usage>; by_role: Record<string, Usage> };
  url: string;
};
export type Finding = {
  run: string; system: string; benchmark: string; official: boolean; id: string; state: string;
  file: string; function: string; line: number | null; skeptic: string | null; buggy: string | null;
  original: string | null; fails_on_bugs: string[] | null; verdict: string; bug_id: string | null;
  reason: string | null; possible_preexisting: boolean | null; description: string; bug_class: string | null;
  hunter: string | null; trigger_input: string | null; expected: string | null; actual: string | null;
  contract_citation: string | null; pipeline_reason: string | null; rounds: number; test_code: string | null;
};
export type Entry = { n: number; date: string; phase: string; prompt: string; decisions: string; did: string; response: string };
export type Decision = { id: string; date: string; who: string; student: boolean; decision: string; options: string; reason: string };

const cache: Record<string, Promise<unknown>> = {};
export function load<T>(name: string): Promise<T> {
  cache[name] ??= fetch(`${import.meta.env.BASE_URL}data/${name}.json`).then((r) => {
    if (!r.ok) throw new Error(`${name}.json: ${r.status}`);
    return r.json();
  });
  return cache[name] as Promise<T>;
}

export function useData<T>(name: string): T | null {
  const [data, setData] = useState<T | null>(null);
  useEffect(() => {
    let live = true;
    load<T>(name).then((d) => live && setData(d)).catch((e) => console.error(e));
    return () => { live = false; };
  }, [name]);
  return data;
}

export const range = (s: SystemSummary | undefined, key: string): Range => (s ? (s[key] as Range) : null);

// ---------------------------------------------------------------------- shared visual language
export const SYSTEMS: Record<string, { label: string; short: string; color: string }> = {
  "multi-v2": { label: "Multi-agent team", short: "Team", color: "#4f7cff" },
  "single-v2": { label: "Single agent", short: "Single", color: "#f08c2e" },
  "multi-v2-no-skeptic": { label: "Team without skeptic", short: "No skeptic", color: "#9b6bff" },
  "multi-v2-generalist": { label: "Team with generalist hunters", short: "Generalist", color: "#22a699" },
  "multi-v3": { label: "Team v3 (iteration 2)", short: "Team v3", color: "#1f9d55" },
  "multi-v2-no-prover": { label: "No prover (ordinary AI reviewer)", short: "No prover", color: "#e0525a" },
  "multi-v1": { label: "Team, prompts v1", short: "Team v1", color: "#8aa4ff" },
  "single-v1": { label: "Single agent, prompt v1", short: "Single v1", color: "#f5b678" },
};
export const SYSTEM_ORDER = ["multi-v2", "multi-v3", "single-v2", "multi-v2-no-skeptic", "multi-v2-generalist", "multi-v2-no-prover", "multi-v1", "single-v1"];
export const sysLabel = (s: string) => SYSTEMS[s]?.label ?? s;
export const sysColor = (s: string) => SYSTEMS[s]?.color ?? "#888";

export const ROLES: Record<string, { label: string; icon: string; color: string; kind: "agent" | "code" }> = {
  cartographer: { label: "Cartographer", icon: "🗺️", color: "#3aa0d8", kind: "agent" },
  hunter: { label: "Hunters", icon: "🔎", color: "#f2a93b", kind: "agent" },
  triager: { label: "Triager", icon: "🧹", color: "#a77bd9", kind: "agent" },
  prover: { label: "Prover", icon: "🧪", color: "#2fb37a", kind: "agent" },
  check: { label: "Code pre-check", icon: "⚙️", color: "#7d8796", kind: "code" },
  skeptic: { label: "Skeptic", icon: "🧐", color: "#e0525a", kind: "agent" },
  reporter: { label: "Reporter", icon: "📄", color: "#7d8796", kind: "code" },
  grader: { label: "Grader", icon: "⚖️", color: "#4a5568", kind: "code" },
  single: { label: "Single agent", icon: "🧍", color: "#f08c2e", kind: "agent" },
};
export const STAGE_ROLE: Record<string, string> = { map: "cartographer", hunt: "hunter", triage: "triager",
  prove: "prover", check: "skeptic", single: "single" };

export const VERDICT_COLOR: Record<string, string> = {
  TRUE_POSITIVE: "#2fb37a", TRUE_POSITIVE_MULTI: "#2fb37a", FALSE_POSITIVE: "#e0525a",
  INVALID_PROOF: "#f2a93b", UNATTRIBUTED: "#a77bd9", NOT_TESTED: "#8b95a5", CONTROL_ALARM: "#e0525a",
};

export const fmt = (v: number | null | undefined, digits = 2) =>
  v === null || v === undefined ? "—" : Number.isInteger(v) ? String(v) : v.toFixed(digits);
export const usd = (v: number | null | undefined) => (v === null || v === undefined ? "—" : `$${v.toFixed(2)}`);
export const pct = (v: number | null | undefined) => (v === null || v === undefined ? "—" : `${Math.round(v * 100)}%`);
export const benchLabel = (b: string) =>
  b.includes("hist") ? "Tier 3 · real historical bugs" : b.endsWith("s20261202") ? "Tier 1, fresh seed · iteration 2"
    : b.includes("t1") ? "Tier 1 · injected bugs"
    : b.endsWith("-control") ? "Clean control · no bugs" : "Dev fixture";
