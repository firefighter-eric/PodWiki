import "server-only";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import generatedSearchManifest from "@/.generated/search-index-manifest.json";
import { unpackSearchIndexBuffer } from "@/lib/search-bundle";
import {
  createSearchContent,
  hydrateSearchIndex,
  type SearchEpisodeDocument,
} from "@/lib/search-core";

let cachedSearchDocuments: SearchEpisodeDocument[] | null = null;

function resolveCompressedIndexPath(): string {
  const candidates = [
    path.join(process.cwd(), ".generated", "search-index.json.br"),
    path.join(process.cwd(), "apps", "web", ".generated", "search-index.json.br"),
  ];
  try {
    const moduleDir = path.dirname(fileURLToPath(import.meta.url));
    candidates.push(path.resolve(moduleDir, "..", ".generated", "search-index.json.br"));
  } catch {
    // Ignore non-file URLs in bundled environments.
  }
  for (const candidate of candidates) {
    if (fs.existsSync(/* turbopackIgnore: true */ candidate)) return candidate;
  }
  throw new Error(`Compressed search index not found: ${candidates[0]}`);
}

async function loadSearchDocuments(): Promise<SearchEpisodeDocument[]> {
  if (cachedSearchDocuments) return cachedSearchDocuments;
  const compressed = fs.readFileSync(/* turbopackIgnore: true */ resolveCompressedIndexPath());
  const index = unpackSearchIndexBuffer(compressed, generatedSearchManifest);
  cachedSearchDocuments = hydrateSearchIndex(index);
  return cachedSearchDocuments;
}

export const searchContent = createSearchContent(loadSearchDocuments);
