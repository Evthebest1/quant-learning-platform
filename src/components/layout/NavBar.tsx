import Link from "next/link";
import { logout } from "@/app/login/actions";

const links = [
  { href: "/roadmap", label: "Roadmap" },
  { href: "/articles", label: "Articles" },
  { href: "/practice", label: "Practice" },
  { href: "/vault", label: "Vault" },
  { href: "/progress", label: "Progress" },
];

export function NavBar() {
  return (
    <header className="border-b border-border bg-surface">
      <div className="mx-auto flex max-w-6xl flex-wrap items-center justify-between gap-y-2 px-4 py-3">
        <Link
          href="/roadmap"
          className="font-mono text-xs uppercase tracking-widest text-accent"
        >
          Quant Desk
        </Link>
        <nav className="flex flex-wrap items-center gap-1">
          {links.map((link) => (
            <Link
              key={link.href}
              href={link.href}
              className="px-2.5 py-1.5 text-sm text-muted transition hover:text-foreground sm:px-3"
            >
              {link.label}
            </Link>
          ))}
          <form action={logout}>
            <button
              type="submit"
              className="px-2.5 py-1.5 text-sm text-muted transition hover:text-danger sm:px-3"
            >
              Logout
            </button>
          </form>
        </nav>
      </div>
    </header>
  );
}
