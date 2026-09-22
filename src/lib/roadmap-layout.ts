// Coordinates are a formula driven by (stage, order_in_stage), not 29
// hand-placed literals, and not a graph-layout library — the curriculum
// structure is fixed and known at build time, so this is enough.

export interface LayoutModule {
  id: number;
  stage: number;
  order_in_stage: number;
}

export interface NodePosition {
  id: number;
  x: number;
  y: number;
}

export const NODE_WIDTH = 170;
export const NODE_HEIGHT = 64;
export const STAGE_HEIGHT = 190;
export const STAGE_LABEL_HEIGHT = 40;
export const NODE_GAP_X = 36;
export const VIEWBOX_WIDTH = 1200;

export function computeLayout(modules: LayoutModule[]): NodePosition[] {
  const positions: NodePosition[] = [];
  const stages = Array.from(new Set(modules.map((m) => m.stage))).sort(
    (a, b) => a - b
  );

  stages.forEach((stage, stageIndex) => {
    const modulesInStage = modules
      .filter((m) => m.stage === stage)
      .sort((a, b) => a.order_in_stage - b.order_in_stage);

    const rowWidth =
      modulesInStage.length * NODE_WIDTH +
      (modulesInStage.length - 1) * NODE_GAP_X;
    const xStart = (VIEWBOX_WIDTH - rowWidth) / 2;

    modulesInStage.forEach((m, i) => {
      positions.push({
        id: m.id,
        x: xStart + i * (NODE_WIDTH + NODE_GAP_X),
        y: stageIndex * STAGE_HEIGHT + STAGE_LABEL_HEIGHT,
      });
    });
  });

  return positions;
}

function sortByCurriculumOrder(modules: LayoutModule[]): LayoutModule[] {
  return modules
    .slice()
    .sort((a, b) => a.stage - b.stage || a.order_in_stage - b.order_in_stage);
}

export function getSequentialEdges(
  modules: LayoutModule[]
): [number, number][] {
  const sorted = sortByCurriculumOrder(modules);
  const edges: [number, number][] = [];
  for (let i = 0; i < sorted.length - 1; i++) {
    edges.push([sorted[i].id, sorted[i + 1].id]);
  }
  return edges;
}

export function getStartHereModuleId(
  modules: LayoutModule[],
  isModuleComplete: (moduleId: number) => boolean
): number | null {
  const sorted = sortByCurriculumOrder(modules);
  const firstIncomplete = sorted.find((m) => !isModuleComplete(m.id));
  return firstIncomplete?.id ?? null;
}
