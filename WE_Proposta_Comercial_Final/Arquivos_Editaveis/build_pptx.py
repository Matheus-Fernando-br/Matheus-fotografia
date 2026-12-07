from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
import pathlib
here=pathlib.Path(__file__).resolve().parent; out=here.parent
C=lambda h:RGBColor.from_string(h)
VERDE,MUSGO,CREME,AREIA,GRAF,LATAO,LARANJA='12332B','3E6A2B','F4EFE6','E4DCCB','1D2321','A38A58','E8731F'
SER,SERL,SAN='Cormorant Garamond','Cormorant Garamond Light','Inter'
prs=Presentation();prs.slide_width=Inches(13.333);prs.slide_height=Inches(7.5)
def slide(bg,notes):
    s=prs.slides.add_slide(prs.slide_layouts[6]);f=s.background.fill;f.solid();f.fore_color.rgb=C(bg)
    s.notes_slide.notes_text_frame.text=notes;return s
def nost(sh):
    st=sh._element.find('{http://schemas.openxmlformats.org/presentationml/2006/main}style')
    if st is not None: sh._element.remove(st)
def rect(s,x,y,w,h,fill,line=None):
    if h<0.05:
        l=s.shapes.add_connector(1,Inches(x),Inches(y),Inches(x+w),Inches(y));l.line.color.rgb=C(fill);l.line.width=Pt(.75);nost(l);return l
    r=s.shapes.add_shape(MSO_SHAPE.RECTANGLE,Inches(x),Inches(y),Inches(w),Inches(h));r.fill.solid();r.fill.fore_color.rgb=C(fill)
    if line: r.line.color.rgb=C(line);r.line.width=Pt(.75)
    else: r.line.fill.background()
    r.shadow.inherit=False;nost(r);return r
def text(s,x,y,w,h,runs,size=18,color=GRAF,font=SAN,align=PP_ALIGN.LEFT,spacing=None,anchor=MSO_ANCHOR.TOP,ls=None):
    tb=s.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h));tf=tb.text_frame;tf.word_wrap=True
    tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0;tf.vertical_anchor=anchor
    if isinstance(runs,str): runs=[[(runs,{})]]
    elif runs and isinstance(runs[0],tuple): runs=[runs]
    for i,para in enumerate(runs):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph();p.alignment=align
        if ls:p.line_spacing=ls
        if isinstance(para,str):para=[(para,{})]
        for t,o in para:
            r=p.add_run();r.text=t;r.font.name=o.get('font',font);r.font.size=Pt(o.get('size',size));r.font.color.rgb=C(o.get('color',color))
            r.font.italic=o.get('italic',False);r.font.bold=o.get('bold',False)
            sp=o.get('spacing',spacing)
            if sp is not None: r._r.get_or_add_rPr().set('spc',str(sp))
    return tb
def label(s,x,y,t,color=LATAO,w=6):text(s,x,y,w,.3,t.upper(),size=12,color=color,font=SAN,spacing=300)
def frame(s,n,dark):
    c=CREME if dark else GRAF
    text(s,.8,.5,6,.3,'WE · CONSTRUTORA & CONSÓRCIOS',size=11,color=c,spacing=300)
    text(s,11.5,.5,1.03,.3,f'0{n} / 07',size=11,color=c,align=PP_ALIGN.RIGHT,spacing=300)
    rect(s,.8,.95,11.73,.012,LATAO)
def it(t,color=LATAO):return (t,{'italic':True,'font':SER,'color':color})
# 1
s=slide(VERDE,"[0:30] Bom dia. Eu vim apresentar uma ideia simples: a WE já tem uma história forte, e o Instagram pode mostrar isso com a mesma solidez. Em vinte anos de Construtora, o Summit Towers, os fundadores à frente do negócio, há muito material de valor. O que proponho é uma renovação visual e editorial, com um conceito claro: clareza é o novo alto padrão. Nos próximos minutos mostro o porquê, como fica na prática e uma peça pronta.")
frame(s,1,True);label(s,.8,2.2,'Proposta de renovação visual e editorial')
text(s,.8,2.75,11.5,3,[[('Clareza é o',{})],[('novo ',{}),it('alto padrão.')]],size=84,color=CREME,font=SERL,ls=.95)
text(s,.8,6.2,9,.5,'WE Construtora  ·  WE Consórcios',size=16,color='B7C2BC',spacing=100)
# 2
s=slide(CREME,"[0:40] O ponto de partida é muito bom: vinte anos de história, um empreendimento de grande porte em Ipatinga e uma frase que resume a empresa: 'Transformar é o que nos move'. A oportunidade está na consistência. Hoje as peças variam de estilo, trazem muita informação por vez e usam imagens que parecem de banco, o que dilui a credibilidade. Para quem decide com cuidado, empresários, médicos, investidores, a organização do que a empresa mostra já é um sinal de confiança.")
frame(s,2,False);label(s,.8,1.5,'O cenário',MUSGO)
text(s,.8,1.95,11.5,1.6,[[('Uma história forte merece',{})],[('uma comunicação ',{}),it('à altura.',  '8A7143')]],size=54,font=SERL,ls=.95)
rect(s,.8,4.0,11.73,.01,'D4CBB8')
label(s,.8,4.3,'Já temos',MUSGO)
for i,(a,b) in enumerate([('20 anos','de construção no Vale do Aço'),('Summit Towers','duas torres em Ipatinga'),('Fundadores','Washington Bretas e Eliane Assis')]):
    text(s,.8,4.75+i*.78,4.4,.45,a,size=26,font=SER,color=GRAF);text(s,3.9,4.85+i*.78,3.2,.6,b,size=14,color='55605b')
