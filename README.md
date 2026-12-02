# Camadas: protótipo de campo (Lisboa e Barcelona)

> **For contributors and AI agents (English):** start with [`AGENTS.md`](AGENTS.md), then [`handoff/STATUS.md`](handoff/STATUS.md). Shared docs live in [`docs/`](docs/) (decisions, architecture, backlog, event-log schema). Run `python3 scripts/handoff.py start` at the beginning of a session and `python3 scripts/handoff.py check` before opening a PR. This README below is the Portuguese field guide for the prototype.

Web app de um arquivo só (`index.html`) para abrir no celular. Ele usa o GPS, busca o que existe em volta e narra em voz alta quando você chega perto de cada ponto. Cada ponto fica em uma de 4 camadas; você liga e desliga cada camada.

## O que ele faz

- **Camadas calculadas por dados, não à mão.** A camada vem da audiência do artigo na Wikipédia do idioma escolhido (visitas nos últimos 30 dias):
  - 0 Ícones · 1 Conhecidos · 2 Da cidade · 3 Do bairro.
  - A camada 3 também recebe placas, memoriais e azulejos do OpenStreetMap que não têm artigo na Wikipédia. É a "curiosidade de bairro" mais barata de conseguir. Marcos que só têm nome (sem inscrição nem descrição) aparecem no mapa, mas por padrão não são narrados (Ajustes).
  - Os limites (em Ajustes) são **hipóteses para calibrar na rua**. Padrão (v2, medido com a API real em 01/12/2026): pt ≥1.000 / ≥300 / ≥60; es ≥2.000 / ≥500 / ≥80; en ≥2.000 / ≥700 / ≥120 visitas em 30 dias. Os da v1 (pt ≥8.000) eram ~5x altos.
  - Artigos que são a cidade, a região ou uma estação (ex.: "Barcelona", "Principado de Cataluña") são descartados.
- **Disparo por proximidade.** Raio padrão de 35 m (o dobro para ícones). Fila ordenada por camada e distância, e descarta o que ficou para trás.
- **Histórias curtas** (v3): cada ponto começa com um gancho de 2 frases. "Conta mais" toca o próximo trecho curto, quantas vezes a pessoa quiser.
- **Voz natural** (v3.7): os textos da memória são gerados antes como áudio com o Kokoro (`scripts/tts.py`, modelo aberto, Apache 2.0) e tocados como arquivos; onde ainda não há arquivo, fala a voz do celular. Também funcionam os botões do fone e da tela bloqueada.
- **Memória da cidade** (v3.4): nas áreas de teste, as histórias saem de `memoria/places/` — lugares coletados em todas as línguas da Wikipédia (`tools/collect.html`), unidos pelo Wikidata, com camada pela soma das visitas; texto escrito a partir dessa memória (inglês como pivô) e traduzido no fim para pt e es. Por enquanto: 15 lugares em Lisboa e 27 em Barcelona, ao longo das rotas. O resto ainda vem da Wikipédia ao vivo.
- **Gostei / Não curti** (v3.3): ficam marcados na história; "Não curti" numa história tocando passa para a próxima.
- **Idioma** (v3.2): seletor PT · EN · ES na barra de cima. Muda de uma vez a tela, a voz e a Wikipédia usada. A cidade não muda o idioma. O catalão saiu (D23).
- **Narração** com a voz do próprio celular (Web Speech API), no idioma escolhido. A voz é escolhida em Ajustes, com amostra; "Automática" prefere as vozes Premium/Aprimoradas do aparelho.
- **Modo simulação** com roteiros prontos (Lisboa: Praça do Comércio → Sé → Santa Luzia → Castelo; Barcelona: Pl. Catalunya → Catedral → Pl. del Rei → Santa Maria del Mar → Born). Tocar no mapa move o ponto. Serve para testar de casa.
- **Registro do teste:** botões Conta mais / Pular / Gostei / Não curti. Cada evento é salvo com a camada, a fonte, a audiência e a posição. O CSV ou JSON é baixado em Ajustes › Registro do teste.
  - Colunas da v1 mantidas na mesma ordem: `t, tester, mode, lang, type, key, title, layer, src, views, lat, lon`.
  - Novas na v2: `app` (versão), `session`, `city` (lis/bcn/outra, pela posição), `has_text`, `dist_m`; no evento `fetch`: `fetch_src, fetch_ms, fetch_new, fetch_l0..l3, coverage_m, fetch_err`; no evento `finished` (ouviu até o fim): `ok, listen_s, chars`; no `start`: `thresholds, radius, osm_no_text`.
  - Tipos de evento: `start, stop, fetch, narrated, finished, like, dislike, skip, deeper, layer_toggle, settings, teleport`.

Não tem servidor, cadastro, chave de API nem custo. Tudo vem em tempo real da API da Wikipédia e do Overpass (OSM). O Overpass público é instável (no teste de 01/12/2026 deu 502/504/timeout em alguns momentos): o app tenta três servidores, 9 s cada, e refaz em 20 s se todos falharem. A Wikipédia não depende dele.

## Como colocar no ar (5 minutos)

