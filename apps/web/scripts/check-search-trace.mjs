import { createHash } from "node:crypto";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { brotliDecompressSync } from "node:zlib";

const searchIndexMarker = "podwiki-search-index-v1";
const searchBundleFormat = "podwiki-search-index-brotli-v1";
const maximumTraceBytes = 30 * 1024 * 1024;
const webRoot = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const tracePath = path.join(
  webRoot,
  ".next/server/app/api/search/route.js.nft.json",
);
const generatedIndexPath = path.join(webRoot, ".generated/search-index.json");
const compressedIndexPath = path.join(webRoot, ".generated/search-index.json.br");
const manifestPath = path.join(webRoot, ".generated/search-index-manifest.json");

if (!fs.existsSync(tracePath)) {
  throw new Error(`Search route trace is missing; run npm run build first: ${tracePath}`);
}
if (!fs.existsSync(generatedIndexPath)) {
  throw new Error(`Generated search index is missing: ${generatedIndexPath}`);
}
if (!fs.existsSync(compressedIndexPath)) {
  throw new Error(`Compressed search index is missing: ${compressedIndexPath}`);
}
if (!fs.existsSync(manifestPath)) {
  throw new Error(`Search index manifest is missing: ${manifestPath}`);
}

const trace = JSON.parse(fs.readFileSync(tracePath, "utf8"));
if (!Array.isArray(trace.files)) throw new Error("Search route trace has no files array");
const rawIndexBytes = fs.readFileSync(generatedIndexPath);
const generatedIndex = JSON.parse(rawIndexBytes.toString("utf8"));
if (generatedIndex.format !== searchIndexMarker) {
  throw new Error(`Generated search index has an unexpected format: ${String(generatedIndex.format)}`);
}
if (!/^[0-9a-f]{64}$/u.test(generatedIndex.contentDigest)) {
  throw new Error("Generated search index has an invalid content digest");
}
const actualContentDigest = createHash("sha256")
  .update(JSON.stringify(generatedIndex.documents))
  .digest("hex");
if (actualContentDigest !== generatedIndex.contentDigest) {
  throw new Error("Generated search index content digest does not match its documents");
}
const actualPayloadSha256 = createHash("sha256")
  .update(rawIndexBytes)
  .digest("hex");
const manifest = JSON.parse(fs.readFileSync(manifestPath, "utf8"));
const compressedBytes = fs.readFileSync(compressedIndexPath);
if (
  manifest.format !== searchBundleFormat
  || manifest.contentDigest !== actualContentDigest
  || manifest.payloadSha256 !== actualPayloadSha256
  || manifest.bytes !== rawIndexBytes.byteLength
  || manifest.compressedBytes !== compressedBytes.byteLength
  || !brotliDecompressSync(compressedBytes).equals(rawIndexBytes)
) {
  throw new Error("Compressed search index does not match the generated search index");
}

const traceDirectory = path.dirname(tracePath);
const traceFiles = [...new Set(trace.files)];
let totalBytes = 0;
let containsCompressedIndex = false;
let containsManifestDigest = false;
const tracedMarkdown = [];
const tracedRawIndex = [];

for (const relativePath of traceFiles) {
  if (typeof relativePath !== "string") continue;
  const absolutePath = path.resolve(traceDirectory, relativePath);
  if (!fs.existsSync(absolutePath)) {
    throw new Error(`Search route trace references a missing file: ${absolutePath}`);
  }
  const stat = fs.statSync(absolutePath);
  if (!stat.isFile()) continue;
  totalBytes += stat.size;

  const normalizedPath = absolutePath.split(path.sep).join("/");
  if (/\/shows\/.+\.md$/u.test(normalizedPath)) tracedMarkdown.push(absolutePath);
  if (absolutePath === generatedIndexPath) tracedRawIndex.push(absolutePath);
  if (absolutePath === compressedIndexPath) containsCompressedIndex = true;
  if (relativePath.endsWith(".js") || relativePath.endsWith(".json")) {
    const source = fs.readFileSync(absolutePath, "utf8");
    if (
      source.includes(generatedIndex.contentDigest)
      && source.includes(manifest.payloadSha256)
    ) {
      containsManifestDigest = true;
    }
  }
}

if (tracedMarkdown.length > 0) {
  throw new Error(`Search route still traces source Markdown:\n${tracedMarkdown.join("\n")}`);
}
if (tracedRawIndex.length > 0) {
  throw new Error(`Search route must not trace uncompressed search-index.json:\n${tracedRawIndex.join("\n")}`);
}
if (!containsCompressedIndex) {
  throw new Error(`Search route trace does not include compressed index ${compressedIndexPath}`);
}
if (!containsManifestDigest) {
  throw new Error(
    `Search route trace does not contain generated index manifest ${generatedIndex.contentDigest}`,
  );
}
if (totalBytes > maximumTraceBytes) {
  throw new Error(
    `Search route trace is ${(totalBytes / 1024 / 1024).toFixed(2)} MiB; limit is 30 MiB`,
  );
}

console.log(JSON.stringify({
  files: traceFiles.length,
  bytes: totalBytes,
  mebibytes: Number((totalBytes / 1024 / 1024).toFixed(2)),
  sourceMarkdownFiles: tracedMarkdown.length,
  format: searchBundleFormat,
  contentDigest: generatedIndex.contentDigest,
}));
