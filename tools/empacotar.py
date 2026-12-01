"""Gera o pacote de transferência do site para outro servidor/domínio.

Uso:  python tools/empacotar.py
Resultado: ../03_Entrega/pacote-site-grupo-lopes-AAAA-MM-DD/ e o .zip correspondente.

Só entram no pacote os arquivos que a página usa (nada de .git, rascunhos,
validações ou imagens órfãs). Antes de empacotar, roda a verificação de links;
se houver erro, o pacote não é gerado.
"""
from pathlib import Path
from datetime import date
import shutil, sys, zipfile

aqui = Path(__file__).resolve().parent
raiz = aqui.parent
sys.path.insert(0, str(aqui))
from verificar_site import analisar  # noqa: E402

citados, erros, nao_usados, _ = analisar(raiz)
if erros:
    print("Pacote NÃO gerado. Corrija antes:")
    for e in erros:
        print("  x", e)
    sys.exit(1)

nome = f"pacote-site-grupo-lopes-{date.today():%Y-%m-%d}"
destino = raiz.parent / "03_Entrega" / nome
if destino.exists():
    shutil.rmtree(destino)
site = destino / "site"
(site / "assets").mkdir(parents=True)

arquivos = ["index.html", "privacidade.html", "styles.css", "script.js", ".htaccess", "robots.txt"]
arquivos += sorted(c for c in citados if c.startswith("assets/"))
for rel in arquivos:
    shutil.copy2(raiz / rel, site / rel)

shutil.copy2(raiz / "HOSPEDAGEM.md", destino / "LEIA-ME-HOSPEDAGEM.md")
shutil.copy2(aqui / "verificar_site.py", destino / "verificar_site.py")

linhas = [f"Pacote {nome}", f"Total de arquivos para subir (pasta site/): {len(arquivos)}", ""]
total = 0
for rel in arquivos:
    tam = (site / rel).stat().st_size
    total += tam
    linhas.append(f"{tam:>10,} bytes  {rel}".replace(",", "."))
linhas += ["", f"Tamanho total: {total/1024/1024:.1f} MB"]
(destino / "MANIFESTO.txt").write_text("\n".join(linhas) + "\n", encoding="utf-8")

zip_path = destino.with_suffix(".zip")
if zip_path.exists():
    zip_path.unlink()
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
    for p in sorted(destino.rglob("*")):
        if p.is_file():
            z.write(p, Path(nome) / p.relative_to(destino))

print(f"Pacote: {destino}")
print(f"Zip:    {zip_path} ({zip_path.stat().st_size/1024/1024:.1f} MB)")
print(f"Arquivos para subir: {len(arquivos)} | fora do pacote (não usados): {len(nao_usados)}")
