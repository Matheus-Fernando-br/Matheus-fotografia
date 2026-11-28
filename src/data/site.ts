export const SITE = {
  name: 'Matheus Nunes Film',
  title: 'Matheus Nunes Film | Fotografia e Audiovisual',
  description:
    'Conheça o trabalho de Matheus Nunes Film. Fotografia e produções audiovisuais com identidade, sensibilidade e profissionalismo.',
  instagram: 'https://www.instagram.com/matheus.nunes.film/',
  whatsappNumber: '5531995680727',
  whatsappDisplay: '+55 31 99568-0727',
  email: '' as string, // nenhum e-mail público confirmado; preencher se existir
};

export function wa(message = 'Olá, Matheus! Conheci seu portfólio pelo site e gostaria de conversar sobre um trabalho.') {
  return `https://wa.me/${SITE.whatsappNumber}?text=${encodeURIComponent(message)}`;
}
