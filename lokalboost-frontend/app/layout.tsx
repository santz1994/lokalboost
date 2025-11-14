import type { Metadata } from "next";
import { Inter } from "next/font/google";
import "./globals.css";
import Sidebar from "@/components/layout/sidebar";
import { Header } from "@/components/layout/header";

const inter = Inter({ subsets: ["latin"] });

export const metadata: Metadata = {
  title: "LokalBoost AI - Asisten Pemasaran Digital UMKM",
  description: "Platform AI untuk membantu UMKM mengelola pemasaran digital dengan mudah",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="id" suppressHydrationWarning>
      <body className={inter.className} suppressHydrationWarning>
        <div className="flex h-screen overflow-hidden bg-gray-50" suppressHydrationWarning>
          {/* Sidebar */}
          <Sidebar />
          
          {/* Main Content */}
          <div className="flex flex-1 flex-col overflow-hidden" suppressHydrationWarning>
            <Header />
            <main className="flex-1 overflow-y-auto p-6" suppressHydrationWarning>
              {children}
            </main>
          </div>
        </div>
      </body>
    </html>
  );
}
