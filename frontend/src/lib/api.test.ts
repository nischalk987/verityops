import { describe, expect, it, vi } from "vitest";
import { ApiRequestError, createApiClient } from "./api";

describe("typed API client", () => {
  it("uses the configured base URL and returns typed JSON", async () => {
    const fetchImpl = vi.fn().mockResolvedValue(new Response(JSON.stringify({ status: "ok" }), { status: 200 }));
    const client = createApiClient({ baseUrl: "http://localhost:8000/api/v1/", fetchImpl });
    await expect(client.get<{ status: string }>("/health/live")).resolves.toEqual({ status: "ok" });
    expect(fetchImpl).toHaveBeenCalledWith("http://localhost:8000/api/v1/health/live", expect.any(Object));
  });

  it("exposes structured API errors without losing correlation IDs", async () => {
    const fetchImpl = vi.fn().mockResolvedValue(new Response(JSON.stringify({
      error: { code: "NOT_READY", message: "Dependency unavailable" },
      request_id: "req-123"
    }), { status: 503 }));
    const client = createApiClient({ baseUrl: "/api/v1", fetchImpl });
    await expect(client.get("health/ready")).rejects.toMatchObject<ApiRequestError>({
      status: 503,
      code: "NOT_READY",
      requestId: "req-123",
      message: "Dependency unavailable"
    });
  });
});
