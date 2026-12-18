"""Publica uma correção do app (só www/) sem build novo nem revisão das lojas.

Uso:  python scripts/publicar_correcao.py "o que mudou"
Depois: git add ota && git commit && git push   (o GitHub Pages publica em 1 a 2 minutos)

- Vale só para quem tem a MESMA versão da loja (versionName do android/app/build.gradle).
- Serve para HTML, CSS, JS, textos, imagens e sons. Plugin novo, permissão, ícone ou preço: build novo.
- O app baixa só os arquivos que mudaram e aplica na abertura seguinte (ver "CORREÇÃO SEM BUILD NOVO" no index.html).
- Para desfazer: volte o www/ ao que era (git) e publique de novo; sai como uma correção de número maior.
"""
import hashlib, json, pathlib, re, subprocess, sys, tempfile

RAIZ = pathlib.Path(__file__).resolve().parent.parent
WWW, OTA = RAIZ / 'www', RAIZ / 'ota'
TEXTO = {'.html', '.js', '.css', '.json', '.svg', '.txt'}


def conteudo(f):
    """Mesmos bytes do build (o Codemagic usa fim de linha LF; o Windows, CRLF): assim só baixa o que mudou."""
    b = f.read_bytes()
    return b.replace(b'\r\n', b'\n') if f.suffix in TEXTO else b


def conferir_js():
    """Erro de sintaxe no index.html derrubaria a correção: barra antes de publicar."""
    html = (WWW / 'index.html').read_text(encoding='utf-8')
    for i, js in enumerate(re.findall(r'<script>(.*?)</script>', html, re.S)):
        with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False, encoding='utf-8') as t:
            t.write(js)
        r = subprocess.run(['node', '--check', t.name], capture_output=True, text=True)
        pathlib.Path(t.name).unlink()
        if r.returncode:
            sys.exit(f'Erro no <script> {i + 1} do index.html:\n{r.stderr}')


def main():
    if len(sys.argv) != 2 or not sys.argv[1].strip():
        sys.exit(__doc__)
    conferir_js()
    versao = re.search(r'versionName "([\d.]+)"', (RAIZ / 'android/app/build.gradle').read_text(encoding='utf-8')).group(1)
    ios = set(re.findall(r'MARKETING_VERSION = ([\d.]+);', (RAIZ / 'ios/App/App.xcodeproj/project.pbxproj').read_text(encoding='utf-8')))
    if ios != {versao}:
        sys.exit(f'Versões diferentes: Android {versao}, iPhone {ios}')

    alvo = OTA / f'{versao}.json'
    anterior = int(json.loads(alvo.read_text(encoding='utf-8'))['version']) if alvo.exists() else 0
    (OTA / 'arquivos').mkdir(parents=True, exist_ok=True)
    arquivos = []
    for f in sorted(p for p in WWW.rglob('*') if p.is_file()):
        b = conteudo(f)
        h = hashlib.sha256(b).hexdigest()
        destino = OTA / 'arquivos' / h
        if not destino.exists():
            destino.write_bytes(b)
        arquivos.append({'n': f.relative_to(WWW).as_posix(), 'h': h})
    alvo.write_text(json.dumps({'version': str(anterior + 1), 'nota': sys.argv[1].strip(), 'files': arquivos},
                               ensure_ascii=False, indent=1) + '\n', encoding='utf-8', newline='\n')

    # Apaga arquivos que nenhuma versão usa mais
    usados = {a['h'] for j in OTA.glob('*.json') for a in json.loads(j.read_text(encoding='utf-8'))['files']}
    for f in (OTA / 'arquivos').iterdir():
        if f.name not in usados:
            f.unlink()
    print(f'Correção {anterior + 1} da versão {versao} pronta em ota/. Falta: git add ota, commit e push.')


if __name__ == '__main__':
    main()
