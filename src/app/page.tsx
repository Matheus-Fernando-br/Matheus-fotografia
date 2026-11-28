import { Header } from '@/components/Header';
import { Reveal } from '@/components/Reveal';
import { Gallery } from '@/components/Gallery';
import { SITE, wa } from '@/data/site';
import { WORKS, FILMS } from '@/data/portfolio';

const WaIcon = () => (<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.5 15.2L2 22l4.9-1.5A10 10 0 1 0 12 2Zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.2-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.4 0 .5l-.3.5-.4.4c-.1.2-.3.3-.1.6.2.3.7 1.2 1.5 1.9 1 .9 1.9 1.200 2.2 1.3.3.1.4.1.6-.1l.8-1c.2-.3.4-.2.6-.1l1.9.9c.3.1.5.2.5.3.1.2.1.8-.1 1.4Z"/></svg>);

const SERVICES = [
  ['01', 'Fotografia', 'Ensaios e registros com olhar autoral, luz e composição cuidadas.', 'Olá, Matheus! Tenho interesse em um trabalho de fotografia. Podemos conversar?'],
  ['02', 'Audiovisual', 'Produção de vídeo com linguagem cinematográfica, do roteiro à imagem final.', 'Olá, Matheus! Tenho interesse em uma produção audiovisual. Podemos conversar?'],
];

export default function Home() {
  return (
    <main id="top">
      <Header />
      <section className="hero" style={{ paddingBlock: undefined }}>
        <div className="frame" aria-hidden="true" />
        <div className="wrap">
          <p className="eyebrow rv in" style={{ marginBottom: 28 }}>Fotografia · Audiovisual</p>
          <h1>
            <span className="mask in" style={{ ['--d' as string]: '.1s' }}><span>Histórias que</span></span>
            <span className="mask in" style={{ ['--d' as string]: '.25s' }}><span>merecem ser <em>eternizadas</em></span></span>
          </h1>
          <div className="row">
            <p className="lead rv in" style={{ ['--d' as string]: '.7s' }}>Matheus Nunes Film transforma instantes em imagens que permanecem — com luz, silêncio e intenção.</p>
            <div className="cta rv in" style={{ ['--d' as string]: '.9s' }}>
              <a className="btn" href="#portfolio">Ver portfólio</a>
              <a className="btn solid" href={wa()} target="_blank" rel="noopener noreferrer">Falar no WhatsApp</a>
            </div>
          </div>
        </div>
        <span className="scroll" aria-hidden="true">Role</span>
      </section>

      <section id="sobre">
        <div className="wrap about">
          <Reveal><p className="eyebrow">Sobre</p><h2 className="title" style={{ marginTop: 16 }}>Matheus <em className="serif" style={{ color: 'var(--accent)' }}>Nunes</em></h2></Reveal>
          <Reveal delay={0.15}>
            <p>Fotógrafo e filmmaker. Matheus Nunes Film reúne fotografia e produção audiovisual em um mesmo olhar: observar com calma e registrar o que importa.</p>
            <p>Cada trabalho começa por uma conversa. Chame no WhatsApp e conte o que você tem em mente.</p>
          </Reveal>
        </div>
      </section>

      <section id="portfolio" style={{ background: 'var(--bg2)' }}>
        <div className="wrap">
          <div className="head">
            <Reveal><p className="eyebrow">Portfólio</p><h2 className="title" style={{ marginTop: 16 }}>Trabalhos<br />selecionados</h2></Reveal>
            <Reveal delay={0.1}><a className="link eyebrow" href={SITE.instagram} target="_blank" rel="noopener noreferrer">Ver mais no Instagram ↗</a></Reveal>
          </div>
          {WORKS.length > 0 ? <Gallery works={WORKS} /> : (
            <Reveal className="empty">
              <p className="eyebrow">Curadoria em andamento</p>
              <h3 className="serif" style={{ fontWeight: 300, fontSize: 'clamp(1.8rem,4vw,3rem)', lineHeight: 1.1 }}>A seleção completa está no Instagram.</h3>
              <p>Os trabalhos mais recentes de Matheus são publicados diariamente no perfil oficial.</p>
              <a className="btn" href={SITE.instagram} target="_blank" rel="noopener noreferrer">Abrir @matheus.nunes.film ↗</a>
            </Reveal>
          )}
          {FILMS.length > 0 && (
            <div style={{ marginTop: 'clamp(56px,8vw,110px)' }}>
              <p className="eyebrow" style={{ marginBottom: 24 }}>Audiovisual</p>
              <div className="films">{FILMS.map((f) => (<div key={f.src}><video controls preload="none" poster={f.poster} src={f.src} /><h3>{f.title}</h3></div>))}</div>
            </div>
          )}
        </div>
      </section>

      <section id="servicos">
        <div className="wrap">
          <Reveal><p className="eyebrow">Serviços</p><h2 className="title" style={{ margin: '16px 0 clamp(32px,5vw,64px)' }}>O que posso<br />fazer por você</h2></Reveal>
          <div className="svc">
            {SERVICES.map(([n, t, d, m], i) => (
              <Reveal as="article" key={n} delay={i * 0.1}>
                <span className="num">{n}</span><h3>{t}</h3><p>{d}</p>
                <a className="btn" href={wa(m)} target="_blank" rel="noopener noreferrer">Solicitar</a>
              </Reveal>
            ))}
          </div>
        </div>
      </section>

      <section id="contato" className="contact">
        <div className="wrap" style={{ display: 'grid', justifyItems: 'center', gap: 32 }}>
          <Reveal><p className="eyebrow">Contato</p></Reveal>
          <Reveal delay={0.1}><h2 className="title contact-h">Vamos transformar sua ideia em algo <em className="serif" style={{ color: 'var(--accent)' }}>inesquecível?</em></h2></Reveal>
          <Reveal delay={0.2}><a className="btn solid" href={wa()} target="_blank" rel="noopener noreferrer">Solicitar orçamento</a></Reveal>
          <Reveal delay={0.3}>
            <div className="alt">
              <a className="link" href={wa()} target="_blank" rel="noopener noreferrer">{SITE.whatsappDisplay}</a>
              <a className="link" href={SITE.instagram} target="_blank" rel="noopener noreferrer">@matheus.nunes.film</a>
              {SITE.email && <a className="link" href={`mailto:${SITE.email}`}>{SITE.email}</a>}
            </div>
          </Reveal>
        </div>
      </section>

      <footer>
        <div className="wrap">
          <span>© {new Date().getFullYear()} Matheus Nunes Film. Todos os direitos reservados.</span>
          <nav aria-label="Rodapé">
            <a className="link" href={SITE.instagram} target="_blank" rel="noopener noreferrer">Instagram</a>
            <a className="link" href={wa()} target="_blank" rel="noopener noreferrer">WhatsApp</a>
            {SITE.email && <a className="link" href={`mailto:${SITE.email}`}>E-mail</a>}
          </nav>
        </div>
      </footer>

      <a className="fab" href={wa()} target="_blank" rel="noopener noreferrer" aria-label="Falar no WhatsApp"><WaIcon /></a>
    </main>
  );
}
