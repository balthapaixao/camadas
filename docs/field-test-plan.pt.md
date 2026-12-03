# Plano de teste de campo: 2 semanas, Barcelona e Lisboa

> **English summary:** two-week field test (2026-12-02 → 12-13) with 5 participants per city (Barcelona, then Lisbon). Each session = 20 min of app narration + 20 min of Balthazar acting as a conversational guide by phone (Wizard of Oz), then a short interview. Pass/fail criteria are fixed in §6 (6a: is conversation the differentiator? 6b: do deep layers interest people?). This file stays in Portuguese because it is read live during sessions.

Período: quarta 2/12 a domingo 13/12/2026. Decisão: segunda 14/12.
Versão do app: v3.9 ou posterior (`balthapaixao.github.io/camadas`): ganchos curtos, "Conta mais" por trechos, camadas independentes, 20 s de silêncio entre histórias, resumo do passeio. Teste com a mesma versão nas duas cidades. Registro e análise: `analise/analisa.py`.

**Premissa:** você vai a Lisboa no fim de semana de 11 a 13/12. Se não der, veja "Plano B" no fim.

---

## 1. O que o teste precisa provar

**Diferencial definido em 01/12/2026:** o Camadas **conversa** em vez de dar aula. O guia puxa assunto com um gancho curto e uma pergunta, explica só quando a pessoa pede e afirma só o que está numa ficha com fonte. Detalhes em docs/ARCHITECTURE.md.

**[Fato]** Conversar, no sentido de "pergunte e o guia responde", já existe em vários apps (Guidude, Matzu, Dorai, Audiala, Wexplo, Storia), e identificar monumento pela foto também (Citypik, Dorai, Lumiro). Nas páginas desses apps, nenhum diz que o guia **pergunta** ou que fica quieto até ser chamado. Esse é o espaço. Ele se copia fácil, então o teste precisa mostrar que vale e a vantagem tem de vir dos dados.

O teste precisa provar, nesta ordem:

| # | Pergunta | Como o teste responde |
|---|---|---|
| **C1** | As pessoas **preferem** conversar a ouvir narração, andando pela rua? | Cada pessoa faz metade do passeio de cada jeito (seção 4) e diz qual preferiu. |
| **C2** | Ser perguntado **não irrita** ("parece prova", "me deixa em paz")? | Taxa de perguntas ignoradas; "quis desligar?" na entrevista. |
| **C3** | A conversa faz a pessoa **lembrar mais**? | Histórias lembradas sem pista, por metade. |
| **H3** | Elas querem descer de camada, ou só ouvem ícones? | O registro do app (camadas 0–3), como antes. |
| **H1** | Há conteúdo de bairro suficiente para sustentar a conversa? | Densidade de pontos da camada 3 com texto por 10 min. |

O que **este teste não responde:** se um LLM conversa tão bem quanto você (a metade "conversa" é você fazendo o papel do guia, então é o **teto** da ideia: se nem assim ganhar da narração, a ideia não se sustenta); se alguém paga (H4); se os concorrentes erram no bairro (H2).

## 2. Calendário

