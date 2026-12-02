import assert from "node:assert/strict";
import { loadPrompts, pick24DoorSet } from "./index.mjs";

const all = loadPrompts();
assert.equal(all.length, 120, "expected 120 curated notes");
for (const item of all) {
  assert.ok(item.char_count <= 200, `note ${item.id} exceeded 200 chars`);
  assert.equal(item.prompt_text.length, item.char_count, `char_count mismatch on ${item.id}`);
}

const fullSet = pick24DoorSet({ seed: 42 });
assert.equal(fullSet.length, 24, "expected 24 doors");
assert.equal(new Set(fullSet.map((x) => x.id)).size, 24, "expected unique prompts");

const anonSet = pick24DoorSet({ anonymousOnly: true, seed: 7 });
assert.equal(anonSet.length, 24, "expected 24 anonymous-friendly doors");
assert.ok(anonSet.every((x) => x.anonymous_friendly === "true"));

const catSet = pick24DoorSet({ category: "long-distance", seed: 1 });
assert.equal(catSet.length, 20, "expected 20 long-distance notes");

console.log("ALL TESTS PASSED:", { total: all.length, sampleDoor1: fullSet[0].prompt_text });
