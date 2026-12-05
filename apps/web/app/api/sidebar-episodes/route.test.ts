import { describe, expect, it } from "vitest";
import { GET } from "@/app/api/sidebar-episodes/route";
import { getEpisodeCards } from "@/lib/content";
import { toSidebarEpisode } from "@/lib/sidebar-episodes";

describe("GET /api/sidebar-episodes", () => {
  it("returns the static sidebar episode projection with cache headers", async () => {
    const response = await GET();
    expect(response.status).toBe(200);
    expect(response.headers.get("Cache-Control")).toContain("s-maxage=3600");
    const payload = await response.json();
    const expected = (await getEpisodeCards()).map(toSidebarEpisode);
    expect(payload).toEqual(expected);
  });
});
