// One-off content fix: an unescaped "%" inside $...$ or $$...$$ math is a
// LaTeX comment character, so KaTeX silently swallows everything after it
// until the next math delimiter — this produced badly garbled, run-together
// text in several lessons. This script escapes "%" -> "\%" everywhere it
// appears inside math spans, while leaving code blocks and plain prose
// untouched (a "%" in prose or in a fenced code block needs no escaping).
import { readFileSync, writeFileSync, readdirSync, statSync } from "fs";
import path from "path";

const CONTENT_ROOT = path.resolve(__dirname, "..", "supabase", "seed", "content");

function escapePercentInMath(mathBody: string): string {
  return mathBody.replace(/(^|[^\\])%/g, "$1\\%");
}

function fixMathPercent(text: string): string {
  const displayBlocks: string[] = [];

  let working = text.replace(/\$\$[\s\S]*?\$\$/g, (match) => {
    const inner = match.slice(2, -2);
    const fixed = `$$${escapePercentInMath(inner)}$$`;
    displayBlocks.push(fixed);
    return `\u0000DISPLAY_MATH_${displayBlocks.length - 1}\u0000`;
  });

  working = working.replace(/\$([^$\n]+?)\$/g, (_match, inner: string) => {
    return `$${escapePercentInMath(inner)}$`;
  });

  working = working.replace(/\u0000DISPLAY_MATH_(\d+)\u0000/g, (_match, idx: string) => {
    return displayBlocks[Number(idx)];
  });

  return working;
}

// Skip fenced code blocks entirely — a "%" in a Python format string is not
// LaTeX and must not be touched.
function processPreservingCodeBlocks(md: string): { result: string; changed: boolean } {
  const codeBlockRegex = /```[\s\S]*?```/g;
  let changed = false;
  let lastIndex = 0;
  let output = "";
  let match: RegExpExecArray | null;

  while ((match = codeBlockRegex.exec(md))) {
    const textBefore = md.slice(lastIndex, match.index);
    const fixedText = fixMathPercent(textBefore);
    if (fixedText !== textBefore) changed = true;
    output += fixedText + match[0];
    lastIndex = match.index + match[0].length;
  }
  const remaining = md.slice(lastIndex);
  const fixedRemaining = fixMathPercent(remaining);
  if (fixedRemaining !== remaining) changed = true;
  output += fixedRemaining;

  return { result: output, changed };
}

function walk(dir: string): string[] {
  const entries = readdirSync(dir);
  let files: string[] = [];
  for (const entry of entries) {
    const full = path.join(dir, entry);
    if (statSync(full).isDirectory()) {
      files = files.concat(walk(full));
    } else if (entry.endsWith(".md")) {
      files.push(full);
    }
  }
  return files;
}

function main() {
  const files = walk(CONTENT_ROOT);
  let changedCount = 0;

  for (const file of files) {
    const original = readFileSync(file, "utf-8");
    const { result, changed } = processPreservingCodeBlocks(original);
    if (changed) {
      writeFileSync(file, result);
      changedCount++;
      console.log(`fixed: ${path.relative(CONTENT_ROOT, file)}`);
    }
  }

  console.log(`\nChecked ${files.length} files, fixed ${changedCount}.`);
}

main();
