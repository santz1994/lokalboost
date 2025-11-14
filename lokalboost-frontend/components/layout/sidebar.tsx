"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { Home, FileText, MessageSquare, Settings, Sparkles } from "lucide-react";
import { cn } from "@/lib/utils";

const navigation = [
  { name: "Dashboard", href: "/", icon: Home },
  { name: "Buat Konten", href: "/content", icon: Sparkles },
  { name: "Kelola Ulasan", href: "/reviews", icon: MessageSquare },
  { name: "Postingan", href: "/posts", icon: FileText },
  { name: "Pengaturan", href: "/settings", icon: Settings },
];

export default function Sidebar() {
  const pathname = usePathname();

  return (
    <div className="flex h-screen w-64 flex-col bg-gray-900" suppressHydrationWarning>
      {/* Logo */}
      <div className="flex h-16 items-center px-6" suppressHydrationWarning>
        <h1 className="text-xl font-bold text-white">
          LokalBoost AI
        </h1>
      </div>

      {/* Navigation */}
      <nav className="flex-1 space-y-1 px-3 py-4">
        {navigation.map((item) => {
          const isActive = pathname === item.href;
          return (
            <Link
              key={item.name}
              href={item.href}
              className={cn(
                "flex items-center gap-3 rounded-lg px-3 py-2 text-sm font-medium transition-colors",
                isActive
                  ? "bg-gray-800 text-white"
                  : "text-gray-400 hover:bg-gray-800 hover:text-white"
              )}
            >
              <item.icon className="h-5 w-5" />
              {item.name}
            </Link>
          );
        })}
      </nav>

      {/* Footer */}
      <div className="border-t border-gray-800 p-4">
        <div className="text-xs text-gray-500">
          <p>Asisten Pemasaran Digital</p>
          <p className="mt-1">untuk UMKM Indonesia</p>
        </div>
      </div>
    </div>
  );
}
