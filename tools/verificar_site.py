"""Confere se o site está pronto para ser copiado para outro servidor.

Uso:  python tools/verificar_site.py [pasta_do_site]
Sem dependências além do Python 3.

Verifica:
  1. Todo arquivo citado em index.html, styles.css e script.js existe,
     com o nome EXATAMENTE igual (maiúsculas/minúsculas contam em servidores Linux).
  2. Nenhum caminho começa com "/" ou aponta para o endereço provisório
     (github.io / localhost), o que quebraria em outro domínio ou subpasta.
  3. Lista arquivos de assets/ que não são usados (podem ser removidos ou mantidos).
Sai com código 1 se encontrar erro.
"""
from pathlib import Path
import re, sys


def analisar(root):
    fontes = ["index.html", "privacidade.html", "styles.css", "script.js"]
    padrao = re.compile(r"""(?:src|href|content)\s*=\s*["']([^"'#]+)["']|url\(\s*["']?([^"')]+)["']?\s*\)|["'`]((?:\./)?assets/[^"'`\s)]+)["'`]""")
    proibidos = re.compile(r"github\.io|localhost|127\.0\.0\.1", re.I)

    erros, citados = [], set()
    nomes_reais = {p.relative_to(root).as_posix(): p for p in root.rglob("*") if p.is_file() and ".git" not in p.parts}

    for nome in fontes:
        arq = root / nome
        if not arq.exists():
            erros.append(f"FALTA o arquivo principal {nome}")
            continue
        texto = arq.read_text(encoding="utf-8")
        for n, linha in enumerate(texto.splitlines(), 1):
            if proibidos.search(linha):
                erros.append(f"{nome}:{n} cita endereço provisório/local: {proibidos.search(linha).group(0)}")
            for m in padrao.finditer(linha):
                ref = next(g for g in m.groups() if g)
                ref = ref.split("?")[0].strip()
                if re.match(r"^(https?:|mailto:|tel:|data:|#|javascript:)", ref) or not ref:
                    continue
                if ref.startswith("/"):
                    erros.append(f"{nome}:{n} caminho absoluto '{ref}' quebra se o site ficar numa subpasta; use relativo")
                    continue
                if not re.search(r"\.[a-z0-9]{2,5}$", ref, re.I):
                    continue  # não é arquivo (ex.: content de meta)
                alvo = ref[2:] if ref.startswith("./") else ref
                citados.add(alvo)
                if alvo not in nomes_reais:
                    parecido = [k for k in nomes_reais if k.lower() == alvo.lower()]
                    if parecido:
                        erros.append(f"{nome}:{n} '{alvo}' difere em maiúsc./minúsc. de '{parecido[0]}' (quebra em Linux)")
                    else:
                        erros.append(f"{nome}:{n} arquivo citado não existe: '{alvo}'")

    # Logos que o script.js monta como 'assets/'+nome (mapa de estados)
    js = root / "script.js"
    if js.exists():
        for nome_img in set(re.findall(r"""["']([\w\-.]+\.(?:png|webp|jpe?g|svg))["']""", js.read_text(encoding="utf-8"))):
            alvo = "assets/" + nome_img
            citados.add(alvo)
            if alvo not in nomes_reais:
                erros.append(f"script.js cita a imagem '{nome_img}', que não existe em assets/")

    nao_usados = sorted(k for k in nomes_reais if k.startswith("assets/") and k not in citados)
    return citados, erros, nao_usados, root


if __name__ == "__main__":
    root = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent).resolve()
    citados, erros, nao_usados, root = analisar(root)
    print(f"Pasta: {root}")
    print(f"Arquivos citados e encontrados: {len(citados) - sum('não existe' in e or 'difere' in e for e in erros)}")
    if nao_usados:
        print(f"\nArquivos em assets/ não usados pela página ({len(nao_usados)}):")
        for k in nao_usados:
            print("  -", k)
    if erros:
        print(f"\nERROS ({len(erros)}):")
        for e in erros:
            print("  x", e)
        sys.exit(1)
    print("\nOK: nenhum link interno quebrado, nenhum caminho absoluto, nenhum endereço provisório.")
