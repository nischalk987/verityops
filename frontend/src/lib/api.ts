/** Public browser configuration only. Never place API keys or secrets in VITE_* variables. */
export type ApiError = {
  error: { code: string; message: string; details?: Record<string, unknown> | null };
  request_id: string;
};

export type ApiClientOptions = {
  baseUrl?: string;
  fetchImpl?: typeof fetch;
};

export class ApiRequestError extends Error {
  readonly status: number;
  readonly code: string;
  readonly requestId?: string;

  constructor(status: number, payload: ApiError) {
    super(payload.error.message);
    this.name = "ApiRequestError";
    this.status = status;
    this.code = payload.error.code;
    this.requestId = payload.request_id;
  }
}

const defaultBaseUrl = (import.meta.env.VITE_API_BASE_URL as string | undefined) ?? "/api/v1";

export function createApiClient(options: ApiClientOptions = {}) {
  const baseUrl = (options.baseUrl ?? defaultBaseUrl).replace(/\/$/, "");
  const fetchImpl = options.fetchImpl ?? fetch;

  async function request<T>(path: string, init: RequestInit = {}): Promise<T> {
    const response = await fetchImpl(`${baseUrl}/${path.replace(/^\//, "")}`, {
      ...init,
      headers: {
        Accept: "application/json",
        ...(init.body ? { "Content-Type": "application/json" } : {}),
        ...init.headers
      }
    });
    const payload = await response.json();
    if (!response.ok) {
      const errorPayload = payload as ApiError;
      throw new ApiRequestError(response.status, errorPayload);
    }
    return payload as T;
  }

  return {
    get: <T>(path: string) => request<T>(path),
    post: <T>(path: string, body: unknown) =>
      request<T>(path, { method: "POST", body: JSON.stringify(body) })
  };
}

export const api = createApiClient();
