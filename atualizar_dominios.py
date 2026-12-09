import glob
import re
import urllib.request

DOMINIOS = [
    "http://rosstarget.cyou",
    "http://inverseyou.top",
    "http://selecaointegral.sbs",
    "http://prtas3.me",
    "http://cudcue.art",
]

CAMINHO_TESTE = "/m3u-ts/342250/Z69gka"


def encontrar_dominio_ativo():
    for dominio in DOMINIOS:
        url_teste = f"{dominio}{CAMINHO_TESTE}"
        try:
            req = urllib.request.Request(
                url_teste,
                headers={"User-Agent": "VLC/3.0.18 LibVLC/3.0.18"},
            )
            with urllib.request.urlopen(req, timeout=10) as resp:
                if resp.status == 200:
                    print(f"Domínio ativo encontrado: {dominio}")
                    return dominio
        except Exception as e:
            print(f"Falha em {dominio}: {e}")
    return None


dominio_ativo = encontrar_dominio_ativo()

if not dominio_ativo:
    raise RuntimeError("Nenhum dos domínios respondeu no momento.")

padrao_dominios = re.compile(
    r"https?://(?:inverseyou\.top|rosstarget\.cyou|selecaointegral\.sbs|prtas3\.me|cudcue\.art)",
    re.IGNORECASE,
)

for arquivo in glob.glob("*.m3u"):
    with open(arquivo, "r", encoding="utf-8", errors="ignore") as f:
        conteudo = f.read()

    novo_conteudo = padrao_dominios.sub(dominio_ativo, conteudo)

    if novo_conteudo != conteudo:
        with open(arquivo, "w", encoding="utf-8") as f:
            f.write(novo_conteudo)
        print(f"Atualizado: {arquivo}")
    else:
        print(f"Sem alterações: {arquivo}")