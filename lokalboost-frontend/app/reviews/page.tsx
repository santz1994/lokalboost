"use client";

import { useState } from "react";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { Textarea } from "@/components/ui/textarea";
import { Button } from "@/components/ui/button";
import { Sparkles, Star, Copy, CheckCircle2, Loader2 } from "lucide-react";
import { reviewAPI } from "@/lib/api/services";

export default function ReviewsPage() {
  const [loading, setLoading] = useState(false);
  const [reply, setReply] = useState<{sentiment: string; keywords: string[]; draft_reply: string} | null>(null);
  const [copied, setCopied] = useState(false);
  const [formData, setFormData] = useState({
    business_name: "",
    reviewer_name: "",
    rating: 5,
    review_text: "",
  });

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setReply(null);

    try {
      const response = await reviewAPI.generateReply(formData);
      setReply(response);
    } catch (error) {
      console.error("Error generating reply:", error);
      alert("Gagal membuat balasan. Pastikan API backend sudah berjalan.");
    } finally {
      setLoading(false);
    }
  };

  const handleCopy = async () => {
    if (reply) {
      await navigator.clipboard.writeText(reply.draft_reply);
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    }
  };

  return (
    <div className="space-y-6">
      {/* Page Header */}
      <div>
        <h1 className="text-3xl font-bold text-gray-900">Kelola Ulasan</h1>
        <p className="mt-2 text-gray-600">
          AI akan membantu Anda membuat balasan yang profesional dan empatik
        </p>
      </div>

      <div className="grid gap-6 lg:grid-cols-2">
        {/* Input Form */}
        <Card>
          <CardHeader>
            <CardTitle>Ulasan Pelanggan</CardTitle>
            <CardDescription>
              Masukkan ulasan dari Google Maps atau platform lain
            </CardDescription>
          </CardHeader>
          <CardContent>
            <form onSubmit={handleSubmit} className="space-y-4">
              <div>
                <label className="mb-2 block text-sm font-semibold text-gray-900">
                  Nama Bisnis <span className="text-red-500">*</span>
                </label>
                <Input
                  placeholder="Contoh: Kopi Senja"
                  value={formData.business_name}
                  onChange={(e) =>
                    setFormData({ ...formData, business_name: e.target.value })
                  }
                  required
                />
              </div>

              <div>
                <label className="mb-2 block text-sm font-semibold text-gray-900">
                  Nama Reviewer <span className="text-red-500">*</span>
                </label>
                <Input
                  placeholder="Contoh: Budi Santoso"
                  value={formData.reviewer_name}
                  onChange={(e) =>
                    setFormData({ ...formData, reviewer_name: e.target.value })
                  }
                  required
                />
              </div>

              <div>
                <label className="mb-2 block text-sm font-semibold text-gray-900">
                  Rating (1-5 Bintang) <span className="text-red-500">*</span>
                </label>
                <div className="flex items-center gap-2">
                  <select
                    className="flex h-10 w-full rounded-md border-2 border-gray-300 bg-white px-3 py-2 text-sm text-gray-900 focus:border-blue-500 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-1"
                    value={formData.rating}
                    onChange={(e) =>
                      setFormData({ ...formData, rating: parseInt(e.target.value) })
                    }
                  >
                    {[1, 2, 3, 4, 5].map((num) => (
                      <option key={num} value={num}>
                        {num} Bintang
                      </option>
                    ))}
                  </select>
                  <div className="flex">
                    {Array.from({ length: formData.rating }).map((_, i) => (
                      <Star
                        key={i}
                        className="h-5 w-5 fill-yellow-400 text-yellow-400"
                      />
                    ))}
                  </div>
                </div>
              </div>

              <div>
                <label className="mb-2 block text-sm font-semibold text-gray-900">
                  Teks Ulasan <span className="text-red-500">*</span>
                </label>
                <Textarea
                  placeholder="Contoh: Pelayanannya lama banget, kecewa..."
                  value={formData.review_text}
                  onChange={(e) =>
                    setFormData({ ...formData, review_text: e.target.value })
                  }
                  rows={6}
                  required
                />
              </div>

              <Button
                type="submit"
                className="w-full"
                disabled={loading}
              >
                {loading ? (
                  <>
                    <Loader2 className="mr-2 h-4 w-4 animate-spin" />
                    Sedang menganalisis...
                  </>
                ) : (
                  <>
                    <Sparkles className="mr-2 h-4 w-4" />
                    Generate Balasan AI
                  </>
                )}
              </Button>
            </form>
          </CardContent>
        </Card>

        {/* Results */}
        <div className="space-y-4">
          {!reply && !loading && (
            <Card>
              <CardContent className="flex h-full min-h-[400px] items-center justify-center">
                <div className="text-center text-gray-400">
                  <Sparkles className="mx-auto h-12 w-12 mb-4" />
                  <p>Draft balasan akan muncul di sini</p>
                  <p className="text-sm mt-2">Masukkan ulasan dan klik Generate</p>
                </div>
              </CardContent>
            </Card>
          )}

          {loading && (
            <Card>
              <CardContent className="flex h-full min-h-[400px] items-center justify-center">
                <div className="text-center">
                  <Loader2 className="mx-auto h-12 w-12 animate-spin text-blue-600" />
                  <p className="mt-4 text-gray-600">AI sedang menganalisis ulasan...</p>
                </div>
              </CardContent>
            </Card>
          )}

          {reply && (
            <>
              {/* Sentiment Analysis */}
              <Card>
                <CardHeader>
                  <CardTitle className="text-lg">Analisis Sentimen</CardTitle>
                </CardHeader>
                <CardContent>
                  <div className="space-y-3">
                    <div>
                      <span className="text-sm font-medium text-gray-700">Sentimen:</span>
                      <span
                        className={`ml-2 rounded-full px-3 py-1 text-sm font-medium ${
                          reply.sentiment === "Negatif"
                            ? "bg-red-100 text-red-700"
                            : reply.sentiment === "Positif"
                            ? "bg-green-100 text-green-700"
                            : "bg-yellow-100 text-yellow-700"
                        }`}
                      >
                        {reply.sentiment}
                      </span>
                    </div>
                    <div>
                      <span className="text-sm font-medium text-gray-700">Kata Kunci:</span>
                      <div className="mt-2 flex flex-wrap gap-2">
                        {reply.keywords && reply.keywords.length > 0 ? (
                          reply.keywords.map((keyword, i) => (
                            <span
                              key={i}
                              className="rounded-md bg-gray-100 px-2 py-1 text-xs text-gray-700"
                            >
                              {keyword}
                            </span>
                          ))
                        ) : (
                          <span className="text-sm text-gray-500">Tidak ada kata kunci</span>
                        )}
                      </div>
                    </div>
                  </div>
                </CardContent>
              </Card>

              {/* Draft Reply */}
              <Card>
                <CardHeader>
                  <div className="flex items-center justify-between">
                    <div>
                      <CardTitle className="text-lg">Draft Balasan</CardTitle>
                      <CardDescription>Balasan profesional siap kirim</CardDescription>
                    </div>
                    <Button
                      variant="outline"
                      size="sm"
                      onClick={handleCopy}
                    >
                      {copied ? (
                        <>
                          <CheckCircle2 className="mr-2 h-4 w-4 text-green-600" />
                          Tersalin
                        </>
                      ) : (
                        <>
                          <Copy className="mr-2 h-4 w-4" />
                          Salin
                        </>
                      )}
                    </Button>
                  </div>
                </CardHeader>
                <CardContent>
                  <div className="whitespace-pre-wrap rounded-lg bg-gray-50 p-4 text-sm text-gray-700">
                    {reply.draft_reply}
                  </div>
                </CardContent>
              </Card>
            </>
          )}
        </div>
      </div>
    </div>
  );
}
