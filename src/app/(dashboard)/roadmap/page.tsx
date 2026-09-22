import { getModulesWithProgress } from "@/lib/queries/modules";
import { getOverallProgress } from "@/lib/queries/progress";
import { RoadmapMap } from "@/components/roadmap/RoadmapMap";
import { RoadmapList } from "@/components/roadmap/RoadmapList";
import { ViewToggle } from "@/components/roadmap/ViewToggle";
import { ProgressBar } from "@/components/roadmap/ProgressBar";

export const dynamic = "force-dynamic";

export default async function RoadmapPage() {
  const [modules, progress] = await Promise.all([
    getModulesWithProgress(),
    getOverallProgress(),
  ]);

  return (
    <div>
      <h1 className="text-xl font-semibold text-foreground">Roadmap</h1>
      <ProgressBar {...progress} />
      <ViewToggle
        map={<RoadmapMap modules={modules} />}
        list={<RoadmapList modules={modules} />}
      />
    </div>
  );
}
