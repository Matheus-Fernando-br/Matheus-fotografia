'use client';
import { useEffect, useState } from 'react';
import { SITE } from '@/data/site';

const LINKS = [['#sobre', 'Sobre'], ['#portfolio', 'Portfólio'], ['#servicos', 'Serviços'], ['#contato', 'Contato']];

export function Header() {
  const [solid, setSolid] = useState(false);
  const [open, setOpen] = useState(false);
  useEffect(() => {
    const f = () => setSolid(window.scrollY > 40);
    f(); window.addEventListener('scroll', f, { passive: true });
    return () => window.removeEventListener('scroll', f);
  }, []);
  useEffect(() => { document.body.style.overflow = open ? 'hidden' : ''; }, [open]);
  return (
    <>
      <header className={`top ${solid ? 'solid' : ''}`}>
        <div className="wrap nav">
          <a href="#top" className="logo" aria-label={SITE.name}>Matheus Nunes <em>Film</em></a>
          <nav className="menu" aria-label="Principal">{LINKS.map(([h, l]) => <a key={h} href={h}>{l}</a>)}</nav>
          <button className={`burger ${open ? 'open' : ''}`} aria-label={open ? 'Fechar menu' : 'Abrir menu'} aria-expanded={open} onClick={() => setOpen(!open)}><i /><i /></button>
        </div>
      </header>
      <div className={`sheet ${open ? 'open' : ''}`} aria-hidden={!open}>
        {LINKS.map(([h, l]) => <a key={h} href={h} tabIndex={open ? 0 : -1} onClick={() => setOpen(false)}>{l}</a>)}
      </div>
    </>
  );
}
