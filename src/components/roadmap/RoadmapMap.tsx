import { ModuleNode } from "./ModuleNode";
import {
  NODE_WIDTH,
  NODE_HEIGHT,
  VIEWBOX_WIDTH,
  STAGE_HEIGHT,
  computeLayout,
  getSequentialEdges,
  getStartHereModuleId,
} from "@/lib/roadmap-layout";
import type { ModuleWithProgress } from "@/lib/queries/modules";

const STAGE_NAMES = [
  "Foundations",
  "Markets & Instruments",
  "Quantitative Core",
  "Trading Systems & Execution",
  "Data & Machine Learning",
  "Desk Reality",
  "Career & Edge",
];

export function RoadmapMap({ modules }: { modules: ModuleWithProgress[] }) {
  const positions = computeLayout(modules);
  const positionById = new Map(positions.map((p) => [p.id, p]));
  const edges = getSequentialEdges(modules);
  const startHereId = getStartHereModuleId(
    modules,
    (id) => modules.find((m) => m.id === id)?.isComplete ?? false
  );

  const stages = Array.from(new Set(modules.map((m) => m.stage))).sort(
    (a, b) => a - b
  );
  const height = stages.length * STAGE_HEIGHT + NODE_HEIGHT + 20;

  return (
    <div className="overflow-x-auto border border-border bg-surface p-4">
      <svg
        viewBox={`0 0 ${VIEWBOX_WIDTH} ${height}`}
        className="w-full min-w-[900px]"
      >
        {stages.map((stage, i) => (
          <text
            key={stage}
            x={16}
            y={i * STAGE_HEIGHT + 20}
            className="fill-muted font-mono text-[11px] uppercase tracking-wide"
          >
            Stage {stage} · {STAGE_NAMES[stage - 1]}
          </text>
        ))}
        {edges.map(([fromId, toId]) => {
          const from = positionById.get(fromId);
          const to = positionById.get(toId);
          if (!from || !to) return null;
          const fromX = from.x + NODE_WIDTH / 2;
          const fromY = from.y + NODE_HEIGHT;
          const toX = to.x + NODE_WIDTH / 2;
          const toY = to.y;
          const midY = (fromY + toY) / 2;
          return (
            <path
              key={`${fromId}-${toId}`}
              d={`M ${fromX} ${fromY} C ${fromX} ${midY}, ${toX} ${midY}, ${toX} ${toY}`}
              className="stroke-border"
              strokeWidth={1.5}
              fill="none"
            />
          );
        })}
        {modules.map((m) => {
          const pos = positionById.get(m.id);
          if (!pos) return null;
          return (
            <ModuleNode
              key={m.id}
              module={m}
              x={pos.x}
              y={pos.y}
              isStartHere={m.id === startHereId}
            />
          );
        })}
      </svg>
    </div>
  );
}
