import asyncio, re, sys
from playwright.async_api import async_playwright
S = 3
async def play(pg, table, shots=None, n_shot=None):
    await pg.evaluate(f"startGame({table})"); await pg.wait_for_timeout(1500)
    k = 0
    for _ in range(80):
        if not await pg.evaluate("document.getElementById('sGame').classList.contains('active')"): break
        ok = await pg.evaluate("(()=>{const b=document.getElementById('a0');return b&&!b.disabled&&!waitNext})()")
        if not ok:
            clicou = await pg.evaluate("(()=>{const b=[...document.querySelectorAll('.modal-ov.open button')].find(b=>/CONTINUAR/i.test(b.textContent));if(b){b.click();return true}return false})()")
            await pg.wait_for_timeout(800 if clicou else 400)
            continue
        k += 1
        if shots and k == n_shot:
            await pg.wait_for_timeout(300); await pg.screenshot(path=shots)
        await pg.evaluate("(()=>{const q=GS.questions[GS.cur];const a=q.ans!==undefined?q.ans:q.a*q.b;for(let i=0;i<4;i++){const b=document.getElementById('a'+i);if(parseInt(b.textContent)===a){b.click();return}}})()")
        await pg.wait_for_timeout(600)
    print('table', table, 'perguntas', k)
    await pg.wait_for_timeout(2500)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        ctx = await b.new_context(viewport={'width':412,'height':895}, device_scale_factor=S, locale='pt-BR', timezone_id='America/Sao_Paulo')
        pg = await ctx.new_page()
        pg.on('pageerror', lambda e: print('ERR', str(e)[:150]))
        pg.on('dialog', lambda d: asyncio.ensure_future(d.dismiss()))
        await ctx.add_init_script("try{localStorage.setItem('mm_cupom_premium','1')}catch(e){}")
        await pg.goto('http://127.0.0.1:8095/'); await pg.wait_for_timeout(2500)
        await pg.screenshot(path='raw7/00-entrada.png')
        await pg.fill('#newName', 'Helena'); await pg.fill('#newPin', '1234')
        await pg.evaluate("createProfile()"); await pg.wait_for_timeout(3000)
        await pg.screenshot(path='raw7/01-home-novo.png')
        for i, t in enumerate([2, 3, 4, 5, 6]):
            await pg.evaluate("document.querySelectorAll('.modal-ov.open').forEach(m=>m.classList.remove('open'))")
            await play(pg, t, shots='raw8/02-pergunta.png' if t == 6 else None, n_shot=8)
            if t == 2: await pg.screenshot(path='raw8/03-meta.png')
            await pg.evaluate("document.querySelectorAll('.modal-ov.open').forEach(m=>m.classList.remove('open'))")
            await pg.evaluate("show('sHome'); try{renderHome()}catch(e){}"); await pg.wait_for_timeout(1500)
        await pg.evaluate("document.querySelectorAll('.modal-ov.open').forEach(m=>m.classList.remove('open'))")
        await pg.wait_for_timeout(800); await pg.screenshot(path='raw8/01-jornada.png')
        for nome, aba in (('04-colecao', 'Coleção'), ('05-recordes', 'Recordes')):
            await pg.locator('#sHome').get_by_text(aba).first.click(); await pg.wait_for_timeout(1500)
            await pg.evaluate("document.querySelectorAll('.modal-ov.open').forEach(m=>m.classList.remove('open'))")
            await pg.screenshot(path=f'raw8/{nome}.png')
        await pg.evaluate("try{renderDash()}catch(e){console.log(e)}; show('sDash')"); await pg.wait_for_timeout(2000)
        await pg.evaluate("document.querySelectorAll('.modal-ov.open').forEach(m=>m.classList.remove('open'))")
        await pg.screenshot(path='raw8/06-relatorio.png')
        await b.close()
asyncio.run(main())
