"use client";

import {
  Area,
  AreaChart,
  Bar,
  BarChart,
  CartesianGrid,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";

const ACCENT = "var(--accent)";
const MUTED = "var(--muted)";
const GRID = "var(--border)";

const axisProps = {
  stroke: MUTED,
  tick: { fill: MUTED, fontSize: 11 },
  tickLine: false,
  axisLine: false,
} as const;

const tooltipProps = {
  cursor: { stroke: MUTED, strokeWidth: 1, fill: GRID, fillOpacity: 0.3 },
  contentStyle: {
    background: "var(--surface)",
    border: "1px solid var(--border)",
    borderRadius: 0,
    fontSize: 12,
  },
  labelStyle: { color: "var(--foreground)" },
  itemStyle: { color: "var(--foreground)" },
} as const;

export function LessonsOverTime({ data }: { data: { date: string; total: number }[] }) {
  return (
    <ResponsiveContainer width="100%" height={220}>
      <AreaChart data={data} margin={{ top: 8, right: 8, bottom: 0, left: -20 }}>
        <CartesianGrid stroke={GRID} vertical={false} />
        <XAxis dataKey="date" {...axisProps} minTickGap={40} />
        <YAxis {...axisProps} allowDecimals={false} />
        <Tooltip {...tooltipProps} formatter={(v) => [v, "Lessons completed"]} />
        <Area
          type="stepAfter"
          dataKey="total"
          stroke={ACCENT}
          strokeWidth={2}
          fill={ACCENT}
          fillOpacity={0.12}
          activeDot={{ r: 4, stroke: "var(--surface)", strokeWidth: 2, fill: ACCENT }}
        />
      </AreaChart>
    </ResponsiveContainer>
  );
}

export function PracticePerDay({
  data,
}: {
  data: { date: string; correct: number; attempted: number }[];
}) {
  return (
    <ResponsiveContainer width="100%" height={220}>
      <BarChart data={data} margin={{ top: 8, right: 8, bottom: 0, left: -20 }} barCategoryGap={2}>
        <CartesianGrid stroke={GRID} vertical={false} />
        <XAxis dataKey="date" {...axisProps} minTickGap={40} />
        <YAxis {...axisProps} allowDecimals={false} />
        <Tooltip
          {...tooltipProps}
          formatter={(v, _name, item) => [`${v} of ${item.payload.attempted}`, "Solved"]}
        />
        <Bar dataKey="correct" fill={ACCENT} radius={[4, 4, 0, 0]} />
      </BarChart>
    </ResponsiveContainer>
  );
}
