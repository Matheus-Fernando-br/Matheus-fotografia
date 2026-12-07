import pathlib, asyncio
from playwright.async_api import async_playwright
here=pathlib.Path(__file__).resolve().parent; root=here.parent
CSS="""
@font-face{font-family:'CG';src:url('../fontes/CormorantGaramond-Regular.ttf');font-weight:400}
@font-face{font-family:'CG';src:url('../fontes/CormorantGaramond-Italic.ttf');font-weight:400;font-style:italic}
@font-face{font-family:'CG';src:url('../fontes/CormorantGaramondLight-Regular.ttf');font-weight:300}
@font-face{font-family:'IN';src:url('../fontes/Inter-Regular.otf');font-weight:400}
@font-face{font-family:'IN';src:url('../fontes/Inter-Medium.otf');font-weight:500}
@page{size:210mm 297mm;margin:0}
*{margin:0;padding:0;box-sizing:border-box}
:root{--verde:#12332B;--musgo:#3E6A2B;--creme:#F4EFE6;--areia:#E4DCCB;--grafite:#1D2321;--latao:#A38A58;--laranja:#E8731F}
body{font-family:'IN';color:var(--grafite);font-size:10.4pt;line-height:1.6;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pg{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;background:#fff;padding:20mm 18mm 18mm}
.pg:last-child{page-break-after:auto}
.eyebrow{font-size:7pt;letter-spacing:.26em;text-transform:uppercase;font-weight:500;color:var(--latao)}
h1,h2,h3{font-family:'CG';font-weight:300;line-height:1.02;letter-spacing:-.01em}
h2{font-size:46pt;margin:6mm 0 8mm} h2 em,h1 em{font-style:italic;font-weight:400;color:#8A7143}
h3{font-size:17pt;font-weight:400;margin-bottom:2mm}
p{max-width:120mm;margin-bottom:3mm;color:#38403d}
.rule{height:.25mm;background:var(--latao);margin:8mm 0}
.foot{position:absolute;left:18mm;right:18mm;bottom:9mm;display:flex;justify-content:space-between;font-size:6.5pt;letter-spacing:.2em;text-transform:uppercase;color:#8b8f8c}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:10mm}.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:7mm}
.sw{height:20mm;margin-bottom:1.6mm} .cap{font-size:7.6pt;line-height:1.35;color:#555}.cap b{display:block;font-weight:500;color:var(--grafite);font-size:7.4pt}
ul{list-style:none} li{padding:2.6mm 0;border-top:.2mm solid #d9d2c2;font-size:10pt}
li b{font-weight:500}
.post{width:100%;aspect-ratio:4/5;padding:5mm;position:relative;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden}
.post .t{font-size:4.6pt;letter-spacing:.22em;text-transform:uppercase;font-weight:500;display:flex;justify-content:space-between;border-bottom:.2mm solid var(--latao);padding-bottom:1.6mm}
.post h4{font-family:'CG';font-weight:300;font-size:19pt;line-height:1;letter-spacing:-.01em}
.post h4 em{font-style:italic;color:var(--latao);font-weight:400}
.post .s{font-size:5.6pt;line-height:1.45;opacity:.8;margin-top:2mm}
.post .b{font-size:4.4pt;letter-spacing:.2em;text-transform:uppercase;opacity:.65}
.dk{background:var(--verde);color:var(--creme)}.lt{background:var(--creme);color:var(--grafite);border:.2mm solid #e0d8c7}
.ar{background:var(--areia);color:var(--grafite)}
.lab{font-size:7pt;letter-spacing:.18em;text-transform:uppercase;font-weight:500;margin:2.4mm 0 .6mm}
.small{font-size:8.6pt;color:#555;line-height:1.4;margin:0 0 2mm}
.bar{display:flex;height:7mm;margin:3mm 0 2mm}.bar div{display:flex;align-items:center;padding-left:2mm;font-size:6.6pt;color:#fff;font-weight:500}
"""
def foot(n): return f"<div class='foot'><span>WE · Proposta de identidade visual</span><span>0{n}</span></div>"
def post(cls,l,r,h,s,b): return f"<div><div class='post {cls}'><div class='t'><span>{l}</span><span>{r}</span></div><div><h4>{h}</h4><div class='s'>{s}</div></div><div class='b'>{b}</div></div></div>"
P=[]
# 1 capa (moldura verde interna: seguro p/ impressora de escritório)
P.append(f"""<div class='pg' style='background:var(--creme);padding:12mm'><div style='background:var(--verde);color:var(--creme);height:100%;padding:18mm 16mm;display:flex;flex-direction:column;justify-content:space-between'>
<div style='display:flex;justify-content:space-between' class='eyebrow'><span>WE Construtora &nbsp;·&nbsp; WE Consórcios</span><span>Proposta</span></div>
<div><div class='eyebrow' style='margin-bottom:8mm'>Renovação visual e editorial</div>
<h1 style='font-size:64pt;color:var(--creme)'>Clareza é o<br>novo <em>alto padrão.</em></h1>
<div style='height:.3mm;background:var(--latao);width:40mm;margin:10mm 0'></div>
<p style='color:#cfd6d1;max-width:105mm;font-size:10.5pt'>Uma identidade visual e uma linha editorial para o Instagram da WE: mais consistente, mais sóbria e à altura da confiança que a marca constrói há 20 anos.</p></div>
<div style='display:flex;justify-content:space-between;align-items:flex-end;font-size:7pt;letter-spacing:.2em;text-transform:uppercase;color:#aab4ae'><span>Estratégia de marca &amp; social media</span><span>{'Dezembro 2026'}</span></div></div></div>""")
# 2 diagnóstico
P.append(f"""<div class='pg'><div class='eyebrow'>01 · Diagnóstico</div><h2>A WE tem muito<br>a <em>mostrar.</em></h2>
<p style='font-size:11.5pt;max-width:150mm'>O ponto de partida é forte: 20 anos de história, um empreendimento de grande porte em Ipatinga e fundadores que seguem à frente do negócio. A oportunidade está em fazer o Instagram refletir, com a mesma consistência, o que a empresa já é.</p>
<div class='rule'></div>
<div class='grid2'><div><div class='eyebrow' style='color:var(--musgo)'>O que preservar</div><ul style='margin-top:3mm'>
<li><b>Verde profundo</b> do material do Summit Towers e a marca WE nas cores verde e laranja.</li>
<li><b>A história:</b> “Transformar é o que nos move” e “Construir é a nossa história!”.</li>
<li><b>Fatos reais:</b> 20 anos, fundadores, projeto, localização, estrutura de lazer.</li>
<li><b>Textos curtos de benefício</b>, que já funcionam bem no material atual.</li></ul></div>
<div><div class='eyebrow' style='color:var(--musgo)'>Onde evoluir</div><ul style='margin-top:3mm'>
<li><b>Padronização:</b> tipografias, molduras e tratamentos variam de peça para peça.</li>
<li><b>Imagens:</b> pessoas de banco de imagem e visual sintético diluem a credibilidade; preferir fotos reais da obra, da equipe e dos clientes.</li>
<li><b>Densidade:</b> muitas informações por peça; uma ideia por composição lê melhor no celular.</li>
<li><b>Ornamentos:</b> dourado e texturas em excesso competem com a mensagem.</li></ul></div></div>
<div class='rule' style='margin-top:9mm'></div>
<div class='eyebrow'>Oportunidade de posicionamento</div>
<h3 style='font-size:24pt;margin-top:3mm;max-width:150mm'>O novo alto padrão fala em silêncio, bem-estar e confiança, não em excesso.</h3>
<p>Empresários, médicos, profissionais liberais e investidores avaliam a seriedade de uma empresa pela organização do que ela mostra. Uma comunicação sóbria, previsível e bem editada comunica solidez antes de qualquer oferta.</p>
<p class='small' style='margin-top:8mm'>Base da análise: book institucional Summit Towers e referências de mercado. A auditoria detalhada dos dois perfis do Instagram é a primeira etapa do trabalho proposto.</p>{foot(2)}</div>""")
# 3 conceito
P.append(f"""<div class='pg'><div class='eyebrow'>02 · Conceito</div><h2>Solidez<br>com <em>leveza.</em></h2>
<p style='font-size:11.5pt;max-width:150mm'>Uma assinatura editorial: tipografia grande e delicada, muito espaço livre, uma ideia por peça e um fio de latão que organiza a página. Poucos elementos, sempre os mesmos. É isso que faz a marca ser reconhecida sem precisar de logotipo em cada canto.</p>
<div class='rule'></div><div class='eyebrow'>Paleta</div>
<div class='grid3' style='grid-template-columns:repeat(6,1fr);gap:3mm;margin-top:3mm'>
<div><div class='sw' style='background:#12332B'></div><div class='cap'><b>Verde Floresta</b>#12332B · base</div></div>
<div><div class='sw' style='background:#3E6A2B'></div><div class='cap'><b>Verde WE</b>#3E6A2B · da marca</div></div>
<div><div class='sw' style='background:#F4EFE6;border:.2mm solid #ddd'></div><div class='cap'><b>Creme</b>#F4EFE6 · fundo</div></div>
<div><div class='sw' style='background:#E4DCCB'></div><div class='cap'><b>Areia</b>#E4DCCB · apoio</div></div>
<div><div class='sw' style='background:#A38A58'></div><div class='cap'><b>Latão</b>#A38A58 · só filetes</div></div>
<div><div class='sw' style='background:#E8731F'></div><div class='cap'><b>Laranja WE</b>#E8731F · toque mínimo</div></div></div>
<div class='bar'><div style='background:#12332B;flex:50'>50% verde</div><div style='background:#8f8a7c;flex:35'>35% creme / areia</div><div style='background:#A38A58;flex:8'></div><div style='background:#E8731F;flex:3'></div></div>
<p class='small'>Verde e laranja vêm da marca atual e foram mantidos. O dourado deixa de ser protagonista e vira filete.</p>
<div class='rule'></div><div class='grid2'><div><div class='eyebrow'>Tipografia</div>
<div style='font-family:CG;font-weight:300;font-size:30pt;line-height:1;margin:3mm 0 1mm'>Cormorant <em style='color:#8A7143'>Garamond</em></div><p class='small'>Títulos e frases de impacto. Light para títulos; itálico para a palavra-chave.</p>
<div style='font-family:IN;font-weight:500;font-size:13pt;margin:3mm 0 1mm'>Inter</div><p class='small'>Subtítulos, textos de apoio, legendas e dados. Capitulares espaçadas para rótulos. Ambas gratuitas para uso comercial.</p></div>
<div><div class='eyebrow'>Composição e imagem</div><ul style='margin-top:3mm'>
<li><b>Margens:</b> 96 px em todas as peças.</li><li><b>Topo:</b> rótulo, numeração e filete de latão.</li>
<li><b>Hierarquia:</b> 1 título, 1 apoio, 1 chamada discreta.</li>
<li><b>Fotografia:</b> real, luz natural, sem pessoas posadas. Obra, detalhes, equipe e entregas.</li>
<li><b>Renders:</b> só de empreendimentos reais, identificados.</li></ul></div></div>{foot(3)}</div>""")
# 4 estratégia
P.append(f"""<div class='pg'><div class='eyebrow'>03 · Estratégia de conteúdo</div><h2>Um canal, <em>duas vozes.</em></h2>
<p style='font-size:10.5pt;max-width:145mm'>Mesma base visual, abordagens distintas: a Construtora mostra o que constrói e como; a Consórcios ajuda o cliente a planejar com clareza.</p>
<div class='grid2' style='margin-top:4mm'>
<div><div class='eyebrow' style='color:var(--musgo)'>WE Construtora</div><ul style='margin-top:3mm'>
<li><b>Obra em processo:</b> etapas, materiais e controle de qualidade.</li><li><b>Projetos e empreendimentos:</b> Summit Towers e os próximos.</li>
<li><b>Arquitetura e vida no empreendimento:</b> lazer, plantas, localização.</li><li><b>Educativo do setor:</b> como ler uma planta, o que observar na compra.</li>
<li><b>Institucional:</b> 20 anos, fundadores, valores.</li></ul></div>
<div><div class='eyebrow' style='color:var(--musgo)'>WE Consórcios</div><ul style='margin-top:3mm'>
<li><b>Planejamento patrimonial:</b> consórcio como ferramenta, não como promessa.</li><li><b>Educação financeira:</b> como funciona, em linguagem simples.</li>
<li><b>Aquisição de bens:</b> imóveis, veículos, planejamento de metas.</li><li><b>Produtos e serviços:</b> modalidades e condições vigentes.</li>
<li><b>Autoridade e confiança:</b> equipe, atendimento, transparência.</li></ul></div></div>
<div class='rule' style='margin-top:6mm'></div><div class='eyebrow'>Equilíbrio editorial sugerido</div>
<div class='bar' style='height:9mm'><div style='background:#12332B;flex:25'>Institucional 25%</div><div style='background:#3E6A2B;flex:25'>Educativo 25%</div><div style='background:#8A7143;flex:20'>Autoridade 20%</div><div style='background:#777;flex:15'>Relac. 15%</div><div style='background:#E8731F;flex:15'>Comercial 15%</div></div>
<p class='small'>Proporção inicial: a oferta fica em minoria para que o perfil seja lido como referência e não como vitrine. Será ajustada com os dados dos primeiros meses.</p>
<p class='small'><b>Cuidados:</b> o consórcio não é apresentado como investimento garantido ou solução universal; sem promessa de contemplação ou rentabilidade; toda condição citada é validada antes de publicar. A frequência de postagens será definida junto com a equipe, conforme a capacidade de produzir material real de qualidade.</p>{foot(4)}</div>""")
# 5 aplicações
P.append(f"""<div class='pg'><div class='eyebrow'>04 · Aplicações</div><h2>Um sistema,<br>três <em>formatos.</em></h2>
<p style='max-width:150mm'>O mesmo layout alterna entre verde (marca em primeiro plano) e creme (informação em primeiro plano). Abaixo, exemplos ilustrativos de peças a produzir.</p>
<div class='lab' style='color:var(--musgo)'>WE Construtora</div><div class='grid3'>
{post('dk','WE Construtora','Institucional','20 anos<br>construindo o <em>Vale do Aço.</em>','Uma história guiada por inovação e compromisso com a qualidade.','Institucional')}
{post('lt','WE Construtora','Comercial','Summit <em>Towers.</em>','Ipatinga. Apartamentos de 87 a 132 m² e coberturas de 208 a 275 m².','Comercial')}
{post('ar','WE Construtora','Educativo','Como ler uma <em>planta.</em>','Três pontos para analisar antes de decidir.','Educativo')}</div>
<div class='lab' style='color:var(--musgo);margin-top:5mm'>WE Consórcios</div><div class='grid3'>
{post('dk','WE Consórcios','Institucional','Planejar antes<br>de <em>decidir.</em>','Clareza em cada etapa do caminho.','Institucional')}
{post('lt','WE Consórcios','Comercial','Conheça as <em>modalidades.</em>','Condições vigentes explicadas sem letras miúdas.','Comercial')}
{post('ar','WE Consórcios','Educativo','Consórcio<br>em 3 <em>perguntas.</em>','Como funciona, em linguagem simples.','Educativo')}</div>
<p class='small' style='margin-top:5mm'>Textos de exemplo; dados comerciais de consórcios dependem de validação com a empresa. A aplicação do logotipo e o refinamento da marca WE Consórcios serão definidos com os arquivos oficiais.</p>{foot(5)}</div>""")
# 6 próximos passos
P.append(f"""<div class='pg' style='background:var(--verde);color:var(--creme)'><div class='eyebrow'>05 · Próximos passos</div>
<h2 style='color:var(--creme);font-size:46pt;margin-top:8mm'>Uma comunicação<br>à altura da <em style='color:var(--latao)'>confiança.</em></h2>
<p style='color:#cfd6d1;font-size:10.5pt;max-width:130mm'>A proposta é transformar o Instagram da WE em um canal profissional, consistente e reconhecível, que sustente a imagem de uma empresa organizada e preparada para clientes exigentes.</p>
<div style='height:.25mm;background:var(--latao);margin:10mm 0 6mm'></div>
<div class='grid2' style='gap:8mm 12mm'>
<div><div class='eyebrow'>1 · Imersão</div><p style='color:#cfd6d1;margin-top:2mm'>Auditoria dos dois perfis e levantamento de fotos, vídeos e informações reais disponíveis.</p></div>
<div><div class='eyebrow'>2 · Sistema visual</div><p style='color:#cfd6d1;margin-top:2mm'>Modelos editáveis para as publicações institucionais, comerciais e educativas.</p></div>
<div><div class='eyebrow'>3 · Piloto</div><p style='color:#cfd6d1;margin-top:2mm'>Primeiro conjunto de publicações para validar tom, ritmo e resposta do público.</p></div>
<div><div class='eyebrow'>4 · Evolução</div><p style='color:#cfd6d1;margin-top:2mm'>Ajustes mensais com base no que funcionar para cada marca.</p></div></div>
<div style='position:absolute;left:18mm;right:18mm;bottom:20mm;display:flex;justify-content:space-between;align-items:flex-end'>
<div><div class='eyebrow'>Vamos conversar</div><div style='font-family:CG;font-size:24pt;font-weight:300;margin-top:2mm'>Escopo e condições a definir<br>em conjunto.</div></div>
<div style='font-size:7pt;letter-spacing:.2em;text-transform:uppercase;color:#aab4ae'>@construtorawe · @we_consorcios</div></div></div>""")
html=f"<!doctype html><html lang='pt-BR'><meta charset='utf-8'><title>WE – Proposta de Identidade Visual</title><style>{CSS}</style><body>{''.join(P)}</body></html>"
(here/'proposta.html').write_text(html,encoding='utf8')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox']);pg=await b.new_page()
        await pg.goto((here/'proposta.html').as_uri());await pg.wait_for_timeout(600)
        await pg.pdf(path=str(root.parent/'WE_Proposta_Identidade_Visual_Impressao.pdf'),width='210mm',height='297mm',print_background=True,prefer_css_page_size=True)
        await b.close()
asyncio.run(main())
