#!/usr/bin/env python3
"""Docência privada em SP fora do Gupy: Mackenzie (PSDU) e LinkedIn (vagas de professor de engenharia).
Uso: python3 docencia_sp.py  ->  só o que ainda não está em vistas.txt.
Complementa o gupy.py. Rodar em toda execução; de novembro a fevereiro é a temporada das seleções 2027.1."""
import html
import pathlib
import re
import time
import urllib.parse
import urllib.request

BASE = pathlib.Path(__file__).parent
VISTAS = (BASE / "vistas.txt").read_text(encoding="utf-8")
UA = {"User-Agent": "Mozilla/5.0"}


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40).read().decode("utf-8", "replace")


# 1) Mackenzie: PDFs de edital docente na página de processos seletivos
try:
    t = get("https://www.mackenzie.br/processos-seletivos/docente")
    pdfs = sorted(set(re.findall(r'href="([^"]+\.pdf)"', t)))
    pdfs = [p if p.startswith("http") else "https://www.mackenzie.br" + p for p in pdfs]
    pdfs = [p for p in pdfs if re.search(r"PSDU|Docente|Edital", p, re.I)]
    novos = [p for p in pdfs if p not in VISTAS]
    print(f"## Mackenzie: {len(pdfs)} PDFs de processo docente na página, {len(novos)} novos")
    for p in novos:
        print("NOVO", p)
except Exception as e:
    print("!! Mackenzie: não consegui ler", e)

# 2) LinkedIn (API pública sem login): professor/docente de engenharia na Grande SP, última semana
TERMOS = ["professor engenharia civil", "docente engenharia", "professor construção civil",
          "professor gestão de projetos", "professor universitário engenharia"]
FORA = re.compile(r"medicina|enfermagem|odonto|fisioterap|direito|psicolog|nutri|educação física|"
                  r"veterin|fonoaudiolog|ensino fundamental|ensino médio|EF1|EF2|infantil|idiomas|inglês|escola|col[ée]gio|"
                  r"Fundação Bradesco|ginecolog|contabilidade|ciberseguran|security|sistemas de informação|computação", re.I)
vistos = set()
print("## LinkedIn (docência, última semana)")
for termo in TERMOS:
    time.sleep(3)  # a API devolve 429 se apertar demais
    url = ("https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search?"
           + urllib.parse.urlencode({"keywords": termo, "location": "São Paulo, Brasil", "f_TPR": "r604800"}))
    try:
        h = get(url)
    except Exception as e:
        print(f"!! LinkedIn '{termo}': {e}")
        continue
    for card in h.split("<li")[1:]:
        m = re.search(r'href="(https://[a-z]+\.linkedin\.com/jobs/view/[^"?]+)', card)
        jid = re.search(r"(\d{6,})", m.group(1)) if m else None
        if not jid or jid.group(1) in vistos or jid.group(1) in VISTAS:
            continue
        vistos.add(jid.group(1))

        def campo(c):
            r = re.search(r'class="' + c + r'[^"]*"[^>]*>(.*?)</', card, re.S)
            return " ".join(html.unescape(re.sub("<[^>]+>", "", r.group(1) if r else "")).split())

        titulo = campo("base-search-card__title")
        if not re.search(r"professor|docente|instrutor|tutor|coordenador de curso", titulo, re.I) or FORA.search(titulo + ' ' + campo('base-search-card__subtitle')):
            continue
        print(f"NOVO {titulo} | {campo('base-search-card__subtitle')} | {campo('job-search-card__location')} | "
              f"https://www.linkedin.com/jobs/view/{jid.group(1)}")

