// 조회수. Upstash Redis(REST)를 쓰고 npm 패키지는 없어요.
// POST /api/views {"page": "home" | "<slug>", "visit": true|false} -> {"views": n}
// home은 사이트 전체 조회수, slug는 그 작품 페이지의 조회수예요. IP나 개인정보는 저장하지 않아요.
const KEY = "profile:views"; // 해시: all, p:<slug>

module.exports = async (req, res) => {
  res.setHeader("Cache-Control", "no-store");
  if (req.method !== "POST") return res.status(405).json({ error: "method" });
  const url = process.env.KV_REST_API_URL || process.env.UPSTASH_REDIS_REST_URL;
  const token = process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN;
  if (!url || !token) return res.status(503).json({ error: "storage" });

  let body = req.body;
  if (typeof body === "string") { try { body = JSON.parse(body); } catch { body = null; } }
  const page = body && body.page;
  if (typeof page !== "string" || !PAGES.includes(page)) return res.status(400).json({ error: "page" });

  const add = body.visit === true ? 1 : 0;
  const cmds = [["HINCRBY", KEY, "all", add]];
  if (page !== "home") cmds.push(["HINCRBY", KEY, "p:" + page, add]);
  try {
    const r = await fetch(url.replace(/\/$/, "") + "/pipeline", {
      method: "POST",
      headers: { Authorization: "Bearer " + token, "Content-Type": "application/json" },
      body: JSON.stringify(cmds),
      signal: AbortSignal.timeout(5000),
    });
    const out = await r.json();
    const views = Array.isArray(out) ? Number(out[out.length - 1].result) : NaN;
    if (!r.ok || !Number.isFinite(views)) throw new Error("redis");
    res.status(200).json({ views });
  } catch {
    res.status(502).json({ error: "storage" });
  }
};

// build.py가 만든 목록. 없는 페이지 이름으로 저장소를 채우지 못하게 막아요.
const PAGES = require("./_pages.json");
