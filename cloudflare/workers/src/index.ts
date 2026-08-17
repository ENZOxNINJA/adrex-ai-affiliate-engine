export interface Env {
  ADREX_ENV: string;
}

function json(data: unknown, status = 200): Response {
  return new Response(JSON.stringify(data), {
    status,
    headers: { "content-type": "application/json; charset=utf-8" },
  });
}

export default {
  async fetch(request: Request, env: Env): Promise<Response> {
    const url = new URL(request.url);

    if (request.method === "GET" && url.pathname === "/health") {
      return json({
        service: "adrex-ai-affiliate-edge",
        status: "ok",
        environment: env.ADREX_ENV,
      });
    }

    if (request.method === "GET" && url.pathname === "/") {
      return json({
        name: "ADREX AI Affiliate Engine",
        service: "edge",
        version: "0.1.0",
      });
    }

    return json({ error: "not_found" }, 404);
  },
};