# 3) Vagas.com: a São Judas (Ânima) publicou "Engenheiro Docente" aqui em 08/12/2025 (ciclo 2026.1).
print("## Vagas.com (docência em engenharia)")
for slug in ["vagas-de-engenheiro-docente", "vagas-de-docente-engenharia", "vagas-de-professor-engenharia",
             "vagas-de-professor-engenharia-civil"]:
    time.sleep(2)
    try:
        t = get(f"https://www.vagas.com.br/{slug}")
    except Exception as e:
        print(f"!! Vagas.com {slug}: {e}")
        continue
    for caminho in sorted(set(re.findall(r'/vagas/v\d+/[a-z0-9-]+', t))):
        url = "https://www.vagas.com.br" + caminho
        nome = caminho.split("/")[-1].replace("-", " ")
        if (url in VISTAS or url in vistos or not re.search(r"docente|professor|instrutor|coordenador de curso", nome)
                or re.search(r"estagi|tecnico|jovem|aprendiz|ensino fundamental|infantil|tecnologia da informacao", nome)):
            continue
        vistos.add(url)
        print(f"NOVO {nome} | {url}")

# 4) Centro Paula Souza (Etec/Fatec): portal central de seleções. CPD = concurso docente (efetivo, o que o perfil quer);
#    PSS/PSSAD = processo seletivo simplificado (prazo determinado, até 1 ano + 1): só informativo, pela regra "nunca substituto".
#    As seleções abrem em dezembro e fecham na 1ª quinzena de janeiro.
import unicodedata
CPS = "https://urhsistemas.cps.sp.gov.br/dgsdad/SelecaoPublica/"
LISTAS = {"ETEC/CPD/Abertos.aspx": "CPD efetivo Etec", "FATEC/CPD/Abertos.aspx": "CPD efetivo Fatec",
          "ETEC/PSS/Abertos.aspx": "PSS temporário Etec", "FATEC/PSS/inscricoesabertas.aspx": "PSS temporário Fatec",
          "PSSAD/Abertos.aspx": "PSS temporário (adm.)"}
AREA = re.compile(r"constru|edifica|engenharia civil|seguranca do trabalho|desenho tecnico|orcament|estrutur|materiais de constru|"
                  r"topograf|concreto|obra|predia|mecanica dos solos|incendio|gestao de projetos", re.I)


def sem_acento(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn").lower()


print("## Centro Paula Souza (Etec/Fatec)")
for pagina, tipo in LISTAS.items():
    try:
        t = get(CPS + pagina)
    except Exception as e:
        print(f"!! CPS {pagina}: {e}")
        continue
    for linha in re.findall(r"<tr[^>]*>(.*?)</tr>", t, re.S):
        c = [" ".join(html.unescape(re.sub("<[^>]+>", " ", x)).split()) for x in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", linha, re.S)]
        if len(c) < 9 or c[2].startswith("CÓD"):
            continue
        area = " ".join(c[8:])
        chave = f"CPS {c[5]}"
        # Filtra pelo nome da disciplina (c[8]); a coluna de áreas da Fatec traz "Infraestrutura e Gestão de TIC" e gera ruído.
        if not (AREA.search(sem_acento(c[8])) or "engenharia civil e construcao" in sem_acento(area)) or chave in VISTAS:
            continue
        print(f"NOVO [{tipo}] {c[4]} | {c[3][:50]} | edital {c[5]} | {c[6]} a {c[7]} | {area[:120]} | {chave}")

# 5) PEBSP (portal de educação, RSS): seleções de tutor/professor EaD (UAB, IFs) e concursos docentes de qualquer área.
#    Muitas tutorias UAB aceitam qualquer graduação; não filtre por "engenharia civil" aqui.
#    Incluído em 13/12/2026 depois de o radar perder a tutoria EaD do IF Baiano (Edital 236/2026).
print("## PEBSP (tutoria EaD e seleções docentes)")
try:
    x = get("https://www.pebsp.com/feed/")
    for item in re.findall(r"<item>(.*?)</item>", x, re.S):
        tit = html.unescape(re.sub(r"<!\[CDATA\[|\]\]>", "", (re.search(r"<title>(.*?)</title>", item, re.S) or [0, ""])[1])).strip()
        link = (re.search(r"<link>(.*?)</link>", item, re.S) or [0, ""])[1].strip()
        if link in VISTAS or not re.search(r"tutor|professor formador|conteudista|sele[çc][ãa]o de professor|concurso.*professor|professor.*concurso|docente", tit, re.I):
            continue
        print(f"NOVO {tit} | {link}")
except Exception as e:
    print("!! PEBSP:", e)