| Dia | Onde | O quê | Tempo |
|---|---|---|---|
| Qua 2 ou Qui 3, noite | casa | Rodar `python3 scripts/osm_cache.py`, fazer commit e push. Começar o recrutamento **das duas cidades** (seção 4). Preparar o termo de consentimento (1 parágrafo). Ensaiar o papel de guia por telefone com um amigo (15 min). | 1h30 |
| Sex 4, noite | casa | **Revisar a folha de curiosidades de Barcelona** (`memoria/bcn.md`, rascunho com 20 itens e fontes): conferir cada fonte, cortar o que não for bom, reescrever os ganchos no seu jeito, conferir as datas da Fira e o horário das sardanas. Anote o tempo de revisão: isso mede H1 para a memória da cidade. Depois: simulação de Barcelona com os limites atuais, conferir as âncoras da seção 3 e traçar a rota fixa no mapa. | 2h15 |
| **Sáb 5**, manhã | Barcelona | **Calibração** (seção 3), em es e en; escolher a voz em Ajustes. Se der tempo: a mesma rota com 2 concorrentes que conversam (ex.: Guidude, Audiala), para ver como é a conversa deles. Ajustar limites e raio; **congelar a versão** (`git tag teste-bcn`). | 3–4h |
| Sáb 5, tarde · Dom 6 · Ter 8 | Barcelona | **5 sessões** (seção 4), de ~1h15 cada (2 × 20 min + entrevista). Dia 8 é feriado na Espanha e em Portugal (Imaculada Conceição), bom para pegar moradores. | 1h15 por sessão |
| Seg 7 a Qua 9, noites | casa | Rodar `analisa.py` nos CSVs de Barcelona; transcrever entrevistas. Corrigir só bugs; **não mexer em limites nem no raio** antes de Lisboa. | 2h |
| Qui 10 | casa | Confirmar os participantes de Lisboa. Conferir `osm/lis.json`. **Folha de curiosidades de Lisboa** (azulejos, terremoto de 1755 e a Baixa pombalina, calçada portuguesa, Alfama que sobreviveu ao terremoto…), com fonte. | 2h |
| **Sex 11** | Lisboa | **Calibração** de Lisboa (pt e en). `git tag teste-lis`. | 3h |
| **Sáb 12 · Dom 13** | Lisboa | **5 sessões.** | 1h15 por sessão |
| **Seg 14**, noite | casa | Análise conjunta e decisão (seção 6). Registrar em docs/DECISIONS.md. | 2h |

---

## 3. Calibração (você sozinho, uma vez por cidade)

**Rota fixa por cidade, ~2 km, que será a mesma nas sessões:**
- Barcelona, antes das sessões (D28, 2026-12-02): teste prático. Balthazar anda sozinho o trecho inteiro, do metrô Poble Sec até o fim da Carrer de Balmes (Pl. John F. Kennedy), pelo caminho que faz normalmente. Sem rota fixa e sem âncoras. Cerca de 5 km, 1 h a pé. **Atenção:** de Aragó até o fim de Balmes (2,6 km) a memória da cidade ainda não tem histórias (backlog 17); até lá, ligar "Fora da memória, ler Wikipédia e OSM ao vivo" em Ajustes.
- Lisboa: Praça do Comércio → Rua Augusta → Sé → Miradouro de Santa Luzia → Castelo → Mouraria (Largo da Severa).

