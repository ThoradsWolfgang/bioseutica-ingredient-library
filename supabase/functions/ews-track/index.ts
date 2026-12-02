// Cookieless page-view and event tracker for Egg White Science (eggwhitescience.com).
// Accepts sendBeacon posts (text/plain JSON) from allowed origins, drops bots, and writes
// one row per event to outbound.site_events. No cookies, no raw IPs: visitors are counted
// with a hash of salt + UTC date + IP + user agent, so the same person can't be linked across days.
// Deployed to Supabase project efzmijaeopaxkpjlknqf (Agency-OS) as ews-track, verify_jwt false.
import "jsr:@supabase/functions-js/edge-runtime.d.ts";
import postgres from "npm:postgres@3.4.4";

const sql = postgres(Deno.env.get("SUPABASE_DB_URL")!, { prepare: false, max: 1 });

const ORIGIN_PATTERNS: RegExp[] = [
  /^https:\/\/(www\.)?eggwhitescience\.com$/,
  /^https:\/\/bioseutica-ingredient-libr[-a-z0-9]*\.vercel\.app$/,
  /^http:\/\/localhost(:\d+)?$/,
  /^http:\/\/127\.0\.0\.1(:\d+)?$/,
];
const allowed = (o: string | null) => !!o && ORIGIN_PATTERNS.some((r) => r.test(o));

const EVENTS = new Set([
  "pageview", "leave", "outbound", "cta", "form_view", "form_start", "form_submit", "form_error",
  "finder", "egg", "mech",
]);
const BOT_RE = /bot|crawl|spider|slurp|headless|lighthouse|pagespeed|preview|facebookexternalhit|embedly|monitor|uptime|curl|wget|python|httpclient|axios|node-fetch|go-http|java\//i;

function cors(origin: string | null): HeadersInit {
  return {
    "Access-Control-Allow-Origin": allowed(origin) ? origin! : "https://eggwhitescience.com",
    "Access-Control-Allow-Methods": "POST, OPTIONS",
    "Access-Control-Allow-Headers": "content-type",
    "Access-Control-Allow-Credentials": "true",
    "Access-Control-Max-Age": "86400",
    "Vary": "Origin",
  };
}
const done = (origin: string | null, status = 204) => new Response(null, { status, headers: cors(origin) });

function s(v: unknown, max: number): string | null {
  if (typeof v !== "string") return null;
  const t = v.replace(/[\u0000-\u001f\u007f]/g, " ").trim();
  return t ? t.slice(0, max) : null;
}
function n(v: unknown, lo: number, hi: number): number | null {
  const x = Math.round(Number(v));
  return Number.isFinite(x) ? Math.min(hi, Math.max(lo, x)) : null;
}
function split(u: string | null): { host: string | null; path: string | null } {
  if (!u) return { host: null, path: null };
  try {
    const url = new URL(u);
    if (!/^https?:$/.test(url.protocol)) return { host: url.protocol.replace(":", ""), path: null };
    return { host: url.hostname.replace(/^www\./, "").toLowerCase(), path: url.pathname.slice(0, 300) };
  } catch {
    return { host: null, path: null };
  }
}
async function sha256(text: string): Promise<string> {
  const buf = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(text));
  return Array.from(new Uint8Array(buf)).map((b) => b.toString(16).padStart(2, "0")).join("");
}

Deno.serve(async (req: Request) => {
  const origin = req.headers.get("origin");
  if (req.method === "OPTIONS") return done(origin);
  if (req.method !== "POST") return done(origin, 405);
  if (!allowed(origin)) return done(origin, 403);

  const ua = req.headers.get("user-agent") ?? "";
  if (!ua || BOT_RE.test(ua)) return done(origin);

  let b: Record<string, unknown>;
  try {
    const raw = await req.text();
    if (raw.length > 4000) return done(origin, 413);
    b = JSON.parse(raw);
  } catch {
    return done(origin, 400);
  }

  const event = s(b.e, 20);
  const path = s(b.p, 300);
  if (!event || !EVENTS.has(event) || !path || !path.startsWith("/")) return done(origin, 400);

  const host = split(origin).host;
  const ref = split(s(b.r, 600));
  // Same-site navigation isn't a referral.
  const refHost = ref.host && ref.host !== host ? ref.host : null;
  const target = split(s(b.to, 600));

  const ip = (req.headers.get("x-forwarded-for") ?? "").split(",")[0].trim() || "unknown";
  const day = new Date().toISOString().slice(0, 10);
  const visitor = (await sha256(`${Deno.env.get("IP_SALT") ?? "bioseutica-hub"}:${day}:${ip}:${ua}`)).slice(0, 20);

  // Drop floods: more than 300 events from one visitor in 10 minutes.
  const [{ c }] = await sql`
    select count(*)::int as c from outbound.site_events
    where visitor_hash = ${visitor} and created_at > now() - interval '10 minutes'`;
  if (c > 300) return done(origin, 429);

  const width = n(b.w, 0, 10000);
  const device = width == null ? null : width < 700 ? "mobile" : width < 1100 ? "tablet" : "desktop";
  const u = (typeof b.u === "object" && b.u) ? b.u as Record<string, unknown> : {};

  const row = {
    host,
    event,
    path,
    title: s(b.t, 200),
    label: s(b.l, 120),
    referrer_host: refHost,
    referrer_path: refHost ? ref.path : null,
    target_host: target.host,
    target_path: target.path,
    utm_source: s(u.utm_source, 120),
    utm_medium: s(u.utm_medium, 120),
    utm_campaign: s(u.utm_campaign, 120),
    visitor_hash: visitor,
    device,
    tz: s(b.tz, 60),
    lang: s(b.lang, 20),
    country: s(req.headers.get("cf-ipcountry") ?? req.headers.get("x-vercel-ip-country"), 8),
    engaged_ms: event === "leave" ? n(b.ms, 0, 3_600_000) : null,
    scroll_pct: event === "leave" ? n(b.sc, 0, 100) : null,
  };

  await sql`insert into outbound.site_events ${sql(row)}`;
  return done(origin);
});
