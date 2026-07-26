import "./globals.css";
import type { Metadata } from "next";
import type { ReactNode } from "react";
import { LangProvider } from "./ui/LangProvider";

export const metadata: Metadata = {
  title: "Bộ Não — Control Panel",
  description: "Mặt tiền web cục bộ cho Bộ Não Thứ Hai (LLM-Wiki)",
};

// Set theme trước khi paint để tránh nháy sáng/tối (đọc localStorage, fallback prefers-color-scheme).
const themeInit = `(function(){try{
  var t=localStorage.getItem('sb-theme');
  if(!t){t=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';}
  document.documentElement.setAttribute('data-theme',t);
}catch(e){}})();`;

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    // suppressHydrationWarning: script trên tự set data-theme lên <html> TRƯỚC khi React hydrate →
    // React sẽ cảnh báo "attributes didn't match". Cờ này báo React bỏ qua đúng element này (chuẩn).
    <html lang="vi" suppressHydrationWarning>
      <body suppressHydrationWarning>
        <script dangerouslySetInnerHTML={{ __html: themeInit }} />
        <LangProvider>{children}</LangProvider>
      </body>
    </html>
  );
}
