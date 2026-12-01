# Backlog

Ordem = prioridade atual. Nada aqui entra antes de o teste de campo (PLANO-TESTE.md) dizer se vale. Ambição: validar barato primeiro (D13).
**[Fato]** = verificado com fonte · **[Hipótese]** = precisa validar.

| # | Item | Por quê / nota | Depende de |
|---|---|---|---|
| 1 | **Modo conversa híbrido**: o guia puxa assunto (gancho + pergunta), sugere perguntas e responde perguntas livres | Diferencial escolhido (D9, D13). Ver ARQUITETURA.md. Primeiro validar com o Mágico de Oz, sem código. | Resultado do teste |
| 2 | **Memória de curiosidades por cidade** + **fichas de ponto**, geradas offline e verificadas | Pedido de 01/12/2026: contexto por trás de cada cidade, com curiosidades e fatos interessantes, não só as partes famosas. Base para responder perguntas gerais com fonte e para puxar assunto entre pontos. Primeiro corte manual (15–20 por cidade) já entra no teste. | — |
| 3 | **Histórias perdidas**: lista "passou por aqui às 13h45" para ouvir depois | **[Medido]** No Gòtic, a fila descarta cerca de 9 em cada 10 pontos. Ideia do estudo da Lore. Barato de fazer no protótipo atual. | — |
| 4 | **Perguntas sugeridas** (3 por ponto, pré-geradas, com resposta pronta) | Conversa sem gastar token e sem risco de alucinação. Também da Lore. | 2 |
| 5 | **Reconhecimento por foto restrito aos pontos próximos** | **[Fato]** Identificar monumento pela câmera já é comum (Citypik, Dorai, Lumiro, Roam). **[Hipótese]** Escolher entre 10–20 candidatos num raio de 100 m é mais barato e certeiro em fachada de bairro. | 2 |
| 6 | **Voz neural** (TTS em servidor) | A v2.1 só escolhe entre as vozes do aparelho. Voz de qualidade exige um serviço pago e um servidor para guardar a chave. | Servidor |
| 7 | **Ponte de idioma** (histórias que só existem em ca/es, traduzidas e checadas) | **[Medido]** No Gòtic: 555 artigos em catalão, 329 em espanhol, 19 em português. | 2 |
| 8 | **Personalidades** (historiador, morador local, contador de histórias, guia para família) | Decidido em 01/12/2026: depois do teste; no teste, uma voz só, a de "morador local". **[Fato]** Escolher o narrador já existe (Pocket Tour Guide, What's That). Aqui seria só o tom sobre as mesmas fichas, sem mudar os fatos. | 1, 2 |
| 9 | **Funcionar com o app fechado** (notificação "você está perto de…", tela bloqueada) | Limite do web app no iPhone: GPS e voz param. Só resolve com app nativo. | Decisão de seguir |
| 10 | **Conquistas por lugar visitado** (gamificação) | Ideia de 01/12/2026. Exemplos: "10 histórias do bairro", "Gòtic completo". **[Fato]** "Colecionar" lugares já existe (Landmark Identifier: AI Scan; TourLingo). Sem notificação insistente, sem incentivar andar olhando a tela. Atrapalharia a medição do teste. | Depois do teste |
| 11 | Filtrar "não-lugares" (instituições geolocalizadas na sede) | Generalitat, universidades e arquidiocese entram como ícone em Barcelona. Usar o Wikidata (instance of). | Calibração |
