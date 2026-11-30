import { useEffect, useState } from "react";
import { useData } from "./data";
import Home from "./pages/Home";
import Problem from "./pages/Problem";
import WhyMulti from "./pages/WhyMulti";
import HowItWorks from "./pages/HowItWorks";
import Benchmark from "./pages/Benchmark";
import Findings from "./pages/Findings";
import Results from "./pages/Results";
import Iterations from "./pages/Iterations";
import Validation from "./pages/Validation";
import Critiques from "./pages/Critiques";
import Conclusions from "./pages/Conclusions";
import Timeline from "./pages/Timeline";
import Tokens from "./pages/Tokens";

const PAGES = [
  { path: "", label: "Home", el: Home },
  { path: "problem", label: "The Problem", el: Problem },
  { path: "why", label: "Why Multi-Agent", el: WhyMulti },
  { path: "how", label: "How It Works", el: HowItWorks },
  { path: "benchmark", label: "Benchmark", el: Benchmark },
  { path: "findings", label: "Findings", el: Findings },
  { path: "results", label: "Results", el: Results },
  { path: "iterations", label: "Iterations", el: Iterations },
  { path: "validation", label: "Validation", el: Validation },
  { path: "critiques", label: "Critiques", el: Critiques },
  { path: "conclusions", label: "Conclusions", el: Conclusions },
  { path: "timeline", label: "Timeline", el: Timeline },
  { path: "tokens", label: "Tokens", el: Tokens },
];

function useRoute() {
  const get = () => window.location.hash.replace(/^#\/?/, "").split("?")[0];
  const [route, setRoute] = useState(get);
  useEffect(() => {
    const on = () => { setRoute(get()); window.scrollTo(0, 0); };
    window.addEventListener("hashchange", on);
    return () => window.removeEventListener("hashchange", on);
  }, []);
  return route;
}

export default function App() {
  const route = useRoute();
  const [menu, setMenu] = useState(false);
  const meta = useData<{ built_at: string; git_commit: string; repo: string }>("meta");
  const page = PAGES.find((p) => p.path === route) ?? PAGES[0];
  const Page = page.el;
  return (
    <div className="app">
      <nav className="nav">
        <a className="brand" href="#/">🐞 Proof-Backed Bug Hunt</a>
        <button className="menu-btn" onClick={() => setMenu(!menu)} aria-label="Menu" aria-expanded={menu}>☰</button>
        <ul className={menu ? "open" : ""}>
          {PAGES.map((p) => (
            <li key={p.path}>
              <a href={`#/${p.path}`} className={p === page ? "active" : ""} onClick={() => setMenu(false)}>{p.label}</a>
            </li>
          ))}
        </ul>
      </nav>
      <main className="main"><Page /></main>
      <footer className="footer">
        Project 3 · multi-agent pipeline · Marcus Hollimon. Every number is generated from the committed run data by{" "}
        <code>harness/build_site_data.py</code>.
        {meta && <> Built {meta.built_at} from commit{" "}
          <a href={`${meta.repo}/commit/${meta.git_commit}`}>{meta.git_commit.slice(0, 7)}</a> ·{" "}
          <a href={meta.repo}>Repository</a></>}
      </footer>
    </div>
  );
}
