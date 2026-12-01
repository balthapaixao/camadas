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
- **[Hipótese]** Ainda são chutes informados. A calibração na rua (PLANO-TESTE.md, seção 3) decide.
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

### D9. Diferencial: conversa, não aula (definido em 01/12/2026, 18h23)
- **Decisão (sua):** o guia puxa assunto com um gancho curto e uma pergunta, explica só quando pedem, e o tom é "mais sadio" do que um fluxo de explicações. Reconhecimento por foto conforme a cidade e o lugar, e uma arquitetura de micro-agentes para gastar pouco contexto.
- **[Fato]** Responder quando o usuário pergunta já é comum: Guidude, Matzu, Dorai, Audiala, Wexplo e Storia anunciam "pergunte qualquer coisa"; Dorai, Lumiro e Citypik (Barcelona e Madri) identificam monumento por foto. Nas páginas lidas, nenhum diz que o guia pergunta ou que fica quieto até ser chamado.
- **[Hipótese]** O estilo se copia com um prompt; o que sustenta a diferença é a base de fichas verificadas, o ranking de qual história contar e a visão restrita aos pontos próximos.
- **Consequência no teste:** cada sessão passa a ter uma metade narração e uma metade conversa, com você fazendo o papel do guia por telefone (Mágico de Oz). Sem código novo. Critérios em PLANO-TESTE.md, seção 6a.
- Arquitetura proposta em ARQUITETURA.md. Nada será construído antes do resultado.

### D10. Troca de voz (v2.1)
- Seletor de voz por idioma em Ajustes, com amostra. A opção "Automática" prefere vozes Premium/Aprimoradas/Neurais e descarta as de efeito (Bells, Zarvox…).
- **[Medido]** No Mac (navegador do app Claude), das 180 vozes do sistema sobram: pt Luciana (pt-BR) e Joana (pt-PT); es Mónica e Paulina; ca Montse; en Daniel, Karen, Moira, Rishi, Samantha.
- A voz em uso vai para os eventos `start` e `settings` (coluna nova `voice`). As colunas da v1 continuam iguais.
- Voz realmente natural (TTS neural) exige um serviço pago e um servidor: está no BACKLOG.md, item 4.

### D11. Gamificação vai para o backlog, não para o teste
- Conquistas por lugar visitado: BACKLOG.md, item 6.
- **Por quê:** agora ela atrapalharia a medição, porque a motivação de ganhar a conquista mascara se a história interessa. E "colecionar lugares" já existe em apps de câmera (Landmark Identifier: AI Scan, TourLingo).

### D12. Script do cache do OSM refeito
- A primeira versão fazia uma consulta grande por cidade e não terminava com o Overpass dando 502/504 (01/12/2026, 18h19, na sua máquina).
- Agora usa 9 blocos por cidade, até 8 tentativas por bloco em 4 servidores, com espera crescente, e uma nova execução retoma de onde parou. Foi testado com um servidor falso que falha uma em cada três chamadas.

### D13. Conceito ajustado depois das conversas com o ChatGPT e do estudo da Lore (01/12/2026, 18h29)
Suas respostas:
- **Experiência: híbrida.** O guia puxa assunto (gancho + pergunta), sugere perguntas e responde perguntas livres. Não é o "companheiro livre" que o ChatGPT marcou.
- **Ambição: validar barato primeiro.** Continua projeto de noites e fins de semana; "startup" só depois do teste. O "B2C / Startup" marcado na tela do ChatGPT não foi adotado como decisão.
- **Pergunta sem ficha verificada:** responde e avisa que não é de fonte verificada. **E** cada cidade ganha uma **memória de curiosidades**: fatos de contexto sem endereço, não só sobre as partes famosas, para que a maioria dessas perguntas tenha resposta com fonte.
- **Personalidades** (historiador, local, contador de histórias, família): backlog. No teste, uma só, a de "morador local".

**[Fato]** Escolher o narrador já existe (Pocket Tour Guide, What's That), e se vender como "companheiro que conversa" também (Matzu, Guidude). O estudo da Lore (Bella Goldberg) é uma referência de interface sem pesquisa nem teste com usuários. Dele aproveitamos: histórias perdidas guardadas, perguntas sugeridas, resposta em áudio, espera visível e permissões explicadas.

**Consequência no teste:** antes das sessões, montar à mão uma folha de 15–20 curiosidades por cidade, com fonte. Na metade conversa, anotar cada pergunta livre e se a resposta saiu da ficha, da folha ou de conhecimento geral. Isso mede se a memória da cidade é viável e de que tamanho precisa ser.

### D14. A memória da cidade inclui cultura viva; rascunho de Barcelona feito (01/12/2026, 18h36)
- **Decisão (sua):** além de história, arquitetura e nomes, a memória de curiosidades inclui **cultura viva** (festas, costumes, comida, o que os moradores fazem).
- **Regras que isso exigiu:**
  1. Cada item tem um campo de **validade**: perene, sazonal (quando faz sentido contar) ou "verificar" (horário ou data que muda, conferido antes de cada sessão).
  2. Cada item tem uma **confiança**: alta (fonte oficial ou mais de uma) ou média (lenda ou fonte única). **Lenda é narrada como lenda.**
  3. Temas sensíveis (guerra, mortes, 1714/Diada) têm uma nota de **cuidado**: tom sério, sem pergunta de adivinhação, sem tomar lado político.
  4. Nomes de bares ou lojas não entram sem verificação recente.
- **Rascunho:** `memoria/bcn.md`, com 20 itens (13 de história, arquitetura e nomes; 7 de cultura viva), cada um com fonte. Três deles são de dezembro (Fira de Santa Llúcia, caganer e tió) e combinam com as sessões de teste.
- **Conflito encontrado e resolvido:** Sant Felip Neri. A placa da prefeitura diz 42 mortos; o Time Out diz "mais de 200". Usamos a placa e registramos o conflito.
- **Mudança no teste:** a sexta 4/12 vira **revisão** do rascunho, não pesquisa do zero. O tempo de revisão é o novo dado para H1 (custo de manter a memória com um rascunho gerado por IA mais uma checagem humana).
