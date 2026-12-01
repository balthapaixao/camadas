# Backlog

Ordem = prioridade atual. Nada aqui entra antes de o teste de campo (PLANO-TESTE.md) dizer se vale.
**[Fato]** = verificado com fonte · **[Hipótese]** = precisa validar.

| # | Item | Por quê / nota | Depende de |
|---|---|---|---|
| 1 | **Modo conversa** (o guia puxa assunto com um gancho curto e uma pergunta; explica só quando pedem) | É o diferencial escolhido em 01/12/2026. Ver ARQUITETURA.md. Primeiro validar com o Mágico de Oz do plano de teste, sem código. | Resultado do teste |
| 2 | **Fichas de fatos por ponto, geradas offline** (5–10 fatos atômicos com fonte, mais gancho e pergunta pré-gerados) | Base da conversa sem alucinação e o maior corte de tokens: a maior parte das falas não chama LLM na hora. É pipeline de dados, a sua área. | — |
| 3 | **Reconhecimento por foto restrito aos pontos próximos** | **[Fato]** Identificar monumento pela câmera já é comum (Citypik cobre Barcelona e Madri; Dorai, Lumiro, Roam). **[Hipótese]** O diferente seria escolher entre os 10–20 candidatos num raio de 100 m, em vez de reconhecer o mundo todo: mais barato e mais certeiro em fachada de bairro. | 2 |
| 4 | **Voz neural** (TTS em servidor) | A troca de voz da v2.1 usa só as vozes do aparelho. Voz de qualidade exige um serviço pago e um servidor para guardar a chave (não dá para pôr a chave num site estático). | Servidor (proxy) |
| 5 | **Ponte de idioma** (histórias que só existem em ca/es, traduzidas e checadas) | **[Medido]** No Gòtic: 555 artigos em catalão, 329 em espanhol, 19 em português. | 2 |
| 6 | **Conquistas por lugar visitado** (gamificação) | Ideia de 01/12/2026. Exemplos: "10 histórias do bairro", "Gòtic completo", "a placa mais antiga". **[Fato]** "Colecionar" lugares já existe em apps de câmera (Landmark Identifier: AI Scan; TourLingo, com figurinhas). Cuidado com o "sadio": conquista sem notificação insistente e sem incentivar a andar olhando a tela. Também atrapalharia o teste agora (motivação externa mascara o interesse pela história). | Depois do teste |
| 7 | Filtrar "não-lugares" (instituições geolocalizadas na sede) | Generalitat, universidades e arquidiocese entram como ícone em Barcelona. Usar o Wikidata (instance of). | Calibração |
| 8 | Funcionar com a tela bloqueada | Limite do web app no iPhone: GPS e voz param. Só resolve com app nativo. | Decisão de seguir |
