import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const __dirname = dirname(fileURLToPath(import.meta.url));
const DATA_FILE = join(__dirname, "data", "friends-advent-calendar-notes-2026.json");

export function loadPrompts() {
  const raw = JSON.parse(readFileSync(DATA_FILE, "utf8"));
  return raw.items;
}

export function pick24DoorSet({ category = null, anonymousOnly = false, maxChars = 200, seed = 2026 } = {}) {
  let pool = loadPrompts().filter((item) => item.char_count <= maxChars);
  if (category) {
    pool = pool.filter((item) => item.category === category);
  }
  if (anonymousOnly) {
    pool = pool.filter((item) => item.anonymous_friendly === "true");
  }
  // Deterministic Fisher-Yates shuffle using LCG
  let s = Number(seed) >>> 0;
  const arr = [...pool];
  for (let i = arr.length - 1; i > 0; i--) {
    s = (1664525 * s + 1013904223) >>> 0;
    const j = s % (i + 1);
    [arr[i], arr[j]] = [arr[j], arr[i]];
  }
  return arr.slice(0, Math.min(24, arr.length)).map((item, idx) => ({
    day: idx + 1,
    ...item,
  }));
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const args = process.argv.slice(2);
  const catIdx = args.indexOf("--category");
  const category = catIdx >= 0 ? args[catIdx + 1] : null;
  const anonymousOnly = args.includes("--anonymous");
  const set = pick24DoorSet({ category, anonymousOnly });
  for (const row of set) {
    console.log(`Dec ${String(row.day).padStart(2, "0")} [${row.category}] (${row.char_count}c): ${row.prompt_text}`);
  }
}
