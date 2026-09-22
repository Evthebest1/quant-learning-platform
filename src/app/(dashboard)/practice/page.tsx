import { EmptyState } from "@/components/ui/EmptyState";

export const dynamic = "force-dynamic";

export default function PracticePage() {
  return (
    <div>
      <h1 className="text-xl font-semibold text-foreground">Practice</h1>
      <div className="mt-6">
        <EmptyState
          title="Practice bank not seeded yet"
          description="Daily drills (mental math, probability, brainteasers, coding, case studies) and your streak tracker land once the 150-200 problem bank is built in a later phase."
        />
      </div>
    </div>
  );
}
