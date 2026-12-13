# Fontes

Ordem: **fonte oficial > portal do órgão > agregador**. Agregador descobre; o edital confirma prazo, valor e requisito.

## 1. Concursos

Oficiais:
- Diário Oficial da União — https://www.in.gov.br (editais federais saem aqui primeiro)
- Portal do MEC e páginas "Concursos" de cada IF e universidade federal — os editais docentes muitas vezes só saem lá
- Centro Paula Souza — https://www.cps.sp.gov.br (concursos ETEC/FATEC)
- **Universidades municipais da Grande SP (concurso docente, toda execução):** USCS (São Caetano; banca Instituto Mais, https://www.imais.org.br), Centro Universitário Fundação Santo André, e outras autarquias municipais. Busque "<instituição> concurso professor edital" e também a página de concursos do Instituto Mais. Os editais nomeiam as áreas por eixo ("Engenharia – Materiais, Segurança…", "Produção…", "Fundamentos Físicos"): **não busque só "engenharia civil"**. (USCS Edital 03/2026 foi perdido por isso em 12/2026.)
- **Tutoria e professor EaD (UAB, IFs):** muitas seleções aceitam **qualquer graduação**; não restrinja a busca a engenharia. O `docencia_sp.py` lê o feed do PEBSP (https://www.pebsp.com/feed/). (IF Baiano Edital 236/2026 foi perdido por isso.)
- UNIVESP — processos seletivos (Supervisor Pedagógico e outros) em https://univesp.br e no Cebraspe (https://www.cebraspe.org.br/concursos/ — procure UNIVESP_26_PSS / UNIVESP_27_PSS); publicação no DOE-SP
- Diários oficiais estaduais e municipais
- Bancas: Cebraspe, FGV, FCC, Vunesp, Cesgranrio, IBFC, IDECAN, Instituto AOCP

Agregadores (descoberta):
- PCI Concursos, Concursos no Brasil, Folha Dirigida

Universidades estaduais (concurso efetivo e seleção de professor visitante — muitas vezes só no site da própria universidade ou no diário oficial do estado, sem aparecer em agregador):
- Bahia: UESC (https://www.uesc.br — "Editais"), UESB, UNEB, UEFS; Diário Oficial da Bahia
- São Paulo: Unesp, Unicamp, USP (DOE-SP, seção "Concursos"); Paraná: UEL, UEM, UEPG, Unioeste; Rio: UERJ, UENF
- Termos: "professor visitante engenharia civil edital", "REDA professor visitante engenharia", "concurso docente engenharia civil universidade estadual"

Para concurso docente, busque **o edital da edição anterior do mesmo órgão** para ver peso da prova de títulos e concorrência histórica. É onde o perfil dele decide.

Termos de busca úteis: "professor efetivo engenharia civil", "EBTT edificações", "magistério superior construção civil", "engenheiro civil analista", "perito engenharia tribunal".

## 2. Sistema S

Cada entidade publica em portal próprio, geralmente como "Comunicado" ou "Processo Seletivo Externo". Não saem no DOU. Verifique um por um:

- Sebrae-SP — https://sebrae.com.br/sp/sobre-nos/trabalhe-conosco/vagas-efetivas-2026 (página em JavaScript: curl volta vazio; use `node sebrae.js`. Cada processo tem status "INSCRIÇÕES ABERTAS/ENCERRADAS"; requisitos no Anexo I do PDF COMUNICADO. Registre no relatório que o Sebrae-SP foi checado, mesmo sem vaga)
- Sebrae Nacional e demais estaduais — cada um tem seu "Trabalhe Conosco"
- Senai, Sesi e IEL — portais estaduais (FIESP/SP, FIEMG, FIRJAN etc.)
- **Sesc-SP** — vagas efetivas CLT em https://www.reachr.com.br/sesc-sp/ (página em JavaScript: use `node sesc.js`; "Nenhuma vaga foi encontrada" = sem vagas). Aviso de novas seleções também em https://www.sescsp.org.br/oportunidades-de-trabalho/.
- **Senac-SP** — portal de vagas próprio ainda não localizado (sp.senac.br não tem "trabalhe conosco"; "anuncio-de-vagas" é para empresas anunciarem vagas a alunos). Descobrir por WebSearch "Senac São Paulo processo seletivo docente" até achar o portal.
- Sesi/Senai-SP — todas as vagas (inclusive bancos de talentos de instrutor) em https://sesisenaisp.empregare.com/pt-br/vagas?pagina=1 (2, 3, 4…); o "Trabalhe conosco" de sp.senai.br redireciona para lá. Seleções maiores do Sesi-SP já saíram pelo Cebraspe
- Senac e Sesc — portais estaduais
- Sest/Senat, Sescoop
- Faculdade Sebrae (SP) — vagas de professor adjunto: comunicados do Sebrae-SP ("Trabalhe Conosco", PDFs numerados NNN_2026) e site da banca RBO Concursos, onde é feita a inscrição
- Credenciamento de instrutores e consultores do Sebrae (editais estaduais de credenciamento de pessoa jurídica para consultoria e instrutoria) — exige saída da ativa, marque como tal
- ALI — Agentes Locais de Inovação: portais estaduais do Sebrae e bancas do processo, para acompanhar o cronograma

Bancas que operam esses processos: RBO, IBFC, Instituto AOCP, FCC, Vunesp. Vale checar as páginas delas também.

Atenção: prazos de inscrição do Sistema S costumam ser curtíssimos, às vezes uma semana. Essa trilha justifica a varredura diária sozinha.

## 3. Contratação pública

- **PNCP** — https://pncp.gov.br/app/editais — portal oficial da Lei 14.133/2021. Filtre `status=recebendo_proposta`. Há API pública de consulta (Swagger em https://pncp.gov.br/api/consulta/swagger-ui/index.html); prefira a API à interface.
  - Limitação: nem todo município publica lá.
- Compras.gov.br — dispensa eletrônica e pregões federais
- Editais de credenciamento: buscar em portais de tribunais (TJSP, TRF3, TRTs), prefeituras da região e órgãos estaduais. Termos: "credenciamento perito", "credenciamento engenheiro", "chamamento público laudo"
- Cadastro de perito judicial: TJSP, TRF3, varas trabalhistas
- Plataformas de disputa: Licitações-e, BLL, Portal de Compras Públicas, BNC, BEC/SP

- **UNOPS (ONU) — escritório do Cone Sul, Brasil** — contratos individuais LICA, muitos home-based, para projetos com ministérios brasileiros (engenheiro civil, estrutural, geotécnico, gestão de construção, apoio à gestão de projetos, arquitetura escolar). Janela de inscrição de ~2 semanas. **Rode `python3 unops.py` em toda execução** (se o portal recusar com erro 406, não force: anote no relatório e use WebSearch "UNOPS Brazil home based" + impactpool): lê as ~75 vagas abertas do portal e lista as home-based e as do Brasil. Abra cada link novo com WebFetch (detalhe: /careersmarketplace/JobDetail/<slug>/<id>). Descoberta extra: https://www.impactpool.org. Prazo é meia-noite de Copenhague. Contrato LICA é remunerado e costuma ser em tempo integral — sinalize compatibilidade com a Marinha (retainer = sob demanda, verificar).

Antes de avaliar chance, consulte **atas e resultados de certames anteriores do mesmo órgão para o mesmo objeto** — é o melhor indicador de quantos concorrem.

## 4. Bolsas e fomento

- CAPES — gov.br/capes
- CNPq — gov.br/cnpq (chamadas públicas)
- FAPESP — fapesp.br (ele está em SP; concorrência menor que chamada nacional)
- Demais FAPs estaduais
- Pró-reitoria de pesquisa da UFSCar — editais internos, os menos disputados de todos
- FINEP, Sebrae (fomento a projeto e inovação)
- ANTAC, IBRACON — prêmios e chamadas da área
- Internacionais: DAAD, Chevening, Fulbright, Erasmus Mundus (checar exigência de TOEFL iBT/IELTS antes de reportar)

### Bolsista em convênios (toda execução)

- **Fundação PATRIA** (convênios com Marinha/CTMSP e Aeronáutica/DCTA) — rode `NODE_PATH=$(npm root -g) node patria.js`: lista bolsas e vagas abertas com data final. Edital em PDF: `https://sistemas.patria.org.br/repository//tmp/EDITAL<NN><PROJETO><ANO>ass.pdf` (ex.: EDITAL12FORNIT2026ass.pdf). Leia o local de atuação: a mesma bolsa costuma sair em editais separados por cidade.
- **FDTE** (Poli-USP; convênio 2130 com o CTMSP, bolsas P&D na área nuclear) — chamadas públicas numeradas em https://www.fdte.org.br/transparencia/portal-da-transparencia/procedimentos-licitatorios/ (a 20ª encerrou em 08/2026; P&D B = R$ 6.500, A = R$ 7.750) e vagas em https://www.fdte.org.br/vagas/. Use `curl`.
- **FAPESP Oportunidades** — https://fapesp.br/oportunidades/ (bolsas TT, PD, JP abertas em projetos; quase todas pedem dedicação exclusiva — sinalize). Filtre por engenharia, construção, materiais, incêndio, gestão, educação.
- **Bolsas EaD que aceitam quem tem outro vínculo (as mais compatíveis com a Marinha)** — remotas, carga parcial, bolsa CAPES/UAB ou do próprio programa:
  - UNIVESP — facilitador e editais da PRPG em https://univesp.br (ele já foi facilitador/tutor 2023-2025)
  - UAB/CAPES nas universidades: Unesp EaD (https://processoseletivo.ead.unesp.br), UFSCar SEaD, Unifesp, UFABC, IFSP; e fora de SP com atuação remota: UFMG DEDD (https://www.ufmg.br/dedd), UFMT SETEC (https://setec.ufmt.br), UFSC, UFF/CEDERJ. Cargos: professor formador, professor conteudista, tutor, coordenador de tutoria, designer instrucional. Busque "edital professor formador UAB engenharia 2026", "edital conteudista UAB 2026".
- **Fundações de apoio em SP** (projetos com bolsa; checar quando der, filtrar pela compatibilidade):
  - FUSP — https://www.fusp.org.br (USP); AUSPIN tem seleção de bolsista em fluxo contínuo
  - FIPT — https://www.fipt.org.br (IPT; construção civil, materiais, incêndio)
  - FAI-UFSCar — editais publicados em sistemas.fai.ufscar.br (programa PACTec com IFSP, inclusive campi da capital)
  - FapUnifesp, Fundunesp, FIPE, Fundação Vanzolini, Fundação Ezute (defesa; costuma ser CLT)
- Fora de SP, só se remota: FUNDEP (UFMG), FAPEU e FEESC (UFSC), FINATEC (UnB), FAURGS (UFRGS) — fazem muitos projetos com ministérios.

## 5. Emprego privado

- LinkedIn Jobs, Gupy, Vagas.com, InfoJobs, Catho
- **LinkedIn sem login (funciona com curl):** busca `https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search?keywords=<termo>&location=S%C3%A3o%20Paulo%2C%20Brasil&f_TPR=r604800&start=0` (vagas da última semana) e detalhe `https://www.linkedin.com/jobs-guest/jobs/api/jobPosting/<id>` (descrição completa e se ainda aceita candidaturas). Termos úteis: engenheiro orçamento, engenheiro planejamento obras, engenheiro contratos, professor engenharia civil, professor segurança do trabalho.
- Páginas de carreira de construtoras, incorporadoras, gerenciadoras e consultorias de contratações públicas
- Faculdades privadas com EaD: portais de "trabalhe conosco"

### Docência em universidades privadas de SP (toda execução)

1. **Rode `python3 gupy.py`** — lê as páginas Gupy de FMU, Cogna, Yduqs, Cruzeiro do Sul, Ânima, Unicid, PUC-SP, Ibmec, UniFECAF, Ceunsp, Facens e Senac e lista as vagas de docência em SP. Abra cada link novo (fora de `vistas.txt`) e confira requisitos. Se achar outra universidade no Gupy, acrescente o subdomínio em `PAGINAS`.
2. **Rode `python3 docencia_sp.py`** — lista PDFs novos da página docente do Mackenzie e vagas novas de professor de engenharia no LinkedIn (API pública, Grande SP). **Mackenzie** não usa Gupy: editais em https://www.mackenzie.br/processos-seletivos/docente (Processo Seletivo Docente Unificado, PSDU, um por semestre; o 2026.2 já foi concluído; o do ciclo anterior saiu em 12/12/2025 — IN-RE-131/2025 —, então o 2027.1 deve sair em meados de dezembro de 2026). Inscrição por e-mail à unidade (Escola de Engenharia: engenharia@mackenzie.br). O WebFetch corta a página; use `curl` e procure links de PDF com "Edital".
3. **UNIP e Uninove** — não usam Gupy nem publicam edital de graduação de forma visível. Busque "UNIP professor engenharia vaga" / "Uninove professor engenharia vaga" no WebSearch e em LinkedIn/Indeed.
4. **LinkedIn** — coberto pelo `docencia_sp.py` (API pública sem login; se der 429, espere e rode de novo). Abra o detalhe em `/jobs-guest/jobs/api/jobPosting/<id>` antes de reportar.
6. **Centro Paula Souza (Etec/Fatec)** — coberto pelo `docencia_sp.py`, que lê o portal central https://urhsistemas.cps.sp.gov.br/dgsdad/SelecaoPublica/ (listas CPD = concurso docente efetivo; PSS/PSSAD = processo seletivo simplificado, prazo determinado). Reporte CPD na área dele; PSS é temporário (regra "nunca substituto") e só entra como informação, salvo se ele pedir. As seleções abrem em dezembro e fecham na 1ª quinzena de janeiro. Edital em PDF no link "Detalhes" de cada linha.
7. FEI, Mauá, FIAP, Insper, Belas Artes, São Camilo: páginas "trabalhe conosco" próprias, sem lista de vagas estática (a da FEI não mostra vagas; a da Mauá dá 404; Uninove fora do ar em 27/11/2026). **Vagas.com** também é varrido pelo `docencia_sp.py` (a São Judas publicou "Engenheiro Docente" lá em 08/12/2025). **De novembro a fevereiro (temporada das seleções)**, faça toda segunda um WebSearch "<instituição> processo seletivo docente 2027" para FEI, Mauá, Uninove, UNIP, São Judas/Anhembi e Belas Artes.

### Trabalho remoto (toda execução)

- `python3 unops.py` (home-based) e `python3 gupy.py` (já lista vagas remotas de docência).
- LinkedIn sem login com `geoId=106057199` (Brasil) e `f_WT=2` (remoto) — **o filtro erra**: abra o detalhe e confirme "remoto/home office" no texto antes de reportar.
- Bancos de elaboradores de questões das bancas (Cebraspe, FGV Conhecimento, Vunesp, FCC, IBFC, Instituto AOCP, RBO) — cadastro de especialistas pagos por questão; procure "banco de elaboradores", "cadastro de colaboradores elaboração de itens".
- **Inep — Ceres/BNI-ES (elaborador e revisor de itens do Enade):** aceita Engenharia Civil; exige docência no ensino superior nos últimos 24 meses (tutoria EaD não conta). Edital anual: o 186/2025 ficou aberto de 15/12/2025 a 13/02/2026, em http://bni.inep.gov.br/inscricao. Procure o próximo a partir de dezembro (Diário Oficial / portal do Inep). Remoto e compatível com a Marinha.
- Conteudista/autor EaD: páginas de carreira de Yduqs, Cogna (Sagah), Ânima, Cruzeiro do Sul Virtual, UNIVESP; editais UAB de professor conteudista.
- Agregadores de vagas remotas no Brasil: remotar.com.br, trampos.co (filtrar engenharia, gestão de projetos, educação).

## 6. PJ / consultoria privada

Trilha sem portal centralizado — a maior parte não aparece sem rede de contatos. Ainda assim, dá pra varrer:

- LinkedIn: posts de escritórios de advocacia da construção e engenharia buscando assistente técnico, ou de construtoras/incorporadoras buscando laudo/avaliação avulsa (sujeito a bloqueio de acesso automatizado — ver nota técnica abaixo)
- Seguradoras e resseguradoras: páginas de "credenciamento de peritos/avaliadores" (ex.: engenharia de risco, vistoria predial)
- Escritórios de advocacia especializados em direito da construção e perícia técnica: páginas de "trabalhe conosco" ou parcerias
- Associações e conselho: SindusCon-SP, CREA-SP (comunicados, editais de credenciamento privado, bolsa de oportunidades se houver)
- Comunidades técnicas: ANTAC, IBRACON, ABECE — editais de consultoria e chamadas para pareceristas
- Termos de busca úteis: "assistente técnico perícia construção", "credenciamento perito seguradora", "laudo incêndio estrutura contratar", "consultoria orçamento obras PJ"

Limite honesto: é a trilha mais fraca em cobertura automatizada. Trate como complementar — sinalize no relatório quando a varredura ficou rasa por falta de fonte, em vez de forçar resultado.

## Notas técnicas

- LinkedIn, Lattes e vários portais bloqueiam acesso automatizado. Quando o WebFetch falhar, registre no rodapé como não verificado — nunca preencha de memória.
- Diários oficiais e PDFs de edital são as fontes mais confiáveis e menos bloqueadas. Prefira-os.
