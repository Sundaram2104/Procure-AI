/**
 * The single wrapper around every call from Next.js to the FastAPI backend.
 *
 * Per the Milestone 0 architecture rule, this is the ONLY place the frontend
 * talks to the backend — no business logic lives in Next.js API routes.
 * Milestone 1 will extend this to attach the current Supabase session's JWT
 * as an Authorization header on every request.
 */

const API_URL = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

export async function apiFetch<T>(
  path: string,
  options: RequestInit = {},
): Promise<T> {
  const response = await fetch(`${API_URL}${path}`, {
    ...options,
    headers: {
      "Content-Type": "application/json",
      ...options.headers,
    },
  });

  if (!response.ok) {
    throw new Error(`API request to ${path} failed with status ${response.status}`);
  }

  return response.json() as Promise<T>;
}
