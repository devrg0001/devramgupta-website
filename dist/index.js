const UPSTREAM = "https://query1.finance.yahoo.com/v8/finance/chart/";
const UA =
  "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36";
const ALLOWED = new Set([
  "MU", "MRVL", "NVDA", "CRDO", "MDB", "AVGO",
  "^NDX", "^NDXT", "^GSPC",
]);
const RANGES = new Set(["1d", "5d", "1mo", "3mo", "6mo", "1y"]);
const INTERVALS = new Set(["1m", "5m", "15m", "30m", "1d"]);

function json(body, status = 200, maxAge = 30) {
  return new Response(JSON.stringify(body), {
    status,
    headers: {
      "content-type": "application/json; charset=utf-8",
      "cache-control": `public, max-age=${maxAge}, s-maxage=${maxAge}`,
      "access-control-allow-origin": "*",
    },
  });
}

async function chart(symbol, range, interval) {
  const url = `${UPSTREAM}${encodeURIComponent(symbol)}?range=${range}&interval=${interval}&includePrePost=false`;
  const res = await fetch(url, {
    headers: { "user-agent": UA, accept: "application/json" },
    cf: { cacheTtl: 30, cacheEverything: true },
  });
  if (!res.ok) throw new Error(`upstream ${res.status}`);
  const data = await res.json();
  const result = data && data.chart && data.chart.result && data.chart.result[0];
  if (!result) throw new Error("no result");
  return result;
}

function parsesSymbols(raw) {
  const list = String(raw || "")
    .split(",")
    .map((s) => s.trim().toUpperCase())
    .filter(Boolean);
  if (!list.length || list.length > 12) return null;
  if (list.some((s) => !ALLOWED.has(s))) return null;
  return list;
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);

    if (url.pathname === "/api/market") {
      const symbols = parsesSymbols(url.searchParams.get("symbols"));
      if (!symbols) return json({ error: "unknown symbols" }, 400, 0);
      try {
        const quotes = await Promise.all(
          symbols.map(async (symbol) => {
            const r = await chart(symbol, "1d", "5m");
            const m = r.meta || {};
            return {
              symbol,
              price: m.regularMarketPrice,
              prevClose: m.chartPreviousClose ?? m.previousClose ?? null,
              time: m.regularMarketTime ?? null,
              name: m.longName || m.shortName || symbol,
              currency: m.currency || "USD",
            };
          })
        );
        return json({ asOf: Math.floor(Date.now() / 1000), quotes }, 200, 20);
      } catch (err) {
        return json({ error: "quotes unavailable" }, 502, 0);
      }
    }

    if (url.pathname === "/api/history") {
      const symbols = parsesSymbols(url.searchParams.get("symbols"));
      if (!symbols) return json({ error: "unknown symbols" }, 400, 0);
      const range = url.searchParams.get("range") || "1y";
      const interval = url.searchParams.get("interval") || "1d";
      if (!RANGES.has(range) || !INTERVALS.has(interval)) {
        return json({ error: "bad range" }, 400, 0);
      }
      try {
        const rows = await Promise.all(
          symbols.map(async (symbol) => {
            const r = await chart(symbol, range, interval);
            const quote = (r.indicators && r.indicators.quote && r.indicators.quote[0]) || {};
            return {
              symbol,
              t: r.timestamp || [],
              c: (quote.close || []).map((v) => (typeof v === "number" ? v : null)),
            };
          })
        );
        const series = {};
        for (const row of rows) series[row.symbol] = { t: row.t, c: row.c };
        return json({ range, interval, series }, 200, 60);
      } catch (err) {
        return json({ error: "history unavailable" }, 502, 0);
      }
    }

    return env.ASSETS.fetch(request);
  },
};
