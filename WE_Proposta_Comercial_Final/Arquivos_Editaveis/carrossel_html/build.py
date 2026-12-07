# Gera as 4 imagens do carrossel (1080x1350) a partir de HTML. Requer: pip install playwright
import pathlib, asyncio
from playwright.async_api import async_playwright
here = pathlib.Path(__file__).resolve().parent
root = here.parent
CSS = """
@font-face{font-family:'CG';src:url('../fontes/CormorantGaramond-Regular.ttf');font-weight:400}
@font-face{font-family:'CG';src:url('../fontes/CormorantGaramond-Italic.ttf');font-weight:400;font-style:italic}
@font-face{font-family:'CG';src:url('../fontes/CormorantGaramondLight-Regular.ttf');font-weight:300}
@font-face{font-family:'IN';src:url('../fontes/Inter-Regular.otf');font-weight:400}
@font-face{font-family:'IN';src:url('../fontes/Inter-Medium.otf');font-weight:500}
*{margin:0;padding:0;box-sizing:border-box}
:root{--verde:#12332B;--musgo:#1F4A40;--creme:#F4EFE6;--areia:#E4DCCB;--grafite:#1D2321;--latao:#A38A58;--laranja:#E8731F}
body{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:'IN',sans-serif}
.dark{background:var(--verde);color:var(--creme)}
.light{background:var(--creme);color:var(--grafite)}
.top{position:absolute;left:96px;right:96px;top:84px;display:flex;justify-content:space-between;font-size:20px;letter-spacing:.28em;text-transform:uppercase;font-weight:500}
.top span:last-child{opacity:.6}
.rule{position:absolute;left:96px;right:96px;height:1px;background:var(--latao)}
.bottom{position:absolute;left:96px;right:96px;bottom:84px;display:flex;justify-content:space-between;align-items:flex-end;font-size:20px;letter-spacing:.2em;text-transform:uppercase;font-weight:500}
.arrow{font-family:'CG';font-size:44px;letter-spacing:0;color:var(--latao);line-height:1}
h1{font-family:'CG';font-weight:300;line-height:.98;letter-spacing:-.015em}
h1 em{font-style:italic;font-weight:400;color:var(--latao)}
.light h1 em{color:#8A7143}
p.s{font-size:27px;line-height:1.55;font-weight:400;max-width:690px;opacity:.82}
.pos{position:absolute;left:96px;right:96px}
"""
def page(n, cls, body):
    return f"<!doctype html><html lang='pt-BR'><meta charset='utf-8'><style>{CSS}</style><body class='{cls}'>{body}</body></html>"
def top(n, label="WE · Construtora & Consórcios"):
    return f"<div class='top'><span>{label}</span><span>0{n} / 04</span></div>"
slides = []
# 1 abertura
slides.append(page(1,'dark', top(1)+
 "<div class='rule' style='top:150px'></div>"
 "<div class='pos' style='top:380px'><h1 style='font-size:138px;white-space:nowrap'>Todo grande<br>projeto começa<br>com um <em>plano.</em></h1></div>"
 "<div class='rule' style='bottom:170px'></div>"
 "<div class='bottom'><span style='opacity:.7'>Deslize</span><span class='arrow'>→</span></div>"))
# 2 desenvolvimento
slides.append(page(2,'light', top(2)+
 "<div class='rule' style='top:150px'></div>"
 "<div class='pos' style='top:290px'><h1 style='font-size:128px'>Planejar é escolher o <em>ritmo,</em> o caminho e o <em>momento.</em></h1></div>"
 "<div class='pos' style='top:960px'><p class='s'>Seja uma obra ou uma aquisição, o que permanece nasce de decisões organizadas — e de quem explica cada etapa com clareza.</p></div>"
 "<div class='rule' style='bottom:170px'></div>"
 "<div class='bottom'><span style='opacity:.55'>Planejamento</span><span class='arrow'>→</span></div>"))
# 3 posicionamento
slides.append(page(3,'dark', top(3)+
 "<div class='rule' style='top:150px'></div>"
 "<div class='pos' style='top:230px'><h1 style='font-size:430px;line-height:.9;letter-spacing:-.04em'>20</h1>"
 "<div style='font-size:22px;letter-spacing:.3em;text-transform:uppercase;font-weight:500;color:var(--latao);margin-top:6px'>anos de construção no Vale do Aço</div></div>"
 "<div class='pos' style='top:740px'><h1 style='font-size:76px;max-width:820px'>Uma história guiada por <em>inovação</em> e compromisso com a qualidade.</h1></div>"
 "<div class='pos' style='top:1040px'><p class='s' style='font-size:23px;opacity:.7'>Fundada por Washington Bretas e Eliane Assis. Duas frentes — Construtora e Consórcios — e um mesmo compromisso com a clareza.</p></div>"
 "<div class='rule' style='bottom:170px'></div>"
 "<div class='bottom'><span style='opacity:.7'>WE Construtora</span><span class='arrow'>→</span></div>"))
# 4 encerramento
slides.append(page(4,'light', top(4)+
 "<div class='rule' style='top:150px'></div>"
 "<div class='pos' style='top:300px'><h1 style='font-size:150px'>Transformar<br>é o que<br>nos <em>move.</em></h1></div>"
 "<div class='pos' style='top:905px;font-size:30px;font-family:CG;font-style:italic;opacity:.8'>“Construir é a nossa história.”</div>"
 "<div class='rule' style='bottom:210px'></div>"
 "<div class='bottom'><div style='line-height:2'><span style='opacity:.55'>Conheça a WE</span><br>@construtorawe &nbsp;·&nbsp; @we_consorcios</div>"
 "<img src='../imagens/logo_we_construtora.png' style='width:96px;height:96px'></div>"))
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/opt/pw-browsers/chromium', args=['--no-sandbox']); pg = await b.new_page(viewport={'width':1080,'height':1350})
        out = root.parent / 'carrossel'; out.mkdir(exist_ok=True)
        for i,h in enumerate(slides,1):
            f = here/f'slide_{i}.html'; f.write_text(h,encoding='utf8')
            await pg.goto(f.as_uri()); await pg.wait_for_timeout(400)
            await pg.screenshot(path=str(out/f'WE_Carrossel_0{i}.png'))
        await b.close()
asyncio.run(main())
