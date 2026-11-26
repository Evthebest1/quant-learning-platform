import "server-only";
import { cookies } from "next/headers";
import { VISITOR_COOKIE } from "@/lib/visitor-cookie";

// The anonymous per-browser id set by src/proxy.ts.
export async function getVisitorId(): Promise<string> {
  const id = (await cookies()).get(VISITOR_COOKIE)?.value;
  if (!id) throw new Error("Missing visitor id cookie (proxy did not run)");
  return id;
}
