import type { Metadata, Viewport } from 'next';
import { Cormorant_Garamond, Inter } from 'next/font/google';
import { SITE } from '@/data/site';
import './globals.css';

const serif = Cormorant_Garamond({ subsets: ['latin'], weight: ['300', '400', '500'], style: ['normal', 'italic'], variable: '--font-serif', display: 'swap' });
const sans = Inter({ subsets: ['latin'], variable: '--font-sans', display: 'swap' });

const base = process.env.NEXT_PUBLIC_SITE_URL || (process.env.VERCEL_PROJECT_PRODUCTION_URL ? `https://${process.env.VERCEL_PROJECT_PRODUCTION_URL}` : 'http://localhost:3000');

export const metadata: Metadata = {
  metadataBase: new URL(base),
  title: SITE.title,
  description: SITE.description,
  alternates: { canonical: '/' },
  openGraph: { title: SITE.title, description: SITE.description, type: 'website', locale: 'pt_BR', siteName: SITE.name, url: '/' },
  twitter: { card: 'summary_large_image', title: SITE.title, description: SITE.description },
};
export const viewport: Viewport = { themeColor: '#0a0a0a', width: 'device-width', initialScale: 1 };

export default function RootLayout({ children }: { children: React.ReactNode }) {
  const ld = {
    '@context': 'https://schema.org', '@type': 'Person', name: 'Matheus Nunes', brand: SITE.name,
    jobTitle: 'Fotógrafo e Filmmaker', url: base, sameAs: [SITE.instagram], telephone: SITE.whatsappDisplay,
  };
  return (
    <html lang="pt-BR" className={`${serif.variable} ${sans.variable}`}>
      <body>
        <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(ld) }} />
        {children}
      </body>
    </html>
  );
}
