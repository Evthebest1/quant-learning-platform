"use client";

import { useState, useSyncExternalStore, type ReactNode } from "react";

const DESKTOP_QUERY = "(min-width: 768px)";

function subscribe(callback: () => void) {
  const mql = window.matchMedia(DESKTOP_QUERY);
  mql.addEventListener("change", callback);
  return () => mql.removeEventListener("change", callback);
}

function getSnapshot() {
  return window.matchMedia(DESKTOP_QUERY).matches;
}

function getServerSnapshot() {
  return false; // SSR/first paint default: mobile → List view
}

export function ViewToggle({ map, list }: { map: ReactNode; list: ReactNode }) {
  // Reads the media query via useSyncExternalStore rather than
  // useState+useEffect — this is the React-recommended way to derive UI
  // state from an external browser API without a setState-in-effect
  // cascade, and it doubles as the roadmap's mobile fallback.
  const isDesktop = useSyncExternalStore(subscribe, getSnapshot, getServerSnapshot);
  const [override, setOverride] = useState<"map" | "list" | null>(null);
  const view = override ?? (isDesktop ? "map" : "list");

  return (
    <div>
      <div className="mb-4 inline-flex border border-border font-mono text-xs">
        <button
          type="button"
          onClick={() => setOverride("map")}
          className={`px-3 py-1.5 ${
            view === "map"
              ? "bg-accent text-accent-foreground"
              : "text-muted hover:text-foreground"
          }`}
        >
          Map
        </button>
        <button
          type="button"
          onClick={() => setOverride("list")}
          className={`px-3 py-1.5 ${
            view === "list"
              ? "bg-accent text-accent-foreground"
              : "text-muted hover:text-foreground"
          }`}
        >
          List
        </button>
      </div>
      {view === "map" ? map : list}
    </div>
  );
}
