import fs from "node:fs";

// Compare the catalog with the independently maintained Wiki index, including backfills.
export const indexedHrefs = Array.from(
  fs.readFileSync(new URL("../../../README.md", import.meta.url), "utf8")
    .matchAll(/\]\(\.(\/shows\/[a-z0-9]+\/episodes\/[a-z0-9-]+)\/summary\.[\w-]+\.md\)/gu),
  (match) => match[1],
).sort();
