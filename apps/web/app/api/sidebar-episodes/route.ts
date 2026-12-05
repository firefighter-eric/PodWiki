import { NextResponse } from "next/server";
import { getEpisodeCards } from "@/lib/content";
import { toSidebarEpisode } from "@/lib/sidebar-episodes";

export const dynamic = "force-static";

export async function GET() {
  const episodes = await getEpisodeCards();
  return NextResponse.json(episodes.map(toSidebarEpisode), {
    headers: {
      "Cache-Control": "public, max-age=300, s-maxage=3600, stale-while-revalidate=86400",
    },
  });
}