label(s,7.3,4.3,'Oportunidades',MUSGO)
for i,t in enumerate(['Padronizar tipografia, cores e molduras','Preferir imagens reais a imagens sintéticas','Uma ideia por publicação']):
    text(s,7.3,4.8+i*.7,5.2,.5,[[('—  ',{'color':LATAO}),(t,{})]],size=18)
# 3
s=slide(CREME,"[0:40] A direção se chama solidez com leveza. Mantive o verde profundo e as cores da marca WE, e o dourado vira só um filete, em vez de protagonista. Duas fontes: uma serifada elegante para os títulos e uma sem serifa limpa para o apoio. A regra de composição é sempre a mesma: muito espaço livre, um título, um texto curto, uma chamada discreta. E fotografia real, com luz natural.")
frame(s,3,False);label(s,.8,1.5,'A nova direção',MUSGO)
text(s,.8,1.95,8,1.3,[[('Solidez com ',{}),it('leveza.','8A7143')]],size=60,font=SERL)
sw=[(VERDE,'Verde Floresta'),(MUSGO,'Verde WE'),(CREME,'Creme'),(AREIA,'Areia'),(LATAO,'Latão'),(LARANJA,'Laranja WE')]
for i,(c,n) in enumerate(sw):
    rect(s,.8+i*1.0,3.55,.9,.9,c,line='CFC6B4' if c==CREME else None);text(s,.8+i*1.0,4.52,.95,.3,n,size=10,color='55605b')
text(s,.8,5.0,5.8,.6,'Verde e laranja vêm da marca atual. O latão aparece só em filetes.',size=14,color='55605b')
text(s,7.2,3.5,5.3,1,[[('Cormorant ',{}),it('Garamond','8A7143')]],size=40,font=SER)
text(s,7.2,4.3,5.3,.4,'Títulos e frases de impacto',size=14,color='55605b')
text(s,7.2,4.85,5.3,.5,'Inter',size=26,font=SAN,color=GRAF);text(s,7.2,5.45,5.3,.4,'Apoio, legendas e dados',size=14,color='55605b')
rect(s,.8,6.0,11.73,.01,'D4CBB8')
text(s,.8,6.2,11.7,.5,'Uma ideia por peça   ·   Espaço livre   ·   Filete de latão   ·   Fotografia real',size=16,color=GRAF,spacing=60)
# 4
s=slide(CREME,"[0:40] Aqui está como o sistema funciona nas duas marcas. A mesma base visual, para que se reconheça que são do mesmo grupo, mas com abordagens diferentes. Na Construtora: institucional, comercial e educativo, sempre com fatos reais, como os vinte anos e as metragens do Summit. Na Consórcios: planejamento, educação financeira e informação clara, sem promessas de contemplação ou rentabilidade. Os textos aqui são exemplos.")
frame(s,4,False);label(s,.8,1.4,'Como será aplicado',MUSGO)
def post(x,y,w,bg,fg,tag,runs,sub):
    h=w*1.25;rect(s,x,y,w,h,bg,line=None if bg!='FFFFFF' else 'D4CBB8')
    text(s,x+.2,y+.18,w-.4,.2,tag.upper(),size=7,color=fg,spacing=200);rect(s,x+.2,y+.42,w-.4,.01,LATAO)
    text(s,x+.2,y+.62,w-.4,1.0,[runs],size=17,font=SERL,color=fg,ls=.95)
    text(s,x+.2,y+h-.62,w-.4,.5,sub,size=8,color=fg)
