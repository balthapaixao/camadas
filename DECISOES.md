# Decisões do projeto Camadas

Formato: data · decisão · por quê · como desfazer. Fatos medidos estão marcados **[Medido]**; suposições, **[Hipótese]**.

## 01/12/2026: protótipo v2 e preparação do teste de campo

### D1. Protótipo publicado no GitHub Pages, repo `balthapaixao/camadas`
- **Por quê:** a localização só funciona em HTTPS, e com o repo eu consigo atualizar o app direto.
- **Como desfazer:** apagar o repo ou desligar o Pages em Settings → Pages.

### D2. Busca na Wikipédia em duas etapas (`list=geosearch` + `prop=pageviews` por lotes de 50)
- **[Medido]** A v1 usava `generator=geosearch` com continuação. Cada página de continuação refaz a busca geográfica e a Wikimedia responde `cirrussearch-too-busy-error` (HTTP 200 com erro no corpo). A v1 tratava isso como "nada por perto": Lisboa e Barcelona em catalão chegaram vazias no primeiro teste, e as páginas que perdiam a audiência caíam na camada 3 por engano.
- **[Medido]** Com a busca em duas etapas e novas tentativas, a busca levou 1,5–4 s e não falhou em nenhuma das rodadas.

### D3. Limites das camadas recalibrados com dados reais
- **[Medido]** Audiência em 30 dias (API da Wikipédia, conferida com a API REST da Wikimedia, diferença < 4%): Castelo de São Jorge (pt) 1.604; Torre de Belém (pt) 2.432; Praça do Comércio (pt) 1.347; Sé de Lisboa (pt) 866; Sagrada Família (es) 13.222; Casa Batlló (es) 4.299; Santa María del Mar (es) 2.327; Catedral (es) 2.165; Palau de la Música (ca) 825; Catedral (ca) 399.
- Com os limites da v1 (pt ≥ 8.000), nenhum ponto de Lisboa chegava à camada 0. Eram uns 5x altos.
- **Novos padrões:** pt 1.000/300/60 · es 2.000/500/80 · ca 600/150/30 · en 2.000/700/120.
- **[Hipótese]** Ainda são chutes informados. A calibração na rua (PLANO-TESTE.md, dias 1 e 8) decide.
- Limites salvos no celular pela v1 são descartados (`thv` = 2).

### D4. Filtrar artigos que não são "lugar"
- **[Medido]** O artigo "Barcelona" (cidade, 64 mil visitas em en) e "Principado de Cataluña" estão geolocalizados no centro e disparavam como ícone. Estações de metrô enchiam a fila no Gòtic.
- Filtro pelo `type` do geosearch: city, adm*, country, state, region, railwaystation, e `dim` ≥ 10 km (menos eventos).
- **Pendente:** instituições (Generalitat, universidades, arquidiocese) ainda entram. Decidir na calibração, olhando o "Não curti".

### D5. Overpass com espelhos, tentativas separadas e cache estático para as áreas de teste
- **[Medido]** Em 01/12/2026, entre 17h e 17h45 (hora de Madri), 5 de 10 buscas do OSM feitas pelo app falharam nos três servidores (502, 504 ou mais de 9 s); as que deram certo levaram 9–18 s. O `overpass-api.de` quase sempre falhou; o que respondeu foi o espelho `maps.mail.ru`. A Wikipédia não falhou nenhuma vez.
- O app tenta três servidores (9 s cada) e refaz em 20 s se todos falharem, sem segurar a Wikipédia.
- Dentro das áreas de teste, o app lê `osm/lis.json` e `osm/bcn.json` se existirem (gerados por `scripts/osm_cache.py`, que precisa rodar na sua máquina, porque o ambiente de desenvolvimento não alcança o Overpass).
- **Por quê o cache:** o teste é sobre a camada 3; se metade das sessões ficar sem placas por falha de servidor, o resultado não mede o conteúdo.
- **Descartado:** uma GitHub Action agendada que regeraria o cache e faria commit sozinha. Foi bloqueada e, de todo modo, era um robô escrevendo no repo sem você ter pedido.

### D6. Marcos do OSM sem texto não são narrados por padrão
- **[Medido]** Num raio de 1 km do roteiro de Barcelona, 78 de 101 marcos do OSM sem link para a Wikipédia só têm nome. Em Lisboa, 10 de 71. A narração deles é "Memorial. Memorial sem texto registrado.", o que puniria a camada 3 por um motivo que não é o conteúdo.
- Ficam no mapa. Há um ajuste para ligar.

### D7. Correção de narrações cortadas
- **[Medido]** No roteiro simulado, 7 de 26 narrações começavam e eram cortadas em menos de 1 s por outra, sem registro de "Pular". Isso inflava "ouvidas" e derrubava a taxa de conclusão.

### D8. Registro (CSV) ampliado, colunas da v1 preservadas
- Mantidas, na mesma ordem: `t, tester, mode, lang, type, key, title, layer, src, views, lat, lon`.
- Novas: `app, session, city, has_text, dist_m`; eventos `fetch` (com `fetch_src, fetch_via, fetch_ms, fetch_new, fetch_l0..l3, coverage_m, fetch_err`) e `finished` (ouviu até o fim, com `listen_s, chars`); `start` registra `thresholds, radius, osm_no_text`.
- **Mudança de significado:** na v1 a coluna `city` só existia no evento `start` e repetia o modo. Agora vem da posição em todos os eventos.
- `analise/analisa.py` lê CSVs da v1 e da v2.

### D9. O diferencial ainda não está escrito
- O primeiro prompt pedia para explicar "o que os concorrentes não fazem" e o trecho veio em branco. O plano de teste (PLANO-TESTE.md, seção 1) lista três candidatos e o que cada um exige. **Escolher um antes da primeira sessão com usuário**, porque muda o roteiro e o critério de sucesso.
