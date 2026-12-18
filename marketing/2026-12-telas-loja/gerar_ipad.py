"""Telas do iPad (2064x2752) no mesmo desenho das do iPhone.
1) sirva www/ na porta 8097 e rode capturar_telas_ipad.py numa pasta com raw/   2) python gerar_ipad.py <pasta raw>
"""
import asyncio, io, sys
from pathlib import Path
from PIL import Image
from playwright.async_api import async_playwright
AQUI = Path(__file__).resolve().parent; RAIZ = AQUI.parents[1]
RAW = Path(sys.argv[1]).resolve(); OUT = AQUI / 'ipad-2064x2752'; OUT.mkdir(exist_ok=True)
W, H, FW, B = 2064, 2752, 1500, 34
SLIDES = [
 ('01-jornada', 'A tabuada vira <em>aventura</em>', 'Fases, estrelas e criaturas para colecionar enquanto a criança aprende.', 1, 1),
 ('02-pergunta', 'Uma conta <em>de cada vez</em>', 'Dicas, ajuda e combos que deixam o treino divertido.', 0, 0),
 ('03-meta', '<em>Meta do dia</em> cumprida!', 'Poucos minutos por dia criam o hábito de estudar.', 0, 0),
 ('04-colecao', '<em>180 criaturas</em> para colecionar', 'Cada tabuada vencida libera novos amigos.', 0, 1),
 ('05-recordes', 'Cada conquista <em>conta</em>', 'Combos, partidas perfeitas e dias seguidos.', 0, 0),
 ('06-relatorio', 'Relatório para os <em>pais</em>', 'Precisão e progresso em cada tabuada, protegido por PIN.', 0, 0)]
CSS = f'''@font-face{{font-family:N;src:url({(RAIZ/'www/fonts/nunito-latin.woff2').as_uri()});font-weight:100 900}}
*{{box-sizing:border-box;margin:0}} body{{width:{W}px;height:{H}px;overflow:hidden;position:relative;background:#F3FBEA;color:#1F3A10;font-family:N}}
body.e{{background:radial-gradient(120% 70% at 50% 0%,#589733 0%,#2E7D00 60%);color:#fff}}
.b1{{position:absolute;border-radius:50%;width:1300px;height:1300px;right:-520px;top:1000px;background:radial-gradient(circle,#58CC024d,transparent 70%)}}
.m{{position:absolute;top:120px;width:100%;display:flex;justify-content:center;align-items:center;gap:26px;font:700 54px N}} .m img{{width:96px;border-radius:22px;box-shadow:0 6px 18px #0003}}
h1{{position:absolute;top:275px;width:100%;text-align:center;font:900 142px/1.05 N;letter-spacing:-2px;white-space:nowrap}} h1 em{{font-style:normal;color:#58CC02}} .e h1 em{{color:#FFD43B}}
p{{position:absolute;top:465px;width:100%;text-align:center;font:500 54px/1.3 N;color:#4B5E40}} .e p{{color:#E6FFD4}}
.f{{position:absolute;top:630px;left:{(W-FW)//2}px;width:{FW}px;padding:{B}px;border-radius:92px;background:linear-gradient(145deg,#2B3038,#0A0C10 40%,#1E2229);box-shadow:0 60px 120px #0000004d,0 0 0 4px #3A4049 inset}}
.f img{{display:block;width:100%;border-radius:60px}} .c{{position:absolute;right:30px;bottom:90px;width:560px;filter:drop-shadow(0 30px 40px #0005)}}'''
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': W, 'height': H})
        for i, t, s, e, c in SLIDES:
            html = (f'<meta charset=utf-8><style>{CSS}</style><body class="{"e" if e else ""}"><div class=b1></div><div class=m><img src="{(RAIZ/"assets/icon-only.png").as_uri()}">MultiplicaMente</div>'
                f'<h1>{t}</h1><p>{s}</p><div class=f><img src="{(RAW/(i+".png")).as_uri()}"></div>' + (f'<img class=c src="{(RAIZ/"www/img/corujao.webp").as_uri()}">' if c else ''))
            tmp = RAW / '_t.html'; tmp.write_text(html, encoding='utf-8'); await pg.goto(tmp.as_uri()); await pg.evaluate('document.fonts.ready')
            Image.open(io.BytesIO(await pg.screenshot())).convert('RGB').save(OUT / f'{i}.png')  # sem transparência: a Apple recusa alfa
        await b.close()
asyncio.run(main())
