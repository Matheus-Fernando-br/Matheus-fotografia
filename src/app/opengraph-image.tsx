import { ImageResponse } from 'next/og';
export const alt = 'Matheus Nunes Film | Fotografia e Audiovisual';
export const size = { width: 1200, height: 630 };
export const contentType = 'image/png';
export default function OG() {
  return new ImageResponse(
    (<div style={{ width: '100%', height: '100%', background: '#0a0a0a', color: '#ece8e1', display: 'flex', flexDirection: 'column', justifyContent: 'flex-end', padding: 72, border: '1px solid #262522', fontFamily: 'Georgia, serif' }}>
      <div style={{ fontSize: 22, letterSpacing: 8, color: '#8d8a84', textTransform: 'uppercase', display: 'flex' }}>Fotografia · Audiovisual</div>
      <div style={{ fontSize: 120, lineHeight: 1, marginTop: 24, display: 'flex' }}>Matheus Nunes&nbsp;<span style={{ color: '#c8b38a', fontStyle: 'italic' }}>Film</span></div>
    </div>), size);
}
