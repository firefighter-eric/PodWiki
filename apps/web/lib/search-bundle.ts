import { createHash } from "node:crypto";
import { brotliDecompressSync } from "node:zlib";
import type { GeneratedSearchIndex } from "@/lib/search-core";

export const searchBundleFormat = "podwiki-search-index-brotli-v1" as const;

export type SearchIndexManifest = {
  format: string;
  contentDigest: string;
  payloadSha256: string;
  bytes: number;
  compressedBytes: number;
};

export function unpackSearchIndexBuffer(
  compressedPayload: Buffer,
  manifest: SearchIndexManifest,
): GeneratedSearchIndex {
  if (manifest.format !== searchBundleFormat) {
    throw new Error("Unsupported search index bundle format");
  }
  const rawBuffer = brotliDecompressSync(compressedPayload);
  const actualPayloadSha256 = createHash("sha256")
    .update(rawBuffer)
    .digest("hex");
  if (actualPayloadSha256 !== manifest.payloadSha256) {
    throw new Error("Search index bundle payload SHA-256 mismatch");
  }
  const index = JSON.parse(rawBuffer.toString("utf8")) as GeneratedSearchIndex;
  if (index.contentDigest !== manifest.contentDigest) {
    throw new Error("Search index bundle content digest mismatch");
  }
  return index;
}
