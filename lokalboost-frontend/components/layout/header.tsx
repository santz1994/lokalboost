"use client";

import { Bell, User } from "lucide-react";
import { Button } from "@/components/ui/button";

export function Header() {
  return (
    <header className="sticky top-0 z-10 flex h-16 items-center justify-between border-b bg-white px-6" suppressHydrationWarning>
      <div suppressHydrationWarning>
        <h2 className="text-xl font-semibold text-gray-900">
          Selamat Datang! 👋
        </h2>
        <p className="text-sm text-gray-500">
          Kelola pemasaran digital UMKM Anda dengan mudah
        </p>
      </div>

      <div className="flex items-center gap-4" suppressHydrationWarning>
        {/* Notifications */}
        <Button variant="ghost" size="sm" className="relative">
          <Bell className="h-5 w-5" />
          <span className="absolute right-1 top-1 h-2 w-2 rounded-full bg-red-500"></span>
        </Button>

        {/* User Menu */}
        <Button variant="ghost" size="sm" className="flex items-center gap-2">
          <User className="h-5 w-5" />
          <span className="text-sm font-medium">Admin</span>
        </Button>
      </div>
    </header>
  );
}