A localização só funciona em HTTPS. Escolha uma das opções:

**Opção A, GitHub Pages (recomendada, porque eu consigo atualizar depois):**
1. Crie um repositório público vazio, por exemplo `camadas`.
2. Suba o `index.html` na raiz.
3. Em Settings → Pages → Source, escolha "Deploy from a branch", `main`, `/ (root)`.
4. Abra `https://balthapaixao.github.io/camadas/` no celular e, no iPhone, use "Adicionar à Tela de Início".

**Opção B, Netlify Drop:** arraste a pasta para app.netlify.com/drop. Sai uma URL https na hora.

## Limitações conhecidas

- **Tela ligada:** no iPhone o GPS e a voz param com a tela bloqueada. O app pede para manter a tela acesa, mas leve o celular desbloqueado no bolso ou na mão.
- **Texto da Wikipédia lido em voz alta**, sem reescrita. Ele soa enciclopédico, e isso é de propósito: o teste mede se o *conteúdo* das camadas interessa, antes de gastar com o *estilo* da narração. A reescrita em tom de guia (com LLM) é o próximo passo, se o teste passar.
- **Barcelona em português tem pouca camada profunda.** A Wikipédia em pt cobre pouco o bairro. Em ca e es a cobertura é bem maior (medido em 01/12/2026, artigos geolocalizados distintos em 3 buscas ao longo do roteiro simulado: ca 555, es 329, pt 19). Isso é um achado em si: a lacuna de conteúdo por idioma é exatamente onde tradução e reescrita com LLM agregariam valor.
- **As vozes variam por aparelho.** O iPhone tem boas vozes pt-BR e es-ES.
- **Densidade no Gòtic.** O roteiro simulado de Barcelona (es, ~1,3 km) carregou ~380 pontos e 26 dispararam no raio de 35 m (com a simulação acelerada). A pé, cada extrato de 4 frases leva uns 30–45 s, o que dá 40–60 m de caminhada, então a fila vai descartar boa parte.
- **A fila prioriza a camada 0.** Com tudo ligado, ícones passam na frente e camadas 2–3 são descartadas mais vezes quando a área é densa. Compare camadas por taxa (gostei/ouvidos), não por contagem absoluta.
- **Ruído de "não-lugares".** Instituições com sede geolocalizada (Generalitat, universidades, arquidiocese) e linhas de metrô entram como pontos. Estações já são filtradas; o resto fica para a calibração decidir.

## Roteiro de teste nas duas cidades

> O plano detalhado de 2 semanas, com critérios de decisão, está em `docs/field-test-plan.pt.md`. As decisões e o porquê estão em `docs/DECISIONS.md`; o modo conversa proposto, em `docs/ARCHITECTURE.md`; as ideias para depois, em `docs/BACKLOG.md` (esses três em inglês). O resumo abaixo é o da v1.

**O que estamos testando (ver `ideias/guia-turistico-camadas.md`):**
- H3: as pessoas querem descer de camada, ou só ouvem os ícones?
- H1 (versão barata): a Wikipédia + OSM já dão camada 3 suficiente, ou precisa de conteúdo próprio?
- A diferença entre as cidades: Lisboa (turismo de miradouros e bairros históricos, mais caminhável) contra Barcelona (concentrado em Gaudí e no Gòtic).

**Calibração (você, sozinho, 1 tarde em cada cidade, começando por Barcelona):**
1. Faça o roteiro simulado em casa e ajuste os limites até a distribuição parecer certa (ex.: a Sagrada Família na camada 0, uma igreja de bairro na 2 ou 3).
2. Faça o mesmo roteiro a pé com o GPS real. Anote os falsos disparos, os pontos perdidos e o raio que funciona.
3. Anote os limites finais de cada idioma.

**Sessões com usuários (5 em cada cidade):**
- Perfil: metade turistas de verdade (hostel, free walking tour, Couchsurfing), metade moradores.
- 45 minutos de caminhada livre, com todas as camadas ligadas. Você vai junto, mas não interfere.
- Antes, digite o código do participante em Ajustes › Registro do teste. Depois, baixe o CSV.
- Entrevista de 5 minutos:
  1. Qual história você lembra?
  2. Teve algum momento em que você quis desligar?
  3. Usaria isso sozinho na próxima viagem?
  4. Pagaria? Quanto, por cidade ou por passeio?

**Métricas para comparar (a partir do CSV):**
- **Taxa de "Pular" e de "Gostei" por camada.** Se a camada 3 tiver "Gostei" igual ou maior que a camada 0, a tese das camadas se sustenta.
- **"Conta mais" por camada:** sinal de profundidade desejada.
- **Quantas camadas cada pessoa desligou, e quais.**
- **Pontos por km em cada camada e cidade:** mostra a densidade de conteúdo.

**Critério de decisão (proposta):** seguir se pelo menos 6 das 10 pessoas disserem que usariam de novo e a camada 2 ou 3 tiver avaliação líquida (gostei − não curti) positiva nas duas cidades. Caso contrário, rever o formato antes de investir em conteúdo.
