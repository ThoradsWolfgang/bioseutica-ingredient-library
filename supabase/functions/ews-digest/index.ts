// Weekly traffic email for Egg White Science (eggwhitescience.com).
// Called once a week by a Make scheduler. It builds a summary of the last 7 days from
// outbound.site_events and outbound.inbound_requests, posts it to a Make webhook that emails
// Lorenzo, and returns nothing but a status, so calling the URL never exposes any data.
// outbound.site_digests allows one email per week (US Pacific ISO week), so repeat calls do nothing.
// Also enforces the 13-month retention promised on /privacy/.
import "jsr:@supabase/functions-js/edge-runtime.d.ts";
import postgres from "npm:postgres@3.4.4";

const sql = postgres(Deno.env.get("SUPABASE_DB_URL")!, { prepare: false, max: 1 });
const HOOK = Deno.env.get("EWS_DIGEST_HOOK") || "https://hook.us2.make.com/3plm6hqxpy1yl59rwmpc6meviu84h5pg";
const HOSTS = ["eggwhitescience.com", "bioseutica-ingredient-library.vercel.app"];
const SEARCH = ["google.com", "bing.com", "duckduckgo.com", "yahoo.com", "ecosia.org", "baidu.com", "yandex.ru", "yandex.com", "search.brave.com", "startpage.com", "qwant.com"];

