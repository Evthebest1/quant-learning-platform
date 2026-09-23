// One-off content fix: a bare "$" meant as currency (e.g. "$250,000", "$1
// move") is not escaped, so remark-math pairs it with the NEXT real "$" it
// finds as if it were opening real math — swallowing everything in between
// (including English prose) into a bogus math span, and shifting every
// subsequent $-pairing in that paragraph. This walks each paragraph's $
// delimiters in order (matching how remark-math actually pairs them) and
// escapes any opening "$" whose span content doesn't look like real math.
import { readFileSync, writeFileSync, readdirSync, statSync } from "fs";
import path from "path";

const CONTENT_ROOT = path.resolve(__dirname, "..", "supabase", "seed", "content");

const STOPWORDS = [
  "the", "and", "of", "in", "to", "is", "a", "an", "per", "at", "for", "with",
  "this", "that", "on", "as", "by", "move", "index", "value", "are", "was",
  "were", "has", "have", "from", "or", "if", "it", "its", "be", "not", "but",
  "you", "your", "we", "can", "will", "which", "than", "then", "so", "into",
];

function countStopwordHits(content: string): number {
  let count = 0;
  for (const word of STOPWORDS) {
    if (new RegExp(`\\b${word}\\b`, "i").test(content)) count++;
  }
  return count;
}

function looksLikeRealMath(content: string): boolean {
  const trimmed = content.trim();
  if (trimmed.length === 0) return false;
  // LaTeX commands/scripts/braces never appear in prose between two currency
  // signs; without this, `\to a` or `\text{not a loss}` read as stopwords.
  if (/\\[a-zA-Z]|[\^_{}]/.test(trimmed)) return true;
  if (countStopwordHits(trimmed) >= 2) return false;
  return true;
}

function findUnescapedDollarPositions(text: string): number[] {
  const positions: number[] = [];
  for (let i = 0; i < text.length; i++) {
    if (text[i] === "$" && text[i - 1] !== "\\") positions.push(i);
  }
  return positions;
}

function fixSpuriousDollarSigns(text: string): { result: string; fixCount: number } {
  let working = text;
  let fixCount = 0;
  let progressed = true;

  while (progressed) {
    progressed = false;
    const positions = findUnescapedDollarPositions(working);

    for (let i = 0; i + 1 < positions.length; i += 2) {
      const openPos = positions[i];
      const closePos = positions[i + 1];
      const content = working.slice(openPos + 1, closePos);

      if (!looksLikeRealMath(content)) {
        working = working.slice(0, openPos) + "\\" + working.slice(openPos);
        fixCount++;
        progressed = true;
        break; // positions shifted — restart the scan
      }
    }

    // A trailing, unpaired "$" (odd count left over) immediately followed by
    // a digit is always currency with nothing left to pair against — escape
    // it too rather than leaving a lone delimiter in the text.
    if (!progressed) {
      const remaining = findUnescapedDollarPositions(working);
      if (remaining.length % 2 === 1) {
        const lastPos = remaining[remaining.length - 1];
        if (/[0-9]/.test(working[lastPos + 1] ?? "")) {
          working = working.slice(0, lastPos) + "\\" + working.slice(lastPos);
          fixCount++;
          progressed = true;
        }
      }
    }
  }

  return { result: working, fixCount };
}

// Protect $$...$$ display blocks (their $ characters must not be fed to the
// single-$ pairing logic above, or "$$" reads as an empty, "bad" pair).
function fixTextSegment(text: string): { result: string; fixCount: number } {
  const displayBlocks: string[] = [];
  const withPlaceholders = text.replace(/\$\$[\s\S]*?\$\$/g, (match) => {
    displayBlocks.push(match);
    return `\u0000DISPLAY_MATH_${displayBlocks.length - 1}\u0000`;
  });

  const { result: fixedInline, fixCount } = fixSpuriousDollarSigns(withPlaceholders);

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

  console.log(`\nChecked ${files.length} files, fixed ${totalFixes} spurious $ in ${changedCount} files.`);
}

main();
