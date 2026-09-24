"use client";

import { useState } from "react";
import { addCell, deleteCell, saveCell } from "@/lib/actions/projects";

const PYODIDE_URL = "https://cdn.jsdelivr.net/pyodide/v0.29.5/full/";

type Pyodide = {
  runPythonAsync: (code: string) => Promise<unknown>;
  loadPackagesFromImports: (code: string) => Promise<void>;
  setStdout: (opts: { batched: (s: string) => void }) => void;
  setStderr: (opts: { batched: (s: string) => void }) => void;
};

declare global {
  interface Window {
    loadPyodide?: (opts: { indexURL: string }) => Promise<Pyodide>;
  }
}

// One interpreter per page load, shared by every cell (like a Jupyter kernel).
let pyodidePromise: Promise<Pyodide> | null = null;
function getPyodide(): Promise<Pyodide> {
  pyodidePromise ??= new Promise<void>((resolve, reject) => {
    const script = document.createElement("script");
    script.src = `${PYODIDE_URL}pyodide.js`;
    script.onload = () => resolve();
    script.onerror = () => reject(new Error("Could not load Pyodide from the CDN."));
    document.head.appendChild(script);
  })
    .then(() => window.loadPyodide!({ indexURL: PYODIDE_URL }))
    .then(async (py) => {
      await py.runPythonAsync("import os; os.environ['MPLBACKEND'] = 'AGG'");
      return py;
    })
    .catch((err) => {
      pyodidePromise = null;
      throw err;
    });
  return pyodidePromise;
}

// Open matplotlib figures come back as data-URL lines inside the output text,
// so plots persist in last_output like everything else.
const COLLECT_FIGURES = `
import sys
_figs = []
if "matplotlib.pyplot" in sys.modules:
    import io, base64
    import matplotlib.pyplot as _plt
    for _n in _plt.get_fignums():
        _buf = io.BytesIO()
        _plt.figure(_n).savefig(_buf, format="png", bbox_inches="tight")
        _figs.append("data:image/png;base64," + base64.b64encode(_buf.getvalue()).decode())
    _plt.close("all")
"\\n".join(_figs)
`;

async function runPython(code: string): Promise<string> {
  const py = await getPyodide();
  const out: string[] = [];
  py.setStdout({ batched: (s) => out.push(s) });
  py.setStderr({ batched: (s) => out.push(s) });
  try {
    await py.loadPackagesFromImports(code);
    const result = await py.runPythonAsync(code);
    if (result !== undefined && result !== null) out.push(String(result));
  } catch (err) {
    out.push(err instanceof Error ? err.message : String(err));
  }
  const figs = String(await py.runPythonAsync(COLLECT_FIGURES));
  if (figs) out.push(figs);
  return out.join("\n");
}

interface Cell {
  id: number;
  code: string;
  output: string | null;
  running?: boolean;
}

function Output({ text }: { text: string }) {
  return (
    <div className="border-t border-border px-3 py-2">
      {text.split("\n").map((line, i) =>
        line.startsWith("data:image/png;base64,") ? (
          // eslint-disable-next-line @next/next/no-img-element
          <img key={i} src={line} alt="Plot output" className="my-2 max-w-full bg-white" />
        ) : (
          <pre key={i} className="whitespace-pre-wrap break-words font-mono text-xs text-muted">
            {line}
          </pre>
        )
      )}
    </div>
  );
}

export function Notebook({
  projectId,
  initialCells,
}: {
  projectId: number;
  initialCells: { id: number; code: string; last_output: string | null }[];
}) {
  const [cells, setCells] = useState<Cell[]>(
    initialCells.map((c) => ({ id: c.id, code: c.code, output: c.last_output }))
  );
  const [status, setStatus] = useState<string | null>(null);

  const update = (id: number, patch: Partial<Cell>) =>
    setCells((cs) => cs.map((c) => (c.id === id ? { ...c, ...patch } : c)));

  const run = async (cell: Cell) => {
    update(cell.id, { running: true });
    if (!pyodidePromise) setStatus("Loading Python (first run takes ~10s)…");
    try {
      const output = await runPython(cell.code);
      update(cell.id, { output, running: false });
      setStatus(null);
      await saveCell(cell.id, cell.code, output);
    } catch (err) {
      update(cell.id, { running: false });
      setStatus(err instanceof Error ? err.message : String(err));
    }
  };

  const runAll = async () => {
    for (const cell of cells) await run(cell);
  };

  const add = async () => {
    const id = await addCell(projectId, cells.length);
    setCells((cs) => [...cs, { id, code: "", output: null }]);
  };

  const remove = async (id: number) => {
    setCells((cs) => cs.filter((c) => c.id !== id));
    await deleteCell(id);
  };

  return (
    <section>
      <div className="flex items-center justify-between">
        <h2 className="font-mono text-xs uppercase tracking-widest text-accent">Notebook</h2>
        <div className="flex gap-2">
          <button type="button" onClick={runAll} className="border border-border px-3 py-1 font-mono text-xs text-muted transition hover:border-accent hover:text-accent">
            Run all
          </button>
          <button type="button" onClick={add} className="border border-border px-3 py-1 font-mono text-xs text-muted transition hover:border-accent hover:text-accent">
            + Cell
          </button>
        </div>
      </div>
      <p className="mt-1 text-xs text-muted">
        Python in your browser (numpy, pandas, scipy, matplotlib). Shift+Enter runs a cell. Code saves on run and on blur.
      </p>
      {status && <p className="mt-2 font-mono text-xs text-accent">{status}</p>}
      <div className="mt-4 space-y-4">
        {cells.map((cell, i) => (
          <div key={cell.id} className="border border-border bg-surface">
            <div className="flex items-center justify-between border-b border-border px-3 py-1.5">
              <span className="font-mono text-xs text-muted">[{cell.running ? "*" : i + 1}]</span>
              <div className="flex gap-3">
                <button type="button" disabled={cell.running} onClick={() => run(cell)} className="font-mono text-xs text-accent hover:underline disabled:opacity-50">
                  Run
                </button>
                <button type="button" onClick={() => remove(cell.id)} className="font-mono text-xs text-muted hover:text-danger">
                  Delete
                </button>
              </div>
            </div>
            <textarea
              aria-label={`Cell ${i + 1} code`}
              value={cell.code}
              spellCheck={false}
              rows={Math.max(3, cell.code.split("\n").length)}
              onChange={(e) => update(cell.id, { code: e.target.value })}
              onBlur={() => saveCell(cell.id, cell.code, cell.output)}
              onKeyDown={(e) => {
                if (e.key === "Enter" && e.shiftKey) {
                  e.preventDefault();
                  run(cell);
                } else if (e.key === "Tab" && !e.shiftKey) {
                  e.preventDefault();
                  const el = e.currentTarget;
                  const { selectionStart: s, selectionEnd: end } = el;
                  const code = cell.code.slice(0, s) + "    " + cell.code.slice(end);
                  update(cell.id, { code });
                  requestAnimationFrame(() => el.setSelectionRange(s + 4, s + 4));
                }
              }}
              className="block w-full resize-y bg-transparent px-3 py-2 font-mono text-sm text-foreground outline-none"
            />
            {cell.output && <Output text={cell.output} />}
          </div>
        ))}
      </div>
    </section>
  );
}
