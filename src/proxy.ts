import { NextResponse, type NextRequest } from "next/server";
import { VISITOR_COOKIE } from "@/lib/visitor-cookie";

export const config = {
  // Everything except build assets. (A file-extension exclusion here got its
  // escaped dot mangled by the build and skipped every page.)
  matcher: ["/((?!_next/|favicon.ico).*)"],
};

const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/;

// Every browser gets an anonymous id on its first visit; all progress is keyed
// by it. Re-sent each request so it never expires while the site is in use.
export function proxy(request: NextRequest) {
  const existing = request.cookies.get(VISITOR_COOKIE)?.value;
  const id = existing && UUID.test(existing) ? existing : crypto.randomUUID();
  // Forward the id on this same request so a first-time page render sees it.
  request.cookies.set(VISITOR_COOKIE, id);
  const response = NextResponse.next({ request: { headers: request.headers } });
  response.cookies.set(VISITOR_COOKIE, id, {
    httpOnly: true,
    secure: process.env.NODE_ENV === "production",
    sameSite: "lax",
    path: "/",
    maxAge: 60 * 60 * 24 * 400,
  });
  return response;
}
