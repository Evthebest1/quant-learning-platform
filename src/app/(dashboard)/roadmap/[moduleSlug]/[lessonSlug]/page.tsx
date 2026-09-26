import { notFound } from "next/navigation";
import {
  getLessonBySlug,
  getAdjacentLessons,
  getModuleLessons,
} from "@/lib/queries/lessons";
import { LessonContent } from "@/components/lesson/LessonContent";
import { MarkCompleteButton } from "@/components/lesson/MarkCompleteButton";
import { LessonNav } from "@/components/lesson/LessonNav";
import { ChapterLessons } from "@/components/lesson/ChapterLessons";
import { recordLessonOpened } from "@/lib/actions/progress";

export const dynamic = "force-dynamic";

export default async function LessonPage({
  params,
}: {
  params: Promise<{ moduleSlug: string; lessonSlug: string }>;
}) {
  const { moduleSlug, lessonSlug } = await params;
  const result = await getLessonBySlug(moduleSlug, lessonSlug);
  if (!result) notFound();

  const { module: courseModule, lesson, isComplete } = result;
  const [{ prev, next }, chapterLessons] = await Promise.all([
    getAdjacentLessons(lesson.module_id, lesson.order_in_module),
    getModuleLessons(lesson.module_id),
    recordLessonOpened(lesson.module_id, lesson.id),
  ]);

  return (
    <article>
      <p className="font-mono text-xs uppercase tracking-widest text-muted">
        {courseModule.name}
      </p>
      <div className="mt-1 flex flex-wrap items-center justify-between gap-4">
        <h1 className="text-xl font-semibold text-foreground">
          {lesson.title}
        </h1>
        <MarkCompleteButton
          lessonId={lesson.id}
          moduleSlug={moduleSlug}
          lessonSlug={lessonSlug}
          isComplete={isComplete}
        />
      </div>
      {lesson.est_minutes && (
        <p className="mt-1 font-mono text-xs text-muted">
          ~{lesson.est_minutes} min
        </p>
      )}

      <ChapterLessons
        moduleSlug={moduleSlug}
        currentSlug={lessonSlug}
        lessons={chapterLessons}
      />
      <LessonNav prev={prev} next={next} compact />

      <div className="mt-8">
        <LessonContent
          theoryMd={lesson.theory_md}
          examplesMd={lesson.examples_md}
          problemsMd={lesson.problems_md}
          solutionsMd={lesson.solutions_md}
        />
      </div>

      <LessonNav prev={prev} next={next} />
    </article>
  );
}