A de Lisboa fica dentro da caixa do cache do OSM. As sessões com participantes usam as rotas fixas de sempre (Barcelona: Pl. Catalunya → Portal de l'Àngel → Catedral → Pl. del Rei → Via Laietana → Santa Maria del Mar → Passeig del Born) e as âncoras abaixo; o teste prático não usa âncoras.

**Âncoras (onde cada ponto deveria cair).** Ajuste os limites até que pelo menos 8 de 9 caiam na faixa esperada. A audiência atual é de 01/12/2026.

| Cidade (idioma) | Camada 0 | Camada 1 | Camadas 2–3 |
|---|---|---|---|
| Lisboa (pt) | Castelo de São Jorge (1.604), Praça do Comércio (1.347), Praça D. Pedro IV (1.203) | Sé de Lisboa (866), Elevador de Santa Justa (580), Convento do Carmo (594) | Igreja de Santa Luzia (70), Padrão da Légua (56), Arco Escuro (12) |
| Barcelona (es) | Catedral (2.165), Santa María del Mar (2.327), Casa Batlló (4.299) | Palau de la Música (1.578), La Rambla (1.092), Pl. Catalunya (630) | Casa Padellás (184), Capilla de Santa Ágata (179), Sepulcro de Santa Eulalia (59) |

Com os limites v2, todas essas âncoras já caem onde deveriam. A calibração na rua serve para ver se a experiência confirma isso.

**Na rua, com GPS real, anote:**
1. **Falsos disparos:** história de algo que você não consegue ver nem identificar de onde está. Meta: menos de 1 em 5.
2. **Perdidos:** ponto que você passou na frente e não tocou. Se for muito, suba o raio de 35 para 45 m.
3. **Ritmo:** narrações por 10 minutos. Se for mais de 8 sem respiro, baixe o raio ou desligue a camada 2 só no Gòtic, e anote isso como achado de densidade.
4. **Não-lugares:** instituições (Generalitat, universidades, arquidiocese) que tocam como "ícone". Liste para filtrar.
5. **Bateria:** % no início e no fim, com a tela ligada. Se gastar mais de 25% por hora, avise os participantes para virem com bateria cheia.
6. **Voz:** se a voz en/es do seu iPhone soa aceitável.

Depois disso, **congele**: os mesmos limites, raio e versão para as 5 sessões da cidade. Ajuste no meio invalida a comparação.

---

## 4. Sessões com usuários (5 por cidade)

**Perfil:** 3 turistas de verdade + 2 moradores em cada cidade. Turistas: free walking tours (aborde no fim do tour), hostels, Couchsurfing Hangouts, grupos de Meetup de expatriados. Moradores: amigos de amigos, de preferência alguém que **não** seja da área de tecnologia.

**Idioma:** cada pessoa escolhe PT, EN ou ES no seletor da barra de cima (fica na coluna `lang` do CSV). Em Barcelona isso vai misturar es e en; o catalão saiu na v3.2 (D23). O efeito do idioma entra na análise.

**Antes (5 min):**
- Termo de consentimento: o app grava posição e cliques no celular; os dados ficam com você, anonimizados por código.
- Código do participante em Registro (ex.: `B1`…`B5`, `L1`…`L5`).
- Explicação de uma frase: "ele conta histórias dos lugares quando você passa perto; numa parte do passeio eu vou fazer o papel do guia pelo telefone; use os botões se quiser; pode desligar camadas". **Não** explique o que cada camada significa nem que o teste é sobre profundidade ou conversa.
- Fone de ouvido, bateria acima de 70%, tela sempre ligada.

**Durante (2 × 20 min, Mágico de Oz):** a pessoa anda pela rota no ritmo dela e pode desviar. O passeio tem duas metades, e a ordem alterna entre participantes (B1, B3, B5 começam pela narração; B2 e B4, pela conversa; o mesmo em Lisboa):
- **Narração:** o app sozinho, como está. Você vai uns 10 m atrás, sem interferir.
- **Conversa:** a pessoa fica numa ligação com você pelo fone; você anda uns 10 m atrás com o app aberto **no seu celular** e faz o papel do guia. Regras para você não virar professor:
  - Quando um ponto disparar, fale **uma frase de gancho + uma pergunta**, usando só o texto que o app mostra. Exemplo: "Essa placa é de 1686 e manda as carruagens darem ré. Por que você acha que Lisboa precisava disso?"
  - Se a pessoa responder, comente em uma frase e ofereça até 3 caminhos ("quer saber quem pôs a placa, o que tinha aqui antes, ou seguimos?"). Se pedir "conta mais", leia o texto do app. Se não responder em uns 5 s, siga em frente e não insista.
  - Tom de **morador local**, uma personalidade só para todos (D13).
  - **Pergunta livre** (ex.: "por que os prédios são coloridos?"): responda primeiro com a **folha de curiosidades da cidade** (preparo, abaixo) e cite a fonte em poucas palavras. Se não estiver lá, responda com o que você sabe e **diga** que não é de fonte verificada. Anote a pergunta e de onde saiu a resposta (ficha / folha / geral).
  - Entre um ponto e outro, se passarem mais de 3 minutos sem gancho, pode puxar uma curiosidade da folha que combine com o que se vê.
  - No máximo um gancho a cada 2 minutos, mesmo se o app disparar mais. Escolha o que parecer mais curioso.
  - Nunca apresente como fato algo que você não sabe; "não sei" também é resposta.
- Anote num papel, por metade: ganchos feitos, perguntas respondidas, "conta mais" pedidos, e momentos em que a pessoa para para olhar algo, ri, comenta, tira o fone ou olha o celular por mais de 10 s.
- Registro: na metade narração, o app roda no celular da pessoa com o código `B1-n`; na metade conversa, roda no seu, com `B1-c` (assim ficam registrados os pontos que dispararam e os que você usou). Os botões Gostei/Pular da metade conversa são seus: marque "Gostei" quando a pessoa responder com interesse e "Pular" quando ignorar.

**Depois (até 10 min), nesta ordem:**
1. "Me conta uma ou duas histórias que você ouviu." (lembrança **sem pista**: anote o título; depois você marca a camada e a metade.)
   Só **depois** desta pergunta, toque em **Ver seu passeio** no celular da pessoa e mostre o resumo (trajeto, histórias por camada). Antes, ele daria pistas e estragaria a lembrança livre (v3.9, D35).
2. "Qual metade você preferiu, a que só contava ou a que conversava? Por quê?"
3. "Teve algum momento em que você quis desligar ou que a pergunta incomodou? Por quê?"
4. "Teve alguma que você queria ouvir mais?"
5. "Você usaria isso sozinho na próxima cidade ou bairro?" (sim / talvez / não)
6. "Quanto pagaria, se pagaria, por isso numa cidade?" (resposta aberta, depois a escada €0 / €3 / €5 / €10)
7. "Quer que eu te mande quando tiver [outro bairro / outra cidade]? Deixa um e-mail." **Esse é o sinal de verdade:** deixar o e-mail custa algo; dizer "pagaria" não custa nada.

Baixe o CSV logo depois da sessão e apague o registro antes da próxima pessoa.

---

## 5. O que medir

Do CSV (`python3 analise/analisa.py dados/*.csv`). As taxas são por pessoa e resumidas pela mediana:

| Métrica | Como | Por que importa |
|---|---|---|
| **Conclusão** por camada | `finished` ÷ `narrated` | Medida principal de atenção; não depende de a pessoa lembrar de apertar botão. |
| **Pulos** por camada | `skip` ÷ `narrated` | Rejeição ativa. |
| **Saldo** por camada | (`like` − `dislike`) ÷ `narrated` | Gosto declarado. Espere poucos cliques. |
| **Conta mais** por camada | `deeper` ÷ `narrated` (e quantos trechos por história: `part`) | Sinal de profundidade desejada. Na v3 é o principal: o gancho é curto de propósito. |
| **Parou perto** por camada | `dwell` ÷ `narrated` (v3.9, D34; coluna "parou_perto" do `analisa.py`) | Interesse sem toque: a pessoa parou na frente do lugar. Só registro; o app não muda. Confira com as suas anotações (o GPS a pé tem ruído). |
| **Perdidas** por camada | `missed` | Com 20 s de silêncio entre histórias (v3.9), mais histórias ficam para trás no Gòtic; agora repartidas entre as camadas. |
| **Profundidade escolhida** | último `layer_toggle` de cada pessoa (na v3.8 cada camada liga e desliga sozinha, D31) | Se sobem para ícones e não voltam ao bairro, a tese cai. |
| **Densidade** | narrações e pontos com texto da camada 3 por 10 min | Responde a H1 (barata): há conteúdo profundo suficiente? |
| **Confiabilidade** | eventos `fetch` com `fetch_err`; `fetch_via` | Separar "não gostou" de "não carregou". |

Das suas anotações (metade conversa): **taxa de resposta** = perguntas respondidas ÷ ganchos feitos; **"conta mais"** ÷ ganchos; **perguntas livres** por pessoa e, delas, quantas a ficha ou a folha de curiosidades respondeu, contra quantas precisaram de "conhecimento geral". Se a maioria cair no "geral", a memória da cidade precisa ser bem maior do que 20 fatos.

Da entrevista: metade preferida; histórias lembradas por metade e por camada; "usaria de novo"; e-mails deixados.

**Limites honestos da leitura:** são 10 pessoas e cerca de 20–40 narrações cada. Os números são direcionais, não estatísticos. Por isso os critérios abaixo estão escritos **antes** do teste e não mudam depois. Também sabemos que: o tom enciclopédico pesa igual em todas as camadas (então a comparação entre camadas ainda vale); a fila prioriza a camada 0 em área densa (por isso usar taxas, não contagens); e o idioma muda a profundidade disponível em Barcelona.

---

## 6. Critérios de decisão (fixados antes do teste)

### 6a. A conversa é o diferencial?

**SEGUIR com a conversa** (próxima fase: fichas offline + protótipo com LLM, docs/ARCHITECTURE.md) se **todos**:
- ≥ 7 de 10 preferem a metade conversa;
- taxa de resposta às perguntas ≥ 50% (mediana por pessoa);
- no máximo 2 de 10 dizem que as perguntas incomodaram;
- a metade conversa tem pelo menos tantas histórias lembradas quanto a metade narração (total das 10 pessoas).

**Rever o formato** se preferem a conversa mas a taxa de resposta é baixa: as pessoas gostam do tom, não da pergunta. Teste ganchos sem pergunta ("sabia que…?") antes de desistir.

**Largar a conversa como diferencial** se ≤ 4 de 10 preferem a conversa. Se nem você fazendo o papel de guia ganha da narração, um LLM não vai ganhar. Aí o diferencial volta a ser curadoria ou ponte de idioma.

### 6b. As camadas profundas interessam?

**SEGUIR** (próxima fase: conteúdo próprio e reescrita da narração) se **todos**:
1. ≥ 6 de 10 dizem "sim" para usar de novo **e** ≥ 4 de 10 deixam e-mail.
2. Em **cada** cidade: conclusão das camadas 2–3 ≥ conclusão das camadas 0–1 menos 10 pontos percentuais.
3. Em **cada** cidade: saldo das camadas 2–3 maior que zero.
4. ≥ 1/3 das histórias lembradas sem pista são das camadas 2–3.
5. No máximo 2 de 10 desligaram a camada 3.

**PIVOTAR** (o conteúdo profundo interessa, mas algo ao redor não funciona) se 2, 3 e 4 passam e 1 ou 5 não:
- Reclamação de excesso, voz robótica ou celular na mão → rotas curtas curadas (15 pontos, como o Passo 5 da pesquisa) em vez de disparo contínuo.
- Moradores muito acima dos turistas → público "redescobrir a própria cidade".
- Funciona numa cidade e não na outra → focar nela e entender por quê (densidade? idioma?).
- Ninguém usaria sozinho, mas todos gostaram das histórias → a base de dados vira produto B2B para guias e turismo oficial; o app vira demo.

**ARQUIVAR** se, nas **duas** cidades, o saldo das camadas 2–3 for ≤ 0 **e** menos de 20% das histórias lembradas vierem das camadas 2–3. Nesse caso, as pessoas só querem os ícones, que é o que os concorrentes já fazem.

**Resultado no meio:** no máximo **uma** rodada extra com as correções apontadas. Depois disso, decide.

---

## 7. Plano B (sem viagem a Lisboa)

- **Melhor:** alguém de confiança em Lisboa conduz as 5 sessões com este roteiro e manda os CSVs; você faz a calibração de casa pela simulação.
- **Aceitável:** trocar Lisboa por um segundo bairro de Barcelona com perfil diferente (Gràcia ou Poble-sec). Você perde a comparação entre cidades, mas ganha a comparação "zona turística × bairro".
- **Não recomendado:** só 5 sessões em Barcelona. Com 5 pessoas, uma pessoa muda o resultado.

---

## Checklist

- [ ] Pages ativo e app abrindo no iPhone em `balthapaixao.github.io/camadas`
- [ ] `osm/lis.json` e `osm/bcn.json` gerados e publicados
- [x] Diferencial escolhido: conversa (01/12/2026)
- [ ] Ensaiar o papel de guia por telefone uma vez, com um amigo, antes da primeira sessão
- [ ] Folha de Barcelona revisada (`memoria/bcn.md`) · [ ] Folha de Lisboa (rascunho + revisão)
- [ ] Termo de consentimento
- [ ] 5 + 5 participantes marcados (com 2 reservas em cada cidade)
- [ ] Fone, carregador portátil, papel para anotações
- [ ] `git tag teste-bcn` e `teste-lis` nas versões congeladas
