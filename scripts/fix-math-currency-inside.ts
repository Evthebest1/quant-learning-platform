// One-off content fix: remark-math's inline-math delimiter scanner respects
// a backslash escape when looking for the OPENING "$", but NOT when looking
// for the CLOSING one — so `$V_0 = \$250{,}000$` gets mis-closed at the `$`
// inside `\$`, truncating the span to "V_0 = \" and turning everything after
// it (until the next real `$`) into swallowed, letter-by-letter math text
// with no word spacing. Confirmed via direct KaTeX ParseError output.
// Fix: a literal "\$<amount>" used INSIDE an already-open $...$ span must
// have the "\$" removed entirely (just show the bare number) — a `\$` in
// plain, unopened prose is unaffected and untouched.
import { readFileSync, writeFileSync, readdirSync, statSync } from "fs";
import path from "path";

const CONTENT_ROOT = path.resolve(__dirname, "..", "supabase", "seed", "content");

// Scans each line tracking real (unescaped) $ delimiters, and only drops a
// "\$" when it sits inside an open span AND a real closing $ follows on the
// line. (A regex version used to start matching at a prose "\$", deleting
// every other currency sign on lines like "\$60 ... \$63 ... $x$".)
function fixLine(line: string, startInMath: boolean): { result: string; fixCount: number } {
  let inMath = startInMath;
  let fixCount = 0;
  let out = "";
  for (let i = 0; i < line.length; i++) {
    if (line[i] === "\\" && line[i + 1] === "$") {
      const closesLater = startInMath || /(^|[^\\])\$/.test(line.slice(i + 2));
      if (inMath && closesLater) fixCount++;
      else out += "\\$";
      i++;
      continue;
    }
    if (line[i] === "$") inMath = !inMath;
    out += line[i];
  }
  return { result: out, fixCount };
}

function fixInlineSegment(text: string, inDisplay = false): { result: string; fixCount: number } {
  let fixCount = 0;
  const result = text
    .split("\n")
    .map((line) => {
      const r = fixLine(line, inDisplay);
      fixCount += r.fixCount;
      return r.result;
    })
    .join("\n");
  return { result, fixCount };
}

function fixTextSegment(text: string): { result: string; fixCount: number } {
  const displayBlocks: string[] = [];
  const withPlaceholders = text.replace(/\$\$[\s\S]*?\$\$/g, (match) => {
    // Display blocks can contain the same pattern; fix it there too, just
    // scoped to inside this block's own content.
    const inner = match.slice(2, -2);
    const { result: fixedInner } = fixInlineSegment(inner, true);
    displayBlocks.push(`$$${fixedInner}$$`);
    return `\u0000DISPLAY_MATH_${displayBlocks.length - 1}\u0000`;
  });

  const { result: fixedInline, fixCount } = fixInlineSegment(withPlaceholders);

  const restored = fixedInline.replace(/\u0000DISPLAY_MATH_(\d+)\u0000/g, (_m, idx: string) => {
    return displayBlocks[Number(idx)];
  });

  return { result: restored, fixCount };
}

function processPreservingCodeBlocks(md: string): { result: string; fixCount: number } {
  const codeBlockRegex = /```[\s\S]*?```/g;
  let totalFixes = 0;
  let lastIndex = 0;
  let output = "";
  let match: RegExpExecArray | null;

  while ((match = codeBlockRegex.exec(md))) {
    const textBefore = md.slice(lastIndex, match.index);
    const { result, fixCount } = fixTextSegment(textBefore);
    totalFixes += fixCount;
    output += result + match[0];
    lastIndex = match.index + match[0].length;
  }
  const remaining = md.slice(lastIndex);
  const { result: fixedRemaining, fixCount } = fixTextSegment(remaining);
  totalFixes += fixCount;
  output += fixedRemaining;

  return { result: output, fixCount: totalFixes };
}

function walk(dir: string): string[] {
  let files: string[] = [];
  for (const entry of readdirSync(dir)) {
    const full = path.join(dir, entry);
    if (statSync(full).isDirectory()) files = files.concat(walk(full));
    else if (entry.endsWith(".md")) files.push(full);
  }
  return files;
}

function main() {
  const files = walk(CONTENT_ROOT);
  let changedCount = 0;
  let totalFixes = 0;

  for (const file of files) {
    const original = readFileSync(file, "utf-8");
    const { result, fixCount } = processPreservingCodeBlocks(original);
    if (fixCount > 0) {
      writeFileSync(file, result);
      changedCount++;
      totalFixes += fixCount;
      console.log(`fixed ${fixCount}: ${path.relative(CONTENT_ROOT, file)}`);
    }
  }

  console.log(`\nChecked ${files.length} files, fixed ${totalFixes} in-math currency escapes in ${changedCount} files.`);
}

main();
