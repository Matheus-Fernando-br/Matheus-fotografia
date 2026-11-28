'use client';
import { useCallback, useEffect, useMemo, useState } from 'react';
import Image from 'next/image';
import type { Work } from '@/data/portfolio';

export function Gallery({ works }: { works: Work[] }) {
  const cats = useMemo(() => ['Todos', ...Array.from(new Set(works.map((w) => w.category)))], [works]);
  const [cat, setCat] = useState('Todos');
  const [idx, setIdx] = useState<number | null>(null);
  const list = useMemo(() => (cat === 'Todos' ? works : works.filter((w) => w.category === cat)), [cat, works]);

  const step = useCallback((d: number) => setIdx((i) => (i === null ? i : (i + d + list.length) % list.length)), [list.length]);
  useEffect(() => {
    if (idx === null) return;
    const k = (e: KeyboardEvent) => { if (e.key === 'Escape') setIdx(null); if (e.key === 'ArrowRight') step(1); if (e.key === 'ArrowLeft') step(-1); };
    document.body.style.overflow = 'hidden';
    window.addEventListener('keydown', k);
    return () => { window.removeEventListener('keydown', k); document.body.style.overflow = ''; };
  }, [idx, step]);

  const cur = idx !== null ? list[idx] : null;
  return (
    <>
      {cats.length > 2 && (
        <div className="filters" role="group" aria-label="Filtrar por categoria">
          {cats.map((c) => <button key={c} aria-pressed={c === cat} onClick={() => setCat(c)}>{c}</button>)}
        </div>
      )}
      <div className="grid" style={{ marginTop: 32 }}>
        {list.map((w, i) => (
          <button key={w.src} className="tile" style={{ animationDelay: `${Math.min(i, 8) * 70}ms` }} onClick={() => setIdx(i)} aria-label={`Ampliar: ${w.alt}`}>
            <Image src={w.src} alt={w.alt} width={w.width} height={w.height} sizes="(max-width:900px) 50vw, 33vw" loading={i < 3 ? 'eager' : 'lazy'} />
            {w.caption && <span className="figcaption" style={{ position: 'absolute', left: 14, bottom: 12, fontSize: '.68rem', letterSpacing: '.2em', textTransform: 'uppercase' }}>{w.caption}</span>}
          </button>
        ))}
      </div>
      {cur && (
        <div className="lb" role="dialog" aria-modal="true" aria-label="Visualização ampliada" onClick={() => setIdx(null)}>
          <button className="ctl x" aria-label="Fechar" onClick={() => setIdx(null)}>✕</button>
          {list.length > 1 && <button className="ctl p" aria-label="Anterior" onClick={(e) => { e.stopPropagation(); step(-1); }}>←</button>}
          <Image key={cur.src} src={cur.src} alt={cur.alt} width={cur.width} height={cur.height} sizes="92vw" onClick={(e) => e.stopPropagation()} priority />
          {list.length > 1 && <button className="ctl n" aria-label="Próxima" onClick={(e) => { e.stopPropagation(); step(1); }}>→</button>}
          <div className="cap">{cur.caption ?? cur.alt} · {idx! + 1}/{list.length}</div>
        </div>
      )}
    </>
  );
}
