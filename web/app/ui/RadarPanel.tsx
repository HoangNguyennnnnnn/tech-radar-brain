"use client";
import { BrowsePanel } from "./BrowsePanel";

// Radar = duyệt kho tech-radar (repo/paper/công nghệ mới đã gom theo chủ đề). Dùng lại BrowsePanel
// với vault="radar" → route /api/pages tự lọc "Radar — …" (bỏ trang "(chi tiết)").
export function RadarPanel() {
  return <BrowsePanel vault="radar" />;
}
