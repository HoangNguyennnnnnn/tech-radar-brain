"use client";
import { createContext, useContext, useEffect, useState, type ReactNode } from "react";
import { type Lang, translate } from "@/lib/i18n";

type Ctx = {
  lang: Lang;
  setLang: (l: Lang) => void;
  t: (k: string, v?: Record<string, string | number>) => string;
};

const LangCtx = createContext<Ctx>({ lang: "vi", setLang: () => {}, t: (k) => k });

export function useLang() {
  return useContext(LangCtx);
}

export function LangProvider({ children }: { children: ReactNode }) {
  const [lang, setLangState] = useState<Lang>("vi");

  useEffect(() => {
    try {
      const saved = localStorage.getItem("sb-lang") as Lang | null;
      if (saved === "vi" || saved === "en" || saved === "ja") setLangState(saved);
    } catch {
      /* ignore */
    }
  }, []);

  const setLang = (l: Lang) => {
    setLangState(l);
    try {
      localStorage.setItem("sb-lang", l);
    } catch {
      /* ignore */
    }
  };

  const t = (k: string, v?: Record<string, string | number>) => translate(lang, k, v);

  return <LangCtx.Provider value={{ lang, setLang, t }}>{children}</LangCtx.Provider>;
}
