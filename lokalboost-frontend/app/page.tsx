"use client";

import { useState } from "react";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Store, MessageSquare, FileText, Clock, Star, TrendingUp } from "lucide-react";
import { formatDateTime } from "@/lib/utils";

// Mock data - akan diganti dengan real API call
const mockStats = {
  totalBusinesses: 5,
  totalReviews: 8,
  pendingReplies: 3,
  pendingPosts: 3,
};

const mockRecentReviews = [
  {
    id: 1,
    business: "Kopi Senja",
    reviewer: "Budi Santoso",
    rating: 2,
    text: "Kemarin dateng jam 7 malam, ternyata es kopinya habis...",
    sentiment: "Negatif",
    created_at: new Date(Date.now() - 86400000).toISOString(),
  },
  {
    id: 2,
    business: "Salon Cantik Bunda",
    reviewer: "Maya Kusuma",
    rating: 3,
    text: "Hasilnya sih oke, tapi nunggu antriannya lama banget...",
    sentiment: "Campuran",
    created_at: new Date(Date.now() - 345600000).toISOString(),
  },
];

export default function DashboardPage() {
  const [stats] = useState(mockStats);
  const [recentReviews] = useState(mockRecentReviews);

  return (
    <div className="space-y-6">
      {/* Page Title */}
      <div>
        <h1 className="text-3xl font-bold text-gray-900">Dashboard</h1>
        <p className="mt-2 text-gray-600">
          Ringkasan aktivitas pemasaran digital UMKM Anda
        </p>
      </div>

      {/* Stats Cards */}
      <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-4">
        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Total Bisnis</CardTitle>
            <Store className="h-4 w-4 text-gray-500" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{stats.totalBusinesses}</div>
            <p className="text-xs text-gray-500">UMKM terdaftar</p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Total Ulasan</CardTitle>
            <MessageSquare className="h-4 w-4 text-gray-500" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{stats.totalReviews}</div>
            <p className="text-xs text-gray-500">Ulasan pelanggan</p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Perlu Dibalas</CardTitle>
            <Clock className="h-4 w-4 text-orange-500" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold text-orange-600">
              {stats.pendingReplies}
            </div>
            <p className="text-xs text-gray-500">Ulasan menunggu balasan</p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Draft Konten</CardTitle>
            <FileText className="h-4 w-4 text-blue-500" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold text-blue-600">
              {stats.pendingPosts}
            </div>
            <p className="text-xs text-gray-500">Menunggu persetujuan</p>
          </CardContent>
        </Card>
      </div>

      {/* Recent Reviews */}
      <Card>
        <CardHeader>
          <CardTitle>Ulasan Terbaru</CardTitle>
          <CardDescription>
            Ulasan pelanggan yang perlu perhatian Anda
          </CardDescription>
        </CardHeader>
        <CardContent>
          <div className="space-y-4">
            {recentReviews.map((review) => (
              <div
                key={review.id}
                className="flex items-start gap-4 rounded-lg border p-4"
              >
                <div className="flex-1">
                  <div className="flex items-center gap-2">
                    <h4 className="font-semibold">{review.business}</h4>
                    <span
                      className={`rounded-full px-2 py-1 text-xs font-medium ${
                        review.sentiment === "Negatif"
                          ? "bg-red-100 text-red-700"
                          : review.sentiment === "Positif"
                          ? "bg-green-100 text-green-700"
                          : "bg-yellow-100 text-yellow-700"
                      }`}
                    >
                      {review.sentiment}
                    </span>
                  </div>
                  <div className="mt-1 flex items-center gap-2 text-sm text-gray-600">
                    <span>{review.reviewer}</span>
                    <span>•</span>
                    <div className="flex items-center">
                      <Star className="h-4 w-4 fill-yellow-400 text-yellow-400" />
                      <span className="ml-1">{review.rating}</span>
                    </div>
                    <span>•</span>
                    <span>{formatDateTime(review.created_at)}</span>
                  </div>
                  <p className="mt-2 text-sm text-gray-700">{review.text}</p>
                </div>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>

      {/* Quick Actions */}
      <Card>
        <CardHeader>
          <CardTitle>Aksi Cepat</CardTitle>
          <CardDescription>
            Mulai buat konten atau balas ulasan
          </CardDescription>
        </CardHeader>
        <CardContent>
          <div className="grid gap-4 md:grid-cols-2">
            <a
              href="/content"
              className="flex items-center gap-4 rounded-lg border p-4 transition-colors hover:bg-gray-50"
            >
              <div className="rounded-lg bg-blue-100 p-3">
                <TrendingUp className="h-6 w-6 text-blue-600" />
              </div>
              <div>
                <h4 className="font-semibold">Buat Konten Media Sosial</h4>
                <p className="text-sm text-gray-600">
                  Generate caption untuk promo Anda
                </p>
              </div>
            </a>

            <a
              href="/reviews"
              className="flex items-center gap-4 rounded-lg border p-4 transition-colors hover:bg-gray-50"
            >
              <div className="rounded-lg bg-green-100 p-3">
                <MessageSquare className="h-6 w-6 text-green-600" />
              </div>
              <div>
                <h4 className="font-semibold">Kelola Ulasan</h4>
                <p className="text-sm text-gray-600">
                  Balas ulasan dengan bantuan AI
                </p>
              </div>
            </a>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
