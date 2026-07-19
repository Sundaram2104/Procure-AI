import { NextResponse } from "next/server";
import type { NextRequest } from "next/server";

/**
 * Placeholder middleware for Milestone 0 — passes every request through
 * unchanged. Milestone 1 will add a session check here that redirects
 * unauthenticated users away from dashboard routes to /login.
 */
export function middleware(_request: NextRequest) {
  return NextResponse.next();
}

export const config = {
  matcher: [],
};
