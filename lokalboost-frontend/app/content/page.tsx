"use client";

import { useState } from "react";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { Textarea } from "@/components/ui/textarea";
import { Button } from "@/components/ui/button";
import { Sparkles, Copy, CheckCircle2, Loader2 } from "lucide-react";
import { contentAPI } from "@/lib/api/services";
import type { ContentDraft } from "@/lib/api/types";

export default function ContentPage() {
  const [loading, setLoading] = useState(false);
  const [drafts, setDrafts] = useState<ContentDraft[]>([]);
  const [copiedIndex, setCopiedIndex] = useState<number | null>(null);
  const [formData, setFormData] = useState({
    business_name: "",
    business_type: "",
    business_location: "",
    promo_detail: "",
    target_audience: "",
    tone: "Antusias",
  });

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setDrafts([]);

    try {
      const response = await contentAPI.generate(formData);
      setDrafts(response.drafts);
    } catch (error) {
      console.error("Error generating content:", error);
      alert("Gagal membuat konten. Pastikan API backend sudah berjalan.");
    } finally {
      setLoading(false);
    }
  };

  const handleCopy = async (text: string, index: number) => {
    await navigator.clipboard.writeText(text);
    setCopiedIndex(index);
    setTimeout(() => setCopiedIndex(null), 2000);
  };

  return (
    <div className="space-y-6">
      {/* Page Header */}
      <div>
        <h1 className="text-3xl font-bold text-gray-900">Buat Konten Media Sosial</h1>
        <p className="mt-2 text-gray-600">
          AI akan membuatkan caption untuk Instagram, Facebook, dan Twitter
        </p>
      </div>

      <div className="grid gap-6 lg:grid-cols-2">
        {/* Input Form */}
        <Card>
          <CardHeader>
            <CardTitle>Informasi Promo</CardTitle>
            <CardDescription>
              Isi detail promo Anda, AI akan generate caption yang menarik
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
                  Jenis Bisnis <span className="text-red-500">*</span>
                </label>
                <Input
                  placeholder="Contoh: Kedai Kopi"
                  value={formData.business_type}
                  onChange={(e) =>
                    setFormData({ ...formData, business_type: e.target.value })
                  }
                  required
                />
              </div>

              <div>
                <label className="mb-2 block text-sm font-semibold text-gray-900">
                  Lokasi <span className="text-red-500">*</span>
                </label>
                <Input
                  placeholder="Contoh: Bandung"
                  value={formData.business_location}
                  onChange={(e) =>
                    setFormData({ ...formData, business_location: e.target.value })
                  }
                  required
                />
              </div>

              <div>
                <label className="mb-2 block text-sm font-semibold text-gray-900">
                  Detail Promo <span className="text-red-500">*</span>
                </label>
                <Textarea
                  placeholder="Contoh: Diskon 50% untuk semua menu kopi susu selama weekend"
                  value={formData.promo_detail}
                  onChange={(e) =>
                    setFormData({ ...formData, promo_detail: e.target.value })
                  }
                  rows={3}
                  required
                />
              </div>

              <div>
                <label className="mb-2 block text-sm font-semibold text-gray-900">
                  Target Audience <span className="text-red-500">*</span>
                </label>
                <Input
                  placeholder="Contoh: Mahasiswa dan pekerja kantoran"
                  value={formData.target_audience}
                  onChange={(e) =>
                    setFormData({ ...formData, target_audience: e.target.value })
                  }
                  required
                />
              </div>

              <div>
                <label className="mb-2 block text-sm font-semibold text-gray-900">
                  Tone / Gaya Bahasa <span className="text-red-500">*</span>
                </label>
                <select
                  className="flex h-10 w-full rounded-md border-2 border-gray-300 bg-white px-3 py-2 text-sm text-gray-900 focus:border-blue-500 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-1"
                  value={formData.tone}
                  onChange={(e) =>
                    setFormData({ ...formData, tone: e.target.value })
                  }
                >
                  <option value="Antusias">Antusias</option>
                  <option value="Profesional">Profesional</option>
                  <option value="Ramah">Ramah</option>
                  <option value="Formal">Formal</option>
                  <option value="Santai">Santai</option>
                </select>
              </div>

              <Button
                type="submit"
                className="w-full"
                disabled={loading}
              >
                {loading ? (
                  <>
                    <Loader2 className="mr-2 h-4 w-4 animate-spin" />
                    Sedang membuat...
                  </>
                ) : (
                  <>
                    <Sparkles className="mr-2 h-4 w-4" />
                    Generate Konten AI
                  </>
                )}
              </Button>
            </form>
          </CardContent>
        </Card>

        {/* Results */}
        <div className="space-y-4">
          {(!drafts || drafts.length === 0) && !loading && (
            <Card>
              <CardContent className="flex h-full min-h-[400px] items-center justify-center">
                <div className="text-center text-gray-400">
                  <Sparkles className="mx-auto h-12 w-12 mb-4" />
                  <p>Draft konten akan muncul di sini</p>
                  <p className="text-sm mt-2">Isi form dan klik Generate</p>
                </div>
              </CardContent>
            </Card>
          )}

          {loading && (
            <Card>
              <CardContent className="flex h-full min-h-[400px] items-center justify-center">
                <div className="text-center">
                  <Loader2 className="mx-auto h-12 w-12 animate-spin text-blue-600" />
                  <p className="mt-4 text-gray-600">AI sedang membuat konten...</p>
                </div>
              </CardContent>
            </Card>
          )}

          {drafts && drafts.map((draft, index) => (
            <Card key={index}>
              <CardHeader>
                <div className="flex items-center justify-between">
                  <div>
                    <CardTitle className="text-lg">{draft.platform}</CardTitle>
                    <CardDescription>Draft caption siap pakai</CardDescription>
                  </div>
                  <Button
                    variant="outline"
                    size="sm"
                    onClick={() => handleCopy(draft.caption, index)}
                  >
                    {copiedIndex === index ? (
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
                <div className="whitespace-pre-wrap text-sm text-gray-700">
                  {draft.caption}
                </div>
              </CardContent>
            </Card>
          ))}
        </div>
      </div>
    </div>
  );
}
