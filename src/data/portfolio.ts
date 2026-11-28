/**
 * PORTFÓLIO — para publicar uma foto: copie o arquivo (WebP/JPG) para /public/portfolio
 * e adicione uma linha abaixo. Categorias aparecem como filtros automaticamente.
 * Nenhum item = a galeria mostra um convite para o Instagram (sem conteúdo inventado).
 */
export type Work = {
  src: string; // ex: '/portfolio/ensaio-01.webp'
  alt: string;
  width: number;
  height: number;
  category: string; // ex: 'Ensaios'
  caption?: string;
};

export const WORKS: Work[] = [];
// exemplo: { src: '/portfolio/ensaio-01.webp', alt: 'Retrato em luz natural', width: 1600, height: 2000, category: 'Ensaios' },

/** Vídeos (opcional): arquivo em /public/portfolio ou URL de embed. */
export type Film = { title: string; src: string; poster?: string };
export const FILMS: Film[] = [];