const esc = (v: unknown) =>
  String(v ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const num = (v: unknown) => Number(v ?? 0);
const fmtN = (v: unknown) => num(v).toLocaleString("en-US");
function change(cur: number, prev: number): string {
  if (!prev && !cur) return "";
  if (!prev) return `<span style="color:#1F7A5C">new</span>`;
  const pct = Math.round(((cur - prev) / prev) * 100);
  if (pct === 0) return `<span style="color:#6B7C7A">same as last week</span>`;
  return `<span style="color:${pct > 0 ? "#1F7A5C" : "#B4432F"}">${pct > 0 ? "+" : ""}${pct}% vs last week</span>`;
}
function dur(ms: unknown): string {
  const s = Math.round(num(ms) / 1000);
  if (!s) return "-";
  return s < 60 ? `${s} s` : `${Math.floor(s / 60)} min ${s % 60} s`;
}

const TD = 'style="padding:6px 10px;border-bottom:1px solid #E3ECEA;font:14px/1.4 Arial,sans-serif;color:#17312F"';
const TDR = 'style="padding:6px 10px;border-bottom:1px solid #E3ECEA;font:14px/1.4 Arial,sans-serif;color:#17312F;text-align:right;white-space:nowrap"';
const TH = 'style="padding:6px 10px;border-bottom:2px solid #CFE1DD;font:600 12px/1.4 Arial,sans-serif;color:#4C6461;text-align:left"';
const H2 = 'style="font:700 17px/1.3 Arial,sans-serif;color:#0E3F47;margin:28px 0 8px"';
const P = 'style="font:14px/1.5 Arial,sans-serif;color:#4C6461;margin:0 0 8px"';

function table(head: string[], rows: string[][], rightCols: number[] = []): string {
  if (!rows.length) return `<p ${P}>Nothing recorded.</p>`;
  const th = head.map((h, i) => `<th ${rightCols.includes(i) ? TH.replace("text-align:left", "text-align:right") : TH}>${h}</th>`).join("");
  const tr = rows.map((r) => `<tr>${r.map((c, i) => `<td ${rightCols.includes(i) ? TDR : TD}>${c}</td>`).join("")}</tr>`).join("");
  return `<table cellpadding="0" cellspacing="0" style="border-collapse:collapse;width:100%;max-width:640px">${th ? `<tr>${th}</tr>` : ""}${tr}</table>`;
}

async function totals(start: Date, end: Date) {
  const [t] = await sql`
    select
      count(*) filter (where event = 'pageview') as views,
      count(distinct (visitor_hash, (created_at at time zone 'UTC')::date)) filter (where event = 'pageview') as visitors,
      count(*) filter (where event = 'outbound' and target_host like '%bioseutica.com') as bio_clicks,
      count(*) filter (where event = 'outbound' and target_host not like '%bioseutica.com') as other_clicks,
      count(*) filter (where event = 'form_view') as form_views,
      count(*) filter (where event = 'form_start') as form_starts,
      count(*) filter (where event = 'form_submit') as form_sends
    from outbound.site_events
    where host = any(${HOSTS}) and created_at >= ${start} and created_at < ${end}`;
  const [m] = await sql`
    select percentile_cont(0.5) within group (order by engaged_ms) as median_ms
    from outbound.site_events
    where host = any(${HOSTS}) and event = 'leave' and created_at >= ${start} and created_at < ${end}`;
  return { ...t, median_ms: m?.median_ms ?? 0 };
}

Deno.serve(async (req: Request) => {
  if (req.method !== "POST" && req.method !== "GET") return new Response(null, { status: 405 });

  const end = new Date();
  const start = new Date(end.getTime() - 7 * 864e5);
  const prevStart = new Date(end.getTime() - 14 * 864e5);

  const [{ week_key }] = await sql`select to_char(now() at time zone 'America/Los_Angeles', 'IYYY-"W"IW') as week_key`;
  const claimed = await sql`
    insert into outbound.site_digests (week_key, period_start, period_end, summary)
    values (${week_key}, ${start}, ${end}, '{}'::jsonb)
    on conflict (week_key) do nothing
    returning id`;
  if (!claimed.length) return Response.json({ ok: true, skipped: "already_sent_this_week", week_key });
  const digestId = claimed[0].id;

  try {
    await sql`delete from outbound.site_events where created_at < now() - interval '13 months'`;

    const cur = await totals(start, end);
    const prev = await totals(prevStart, start);
    const inWin = () => sql`host = any(${HOSTS}) and created_at >= ${start} and created_at < ${end}`;

    const [{ host: mainHost } = { host: null }] = await sql`
      select host from outbound.site_events where ${inWin()} and event = 'pageview'
      group by host order by count(*) desc limit 1`;
    const base = `https://${mainHost ?? "eggwhitescience.com"}`;
    const [{ live }] = await sql`select exists (select 1 from outbound.site_events where host = 'eggwhitescience.com') as live`;

    const pages = await sql`
      select path, max(title) as title,
        count(*) filter (where event = 'pageview') as views,
        avg(engaged_ms) filter (where event = 'leave') as avg_ms
      from outbound.site_events where ${inWin()}
      group by path having count(*) filter (where event = 'pageview') > 0
      order by views desc, path limit 10`;
    const refs = await sql`
      select coalesce(referrer_host, '') as src, count(*) as views
      from outbound.site_events where ${inWin()} and event = 'pageview'
      group by 1 order by 2 desc limit 10`;
    const linking = await sql`
      select referrer_host, referrer_path, count(*) as views
      from outbound.site_events where ${inWin()} and event = 'pageview'
        and referrer_host is not null and referrer_host <> all(${SEARCH}) and referrer_host not like '%google.%'
      group by 1, 2 order by 3 desc limit 8`;
    const bio = await sql`
      select path, target_path, count(*) as clicks
      from outbound.site_events where ${inWin()} and event = 'outbound' and target_host like '%bioseutica.com'
      group by 1, 2 order by 3 desc limit 10`;
    const utm = await sql`
      select utm_source, utm_medium, utm_campaign, count(*) as views
      from outbound.site_events where ${inWin()} and event = 'pageview' and utm_source is not null
      group by 1, 2, 3 order by 4 desc limit 8`;
    const tools = await sql`
      select event, count(*) as uses,
        mode() within group (order by label) as top_label
      from outbound.site_events where ${inWin()} and event in ('finder', 'egg', 'mech')
      group by event`;
    const devices = await sql`
      select coalesce(device, 'unknown') as device, count(*) as views
      from outbound.site_events where ${inWin()} and event = 'pageview' group by 1 order by 2 desc`;
    const zones = await sql`
      select coalesce(nullif(tz, ''), 'unknown') as tz, count(*) as views
      from outbound.site_events where ${inWin()} and event = 'pageview' group by 1 order by 2 desc limit 6`;
    const requests = await sql`
      select created_at, request_type, product_name, company
      from outbound.inbound_requests
      where created_at >= ${start} and created_at < ${end}
        and (page_url ilike '%eggwhitescience.com%' or page_url ilike '%bioseutica-ingredient-libr%')
      order by created_at desc limit 20`;

    const views = num(cur.views), bioClicks = num(cur.bio_clicks);
    const fmtDay = (d: Date) => d.toLocaleDateString("en-US", { month: "short", day: "numeric", timeZone: "America/Los_Angeles" });
    const period = `${fmtDay(start)} to ${fmtDay(end)}`;
    const subject = views
      ? `Egg White Science: ${fmtN(views)} views, ${fmtN(bioClicks)} clicks to Bioseutica (${period})`
      : `Egg White Science: no visits yet (${period})`;

    const stat = (label: string, v: unknown, p: unknown, fmt = fmtN) =>
      `<td style="padding:12px 14px;background:#F1F7F6;border-radius:8px;vertical-align:top;width:25%"><div style="font:700 24px/1.1 Arial,sans-serif;color:#0E3F47">${fmt(v)}</div><div style="font:13px/1.4 Arial,sans-serif;color:#4C6461;margin-top:4px">${label}</div><div style="font:12px/1.4 Arial,sans-serif;margin-top:2px">${change(num(v), num(p))}</div></td>`;

    const toolName: Record<string, string> = { finder: "Problem finder", egg: "Egg-white explorer", mech: "Lysozyme reaction player" };
    const toolRows = tools.map((t) => [esc(toolName[t.event] ?? t.event), t.event === "mech" ? "" : esc(t.top_label ?? ""), fmtN(t.uses)]);

    let html = `<div style="max-width:680px;margin:0 auto;padding:8px 4px">
<p style="font:700 22px/1.2 Arial,sans-serif;color:#0E3F47;margin:0 0 4px">Egg White Science, last 7 days</p>
<p ${P}>${esc(period)}. Counts include ${HOSTS.map(esc).join(" and ")}, without bots.</p>`;

    if (!views) {
      html += `<p ${P}><b>No visits were recorded in the last 7 days.</b> ${live ? "" : "The site isn't on eggwhitescience.com yet, and the vercel.app address is hidden from search engines, so visits will start once the domain is connected and links point to it."}</p>`;
    } else {
      html += `<table cellpadding="0" cellspacing="8" style="width:100%;max-width:680px;margin:12px -8px 0"><tr>
${stat("Page views", cur.views, prev.views)}${stat("Visitors (unique per day)", cur.visitors, prev.visitors)}${stat("Clicks to bioseutica.com", cur.bio_clicks, prev.bio_clicks)}${stat("Median time on page", cur.median_ms, prev.median_ms, dur)}
</tr></table>`;

      html += `<p ${H2}>Request form</p><p ${P}>Seen ${fmtN(cur.form_views)} times, started ${fmtN(cur.form_starts)}, sent ${fmtN(cur.form_sends)}.</p>`;
      if (requests.length) {
        html += table(["When", "Type", "Product", "Company"], requests.map((r) => [
          esc(new Date(r.created_at).toLocaleString("en-US", { month: "short", day: "numeric", hour: "numeric", minute: "2-digit", timeZone: "America/Los_Angeles" })),
          esc(r.request_type), esc(r.product_name ?? "General"), esc(r.company)]));
      }

      html += `<p ${H2}>Where visitors came from</p>`;
      html += table(["Source", "Views"], refs.map((r) => [r.src ? esc(r.src) : "Direct, bookmarks or apps that hide the source", fmtN(r.views)]), [1]);
      if (linking.length) {
        html += `<p ${H2}>Pages that sent visitors (excluding search engines)</p>`;
        html += table(["Linking page", "Views"], linking.map((r) => {
          const u = `https://${r.referrer_host}${r.referrer_path ?? ""}`;
          return [`<a href="${esc(u)}" style="color:#0E6F6A">${esc(r.referrer_host + (r.referrer_path ?? ""))}</a>`, fmtN(r.views)];
        }), [1]);
      }
      if (utm.length) {
        html += `<p ${H2}>Campaign links</p>`;
        html += table(["Source", "Medium", "Campaign", "Views"], utm.map((r) => [esc(r.utm_source), esc(r.utm_medium ?? ""), esc(r.utm_campaign ?? ""), fmtN(r.views)]), [3]);
      }

      html += `<p ${H2}>Most-read pages</p>`;
      html += table(["Page", "Views", "Avg. time"], pages.map((r) => [
        `<a href="${esc(base + r.path)}" style="color:#0E6F6A">${esc((r.title ?? r.path).replace(/ \| Egg White Science$/, ""))}</a><br><span style="font-size:12px;color:#6B7C7A">${esc(r.path)}</span>`,
        fmtN(r.views), dur(r.avg_ms)]), [1, 2]);

      html += `<p ${H2}>Clicks to bioseutica.com</p>`;
      html += table(["From page", "To", "Clicks"], bio.map((r) => [esc(r.path), esc(r.target_path ?? "/"), fmtN(r.clicks)]), [2]);
      if (num(cur.other_clicks)) html += `<p style="font:14px/1.5 Arial,sans-serif;color:#4C6461;margin:6px 0 8px">Plus ${fmtN(cur.other_clicks)} clicks to other sites, mostly sources and references.</p>`;

      if (toolRows.length) {
        html += `<p ${H2}>Interactive tools</p>`;
        html += table(["Tool", "Most picked", "Uses"], toolRows, [2]);
      }
      html += `<p ${H2}>Devices and regions</p><p ${P}>${devices.map((d) => `${esc(d.device)} ${fmtN(d.views)}`).join(", ")}</p>`;
      html += `<p ${P}>Time zones: ${zones.map((z) => `${esc(z.tz)} ${fmtN(z.views)}`).join(", ")}</p>`;
    }
    html += `<p style="font:12px/1.5 Arial,sans-serif;color:#8A9A98;margin-top:28px">Sent every Monday by Make (weekly digest scenario) from Agency-OS: outbound.site_events. Cookieless, first-party tracking; visitors are counted per day and can't be followed across days. Vercel Web Analytics has the same page views with countries, under the project's Analytics tab.</p></div>`;

    const summary = { period: { start, end }, current: cur, previous: prev };
    const res = await fetch(HOOK, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ subject, html, week_key, views, bio_clicks: bioClicks }),
    });
    if (!res.ok) throw new Error(`webhook ${res.status}`);
    await sql`update outbound.site_digests set summary = ${sql.json(summary)} where id = ${digestId}`;
    return Response.json({ ok: true, week_key });
  } catch (e) {
    console.error("digest failed", e);
    await sql`delete from outbound.site_digests where id = ${digestId}`;
    return Response.json({ ok: false }, { status: 500 });
  }
});
