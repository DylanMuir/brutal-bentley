/**
 * Buildings and artworks, read from the published site's assets/subjects.json
 * (written by site/build.py): position, accepted radius, short description and
 * the page's existing photos.
 */
import type { Env } from "./index";

export interface Subject {
  name: string;
  lat: number | null;
  lon: number | null;
  radius_m: number;
  desc?: string;
  photos?: string[];
  uploads?: boolean; // false for murals: no visitor photos
}
type Subjects = { buildings: Record<string, Subject>; artworks: Record<string, Subject> };

let cache: { at: number; data: Subjects } | null = null;

export async function loadSubjects(env: Env): Promise<Subjects> {
  if (cache && Date.now() - cache.at < 600_000) return cache.data;
  const url = new URL("assets/subjects.json", env.SITE_URL.endsWith("/") ? env.SITE_URL : env.SITE_URL + "/");
  const res = await fetch(url.toString(), { cf: { cacheTtl: 600 } });
  if (!res.ok) {
    if (cache) return cache.data;
    throw new Error(`Could not load ${url}: ${res.status}`);
  }
  cache = { at: Date.now(), data: (await res.json()) as Subjects };
  return cache.data;
}

export async function getSubject(env: Env, kind: string, id: string): Promise<Subject | null> {
  const all = await loadSubjects(env);
  const set = kind === "building" ? all.buildings : all.artworks;
  return Object.prototype.hasOwnProperty.call(set, id) ? set[id] : null;
}

export function metres(lat1: number, lon1: number, lat2: number, lon2: number): number {
  const r = Math.PI / 180;
  const dp = (lat2 - lat1) * r, dl = (lon2 - lon1) * r;
  const h = Math.sin(dp / 2) ** 2 + Math.cos(lat1 * r) * Math.cos(lat2 * r) * Math.sin(dl / 2) ** 2;
  return 2 * 6371000 * Math.asin(Math.sqrt(h));
}
