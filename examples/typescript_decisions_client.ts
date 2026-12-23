/**
 * IceWall by Blackfrost — TypeScript Decision Barrier Client (Private Beta)
 * Zero external dependencies (Node 18+ / Edge fetch).
 */

export type DecisionQuestion =
  | { type: "noul"; instructions: string }
  | { type: "choice"; instructions: string; options: string[] }
  | { type: "locate"; instructions: string };

export interface DecisionResponse {
  id: string;
  model: string;
  decisions: Record<
    string,
    {
      type: string;
      decision: string;
      confidence: number;
      probabilities?: Record<string, number>;
      has_span?: boolean;
      token_start?: number;
      token_end?: number;
    }
  >;
  usage: {
    prompt_tokens: number;
    completion_tokens: number;
    total_tokens: number;
    decisions_count: number;
  };
  latency_ms: number;
}

export async function runIceWallDecision(
  state: string,
  questions: Record<string, DecisionQuestion>,
  opts: { apiBase?: string; apiKey?: string } = {}
): Promise<DecisionResponse> {
  const apiBase = (opts.apiBase ?? process.env.ICEWALL_API_BASE ?? "https://blackfrostai.com/api/v1").replace(/\/$/, "");
  const apiKey = opts.apiKey ?? process.env.BLACKFROST_API_KEY ?? "";

  const headers: Record<string, string> = { "Content-Type": "application/json" };
  if (apiKey) headers["Authorization"] = `Bearer ${apiKey}`;

  const res = await fetch(`${apiBase}/decisions`, {
    method: "POST",
    headers,
    body: JSON.stringify({ model: "icewall-omni", state, questions }),
  });
  if (!res.ok) {
    throw new Error(`IceWall API HTTP ${res.status}: ${await res.text()}`);
  }
  return (await res.json()) as DecisionResponse;
}
