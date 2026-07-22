"use client";
import { useEffect, useRef, useState } from "react";
import { api, type VaultKey } from "@/lib/api";
import { useLang } from "./LangProvider";

type N = { id: string; x: number; y: number; vx: number; vy: number; deg: number };

export function GraphView({ vault, onOpen }: { vault: VaultKey; onOpen: (t: string) => void }) {
  const wrapRef = useRef<HTMLDivElement>(null);
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const stateRef = useRef<any>(null);
  const { t } = useLang();
  const [loading, setLoading] = useState(true);
  const [counts, setCounts] = useState({ n: 0, e: 0 });

  useEffect(() => {
    let alive = true;
    setLoading(true);
    (async () => {
      const g = await api.graph(vault);
      if (!alive) return;
      setCounts({ n: g.nodes.length, e: g.edges.length });
      setLoading(false);
      initSim(g);
    })();
    return () => {
      alive = false;
      const st = stateRef.current;
      if (st) {
        st.stop = true;
        st.cleanup?.();
      }
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [vault]);

  function css(v: string): string {
    return getComputedStyle(document.documentElement).getPropertyValue(v).trim() || "#888";
  }

  function initSim(g: { nodes: any[]; edges: any[] }) {
    const canvas = canvasRef.current;
    const wrap = wrapRef.current;
    if (!canvas || !wrap) return;
    const prev = stateRef.current;
    if (prev) {
      prev.stop = true;
      prev.cleanup?.();
    }

    const idx = new Map<string, number>();
    const nodes: N[] = g.nodes.map((n: any, i: number) => {
      idx.set(n.id, i);
      const a = (i / Math.max(g.nodes.length, 1)) * Math.PI * 2;
      return {
        id: n.id, deg: n.deg || 0,
        x: Math.cos(a) * 220 + (Math.random() - 0.5) * 60,
        y: Math.sin(a) * 220 + (Math.random() - 0.5) * 60,
        vx: 0, vy: 0,
      };
    });
    const edges = g.edges
      .map((e: any) => [idx.get(e.source), idx.get(e.target)])
      .filter((e: any[]) => e[0] != null && e[1] != null) as [number, number][];

    const cam = { x: 0, y: 0, scale: nodes.length > 150 ? 0.6 : 1 };
    let alpha = 1;
    const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
    const st: any = { nodes, edges, cam, hover: -1, stop: false, drag: false, dragNode: -1, dragVel: { x: 0, y: 0 }, down: { x: 0, y: 0 }, last: { x: 0, y: 0 } };
    stateRef.current = st;

    function resize() {
      const dpr = Math.min(devicePixelRatio || 1, 2);
      st.w = wrap!.clientWidth;
      st.h = wrap!.clientHeight;
      st.dpr = dpr;
      canvas!.width = st.w * dpr;
      canvas!.height = st.h * dpr;
      canvas!.style.width = st.w + "px";
      canvas!.style.height = st.h + "px";
    }
    resize();
    const ro = new ResizeObserver(resize);
    ro.observe(wrap);

    function tick() {
      if (st.stop) return;
      if (alpha > 0.02) {
        const rep = 2000;
        for (let i = 0; i < nodes.length; i++) {
          for (let j = i + 1; j < nodes.length; j++) {
            const dx = nodes[i].x - nodes[j].x;
            const dy = nodes[i].y - nodes[j].y;
            const d2 = dx * dx + dy * dy + 0.01;
            const d = Math.sqrt(d2);
            const f = rep / d2;
            const fx = (dx / d) * f;
            const fy = (dy / d) * f;
            nodes[i].vx += fx; nodes[i].vy += fy;
            nodes[j].vx -= fx; nodes[j].vy -= fy;
          }
        }
        for (const [a, b] of edges) {
          const dx = nodes[b].x - nodes[a].x;
          const dy = nodes[b].y - nodes[a].y;
          const d = Math.sqrt(dx * dx + dy * dy) + 0.01;
          const f = (d - 80) * 0.015;
          const fx = (dx / d) * f;
          const fy = (dy / d) * f;
          nodes[a].vx += fx; nodes[a].vy += fy;
          nodes[b].vx -= fx; nodes[b].vy -= fy;
        }
        for (const n of nodes) {
          n.vx += -n.x * 0.0022;
          n.vy += -n.y * 0.0022;
          n.x += n.vx * alpha;
          n.y += n.vy * alpha;
          n.vx *= 0.85;
          n.vy *= 0.85;
        }
        alpha *= reduced ? 0.4 : 0.986;
      }
      draw();
      requestAnimationFrame(tick);
    }

    function draw() {
      const ctx = canvas!.getContext("2d")!;
      ctx.setTransform(st.dpr, 0, 0, st.dpr, 0, 0);
      ctx.clearRect(0, 0, st.w, st.h);
      ctx.save();
      ctx.translate(st.w / 2 + cam.x, st.h / 2 + cam.y);
      ctx.scale(cam.scale, cam.scale);

      const acc = css("--accent");
      const faint = css("--faint");
      const ink = css("--ink");
      const line = css("--line-strong");
      const hi = st.hover;
      const nb = new Set<number>();
      if (hi >= 0) for (const [a, b] of edges) { if (a === hi) nb.add(b); if (b === hi) nb.add(a); }

      ctx.strokeStyle = line;
      ctx.lineWidth = 1.3;
      ctx.globalAlpha = 0.5;
      ctx.beginPath();
      for (const [a, b] of edges) {
        ctx.moveTo(nodes[a].x, nodes[a].y);
        ctx.lineTo(nodes[b].x, nodes[b].y);
      }
      ctx.stroke();
      // Cạnh nối node đang hover → đậm + màu accent để dễ nhìn quan hệ.
      if (hi >= 0) {
        ctx.strokeStyle = acc;
        ctx.lineWidth = 2.2;
        ctx.globalAlpha = 0.9;
        ctx.beginPath();
        for (const [a, b] of edges) {
          if (a === hi || b === hi) {
            ctx.moveTo(nodes[a].x, nodes[a].y);
            ctx.lineTo(nodes[b].x, nodes[b].y);
          }
        }
        ctx.stroke();
      }
      ctx.globalAlpha = 1;

      for (let i = 0; i < nodes.length; i++) {
        const n = nodes[i];
        const r = 4.5 + Math.min(n.deg, 14) * 1.05;
        ctx.beginPath();
        ctx.arc(n.x, n.y, r, 0, Math.PI * 2);
        ctx.fillStyle = i === hi || nb.has(i) ? acc : faint;
        ctx.globalAlpha = hi >= 0 && i !== hi && !nb.has(i) ? 0.3 : 1;
        ctx.fill();
      }
      ctx.globalAlpha = 1;

      ctx.fillStyle = ink;
      ctx.font = "12px ui-sans-serif, system-ui, sans-serif";
      for (let i = 0; i < nodes.length; i++) {
        const n = nodes[i];
        if (i === hi || nb.has(i) || n.deg >= 5) {
          ctx.globalAlpha = i === hi ? 1 : 0.72;
          const label = n.id.length > 28 ? n.id.slice(0, 28) + "…" : n.id;
          ctx.fillText(label, n.x + 7, n.y + 3);
        }
      }
      ctx.globalAlpha = 1;
      ctx.restore();
    }

    function toWorld(px: number, py: number) {
      return { x: (px - st.w / 2 - cam.x) / cam.scale, y: (py - st.h / 2 - cam.y) / cam.scale };
    }
    function nodeAt(px: number, py: number) {
      const p = toWorld(px, py);
      let best = -1;
      let bd = 1e9;
      for (let i = 0; i < nodes.length; i++) {
        const dx = nodes[i].x - p.x;
        const dy = nodes[i].y - p.y;
        const d = dx * dx + dy * dy;
        const r = 4.5 + Math.min(nodes[i].deg, 14) * 1.05 + 6;
        if (d < r * r && d < bd) { bd = d; best = i; }
      }
      return best;
    }
    function pos(e: MouseEvent) {
      const rect = canvas!.getBoundingClientRect();
      return { x: e.clientX - rect.left, y: e.clientY - rect.top };
    }
    const onMove = (e: MouseEvent) => {
      const p = pos(e);
      if (st.dragNode >= 0) {
        // KÉO node (như Obsidian): node bám chuột, hàng xóm tự sắp lại nhờ hâm nóng alpha.
        const w = toWorld(p.x, p.y);
        // Ghi VẬN TỐC kéo (EMA cho mượt) → thả ra node bay tiếp theo đà (động năng).
        st.dragVel.x = 0.6 * (w.x - nodes[st.dragNode].x) + 0.4 * st.dragVel.x;
        st.dragVel.y = 0.6 * (w.y - nodes[st.dragNode].y) + 0.4 * st.dragVel.y;
        nodes[st.dragNode].x = w.x;
        nodes[st.dragNode].y = w.y;
        nodes[st.dragNode].vx = 0;
        nodes[st.dragNode].vy = 0;
        alpha = Math.max(alpha, 0.3);
        canvas!.style.cursor = "grabbing";
        return;
      }
      if (st.drag) {
        cam.x += p.x - st.last.x;
        cam.y += p.y - st.last.y;
        st.last = p;
        canvas!.style.cursor = "grabbing";
        return;
      }
      st.hover = nodeAt(p.x, p.y);
      canvas!.style.cursor = st.hover >= 0 ? "pointer" : "grab";
    };
    const onDown = (e: MouseEvent) => {
      const p = pos(e);
      st.down = p;
      st.last = p;
      st.dragVel = { x: 0, y: 0 };
      const h = nodeAt(p.x, p.y);
      if (h >= 0) st.dragNode = h;         // trúng node → kéo node
      else st.drag = true;                 // trúng nền → pan camera
    };
    const onUp = (e: MouseEvent) => {
      const p = pos(e);
      const moved = Math.abs(p.x - st.down.x) >= 4 || Math.abs(p.y - st.down.y) >= 4;
      if (!moved) {
        const h = nodeAt(p.x, p.y);
        if (h >= 0) onOpen(nodes[h].id);   // bấm (không kéo) → mở trang
      } else if (st.dragNode >= 0) {
        // ĐỘNG NĂNG: thả node đang kéo → "ném" theo đà, lướt rồi được lò xo/đàn hồi kéo lại.
        const n = nodes[st.dragNode];
        n.vx = st.dragVel.x * 0.9;
        n.vy = st.dragVel.y * 0.9;
        alpha = Math.max(alpha, 0.45);
      }
      st.drag = false;
      st.dragNode = -1;
    };
    const onWheel = (e: WheelEvent) => {
      e.preventDefault();
      cam.scale = Math.max(0.15, Math.min(4, cam.scale * Math.exp(-e.deltaY * 0.001)));
    };
    canvas.addEventListener("mousemove", onMove);
    canvas.addEventListener("mousedown", onDown);
    window.addEventListener("mouseup", onUp);
    canvas.addEventListener("wheel", onWheel, { passive: false });
    st.cleanup = () => {
      canvas.removeEventListener("mousemove", onMove);
      canvas.removeEventListener("mousedown", onDown);
      window.removeEventListener("mouseup", onUp);
      canvas.removeEventListener("wheel", onWheel);
      ro.disconnect();
    };
    requestAnimationFrame(tick);
  }

  return (
    <div className="graphview">
      <div className="muted small graph-info">
        {loading ? t("graph.building") : t("graph.info", { n: counts.n, e: counts.e })}
      </div>
      <div className="graphwrap" ref={wrapRef}>
        <canvas ref={canvasRef} className="graph-canvas" />
      </div>
    </div>
  );
}
