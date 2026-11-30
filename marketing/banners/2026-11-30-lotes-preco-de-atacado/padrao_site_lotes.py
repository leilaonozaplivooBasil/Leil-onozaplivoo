# Banner "ARREMATE LOTES · PREÇO DE ATACADO" no MESMO PADRÃO dos banners do site (molde ../../semana-2026-11-16/sabado-21-11-pcx/fonte/padrao_site.py):
# cenário fotográfico (gerado no Gamma, sem pessoas/marcas) + personagem recortado à esquerda + texto à direita em Anton (branco 3D e dourado 3D),
# frase com o preço, botão verde neon, risco dourado e rodapé. Uso: padrao_site_lotes.py <menor lance> <fundo_leila.jpg> <fundo_leiloeiro.jpg>
import os, sys, numpy as np
from PIL import Image, ImageFilter
MOLDE = '/home/user/Leil-onozaplivoo/marketing/semana-2026-11-16/sabado-21-11-pcx/fonte/padrao_site.py'
src = open(MOLDE).read().split("\nif '1' in SO")[0]; g = {'__file__': MOLDE, '__name__': 'x'}; exec(compile(src, 'molde', 'exec'), g); globals().update({k: v for k, v in g.items() if not k.startswith('__')})
OUT = os.path.dirname(os.path.abspath(__file__)); LANCE = sys.argv[1]; FUNDO_A, FUNDO_B = sys.argv[2], sys.argv[3]
def recorte(arq, alt, limpa=False):
    p = Image.open(arq).convert('RGBA')
    if limpa:   # tira o halo claro que sobrou do recorte da Leila
        a = np.array(p).astype(float); borda = np.array(p.getchannel('A').filter(ImageFilter.MinFilter(41))) < 128
        claro = (a[..., :3].min(2) > 150) & ((a[..., :3].max(2) - a[..., :3].min(2)) < 45); a[..., 3][borda & claro] = 0; p = Image.fromarray(a.astype('uint8'))
        p.putalpha(p.getchannel('A').filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.2)))
    p = p.crop(p.getbbox()); p = p.resize((int(p.width * alt / p.height), alt), Image.LANCZOS)
    if limpa:   # a foto da Leila termina num corte reto à direita: some aos poucos nos últimos 140 px
        a = np.array(p).astype(float); r = np.clip((p.width - np.arange(p.width)) / 140, 0, 1); a[..., 3] *= r[None, :]; p = Image.fromarray(a.astype('uint8'))
    return p
def personagem(arq, alt, xc, limpa=False):
    p = recorte(arq, alt, limpa); c = novo(); x, y = int(xc - p.width / 2), H - p.height
    s = Image.new('RGBA', (W, H)); s.paste((0, 0, 0, 140), (x + 22, y + 14), p.split()[3]); c.alpha_composite(s.filter(ImageFilter.GaussianBlur(26)))
    luz = Image.new('RGBA', (W, H)); luz.paste((255, 215, 140, 70), (x - 10, y - 6), p.split()[3]); c.alpha_composite(luz.filter(ImageFilter.GaussianBlur(18)))   # contraluz dourado
    c.alpha_composite(p, (x, y)); return c
def banner(nome, fundo, arq, alt, xc, limpa=False):
    salvar(nome, [('foto', foto(fundo)), ('escurece', escurecer()), ('personagem', personagem(arq, alt, xc, limpa)), ('logo', logo()),
        ('titulo-1', branco3d((CX, 435), 'ARREMATE LOTES', caber('ARREMATE LOTES', AN, 170, 760))),
        ('titulo-2', ouro3d((CX, 610), 'NO ATACADO.', caber('NO ATACADO.', AN, 200, 760))),
        ('frase', frase(760, [('Lances a partir de só ', BR), (f'R$ {LANCE}!', OURO)])),
        ('botao', botao(900, 'VER LOTES · DÊ SEU LANCE')), ('risco', risco(968)),
        ('rodape', rodape('móveis, eletro e tecnologia · o preço de mercado de cada item à vista'))])
def banner_foto(nome, fundo):   # foto inteira do Gamma (personagem já na cena)
    salvar(nome, [('foto', foto(fundo)), ('escurece', escurecer()), ('logo', logo()),
        ('titulo-1', branco3d((CX, 435), 'ARREMATE LOTES', caber('ARREMATE LOTES', AN, 170, 760))),
        ('titulo-2', ouro3d((CX, 610), 'NO ATACADO.', caber('NO ATACADO.', AN, 200, 760))),
        ('frase', frase(760, [('Lances a partir de só ', BR), (f'R$ {LANCE}!', OURO)])),
        ('botao', botao(900, 'VER LOTES · DÊ SEU LANCE')), ('risco', risco(968)),
        ('rodape', rodape('TVs, geladeiras, lavadoras, fogões, pneus e mais · produtos de saldo'))])
g['OUT'] = OUT
if len(sys.argv) > 4 and sys.argv[4] == 'foto':
    banner_foto('C-lotes-atacado-LEILA-cena', FUNDO_A); banner_foto('D-lotes-atacado-LEILOEIRO-cena', FUNDO_B); sys.exit()
OUT_MOLDE = OUT
g['OUT'] = OUT
banner('A-lotes-atacado-LEILA', FUNDO_A, '/home/user/Leil-onozaplivoo/marketing/semana-2026-11-09/quarta-11-11-iphone18/fonte/fotos/leila-apontando-4x.png', 980, 690, True)
banner('B-lotes-atacado-LEILOEIRO', FUNDO_B, '/home/user/Leil-onozaplivoo/marketing/marca/leiloeiro-martelo-sem-fundo.png', 820, 380)