for r,(name,y,rows) in enumerate([('WE CONSTRUTORA',2.1,[(VERDE,CREME,'Institucional',[('20 anos construindo o ',{}),it('Vale do Aço.')],'Inovação e compromisso com a qualidade.'),('FFFFFF',GRAF,'Comercial',[('Summit ',{}),it('Towers.','8A7143')],'Ipatinga. Apartamentos de 87 a 132 m².'),(AREIA,GRAF,'Educativo',[('Como ler uma ',{}),it('planta.','8A7143')],'Três pontos antes de decidir.')]),('WE CONSÓRCIOS',2.1,[(VERDE,CREME,'Institucional',[('Planejar antes de ',{}),it('decidir.')],'Clareza em cada etapa.'),('FFFFFF',GRAF,'Comercial',[('Conheça as ',{}),it('modalidades.','8A7143')],'Condições vigentes, sem letras miúdas.'),(AREIA,GRAF,'Educativo',[('Consórcio em 3 ',{}),it('perguntas.','8A7143')],'Como funciona, em linguagem simples.')])]):
    x0=.8+r*6.0;text(s,x0,y-.15,5,.3,name,size=11,color=MUSGO,spacing=300)
    for i,(bg,fg,tag,runs,sub) in enumerate(rows): post(x0+i*1.95,y+.75,1.8,bg,fg,tag,runs,sub)
text(s,.8,6.85,11.7,.3,'Exemplos ilustrativos. Dados comerciais de consórcios sujeitos a validação com a empresa.',size=10,color='55605b')
# 5
s=slide(VERDE,"[0:35] Para o conteúdo, proponho um equilíbrio: vinte e cinco por cento institucional, vinte e cinco educativo, vinte de autoridade, quinze de relacionamento e só quinze comercial. A ideia é que o perfil seja lido como referência, não como vitrine de ofertas. Essa proporção é um ponto de partida e será ajustada com os dados reais. E o cuidado essencial: consórcio como ferramenta de planejamento, nunca como promessa.")
frame(s,5,True);label(s,.8,1.5,'O que publicar')
text(s,.8,1.95,11.5,1.4,[[('Referência, não ',{}),it('vitrine.')]],size=60,color=CREME,font=SERL)
items=[('25%','Institucional','História, fundadores, valores'),('25%','Educativo','Como funciona, o que observar'),('20%','Autoridade','Processos, qualidade, equipe'),('15%','Relacionamento','Clientes, bastidores'),('15%','Comercial','Produtos e empreendimentos')]
for i,(p,t,d) in enumerate(items):
    x=.8+i*2.37;rect(s,x,3.9,2.15,.01,LATAO);text(s,x,4.05,2.15,.9,p,size=44,font=SERL,color=CREME);text(s,x,5.05,2.15,.35,t,size=16,color=CREME);text(s,x,5.45,2.1,.8,d,size=12,color='B7C2BC')
text(s,.8,6.6,11.7,.4,'Proporção inicial, a ajustar com os resultados. Consórcio apresentado como ferramenta de planejamento, sem promessas.',size=12,color='B7C2BC')
# 6
s=slide(CREME,"[0:35] Para mostrar que isso funciona de verdade, preparei um carrossel de quatro imagens. Começa com uma frase de abertura, desenvolve a ideia de planejamento, conecta com a história real da WE, os vinte anos, e fecha com a frase dos próprios fundadores, 'Transformar é o que nos move', e uma chamada discreta. É este o nível de comunicação que a WE pode ter, e ele está pronto para publicar.")
frame(s,6,False);label(s,.8,1.3,'Demonstração prática',MUSGO)
text(s,.8,1.65,6,.8,[[('Quatro imagens, ',{}),it('uma ideia.','8A7143')]],size=34,font=SERL)
for i in range(4):
    s.shapes.add_picture(str(out/'carrossel'/f'WE_Carrossel_0{i+1}.png'),Inches(.8+i*3.0),Inches(2.55),width=Inches(2.78))
text(s,.8,6.95,11.7,.3,'Carrossel 1080 × 1350 px, pronto para publicar.',size=10,color='55605b')
# 7
s=slide(VERDE,"[0:30] Para fechar: transformar é o que move a WE, e a comunicação pode refletir isso. A proposta é começar com uma imersão nos dois perfis, construir o sistema visual com modelos editáveis, rodar um piloto e evoluir mês a mês. Escopo e condições a gente define juntos. Eu adoraria conversar sobre como posso cuidar disso para a WE. Obrigado.")
frame(s,7,True)
text(s,.8,1.9,11.5,2.6,[[('Transformar é o que',{})],[('nos ',{}),it('move.')]],size=80,color=CREME,font=SERL,ls=.95)
steps=['Imersão','Sistema visual','Piloto','Evolução']
for i,t in enumerate(steps):
    x=.8+i*2.95;rect(s,x,5.2,2.7,.01,LATAO);text(s,x,5.3,2.7,.3,f'0{i+1}',size=11,color=LATAO,spacing=200);text(s,x,5.6,2.7,.4,t,size=20,font=SER,color=CREME)
text(s,.8,6.6,11.7,.4,'Vamos conversar sobre escopo e condições.',size=16,color='B7C2BC')
prs.save(str(out/'WE_Proposta_Identidade_Visual.pptx'))
