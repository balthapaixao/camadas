# Plano de teste de campo: 2 semanas, Barcelona e Lisboa

Período: quarta 2/12 a domingo 13/12/2026. Decisão: segunda 14/12.
Versão do app: v2 (`balthapaixao.github.io/camadas`). Registro e análise: `analise/analisa.py`.

**Premissa:** você vai a Lisboa no fim de semana de 11 a 13/12. Se não der, veja "Plano B" no fim.

---

## 1. O que o teste precisa provar

O diferencial ficou em aberto (o trecho "o que os concorrentes não fazem" veio em branco). O que o teste precisa provar depende de qual destes três é o seu. Escolha um antes da primeira sessão.

| | Diferencial candidato | O que o teste precisa mostrar | O protótipo testa isso? |
|---|---|---|---|
| **A** | **Profundidade escolhida.** Os outros contam o que está perto; o Camadas deixa a pessoa escolher até onde descer, e a camada vem de dados, não de curadoria manual. | As camadas 2–3 seguram a atenção tão bem quanto os ícones, as pessoas não desligam as camadas profundas, e as histórias lembradas no fim vêm também das camadas 2–3. | **Sim**, é o que ele mede melhor. |
| **B** | **Hiperlocal verificável.** Cada história tem fonte; nada é inventado. Apps que geram a narração com IA erram ou ficam rasos no bairro. | (1) Há densidade suficiente de camada 3 com texto real por km; (2) as pessoas notam e valorizam a fonte; (3) os concorrentes de fato erram no mesmo trajeto. | **Em parte.** (1) e (2) sim. (3) não: exige o Passo 1 da pesquisa (mesma caminhada com 4–5 apps), que dá para fazer no dia da calibração. |
| **C** | **Ponte de idioma.** O conhecimento do bairro está na língua local; o turista não lê. **[Medido]** No mesmo roteiro do Gòtic: 555 artigos geolocalizados em catalão, 329 em espanhol, 19 em português. | Histórias que só existem em ca/es, traduzidas, agradam o visitante estrangeiro tanto quanto as nativas. | **Não.** O app não traduz. Dá para testar no estilo Mágico de Oz: traduzir à mão (ou com LLM e revisão) 10 histórias só-catalãs da rota. Custa uma noite de trabalho. |

**Recomendação [Hipótese]:** A como pergunta principal, porque é o que o app mede sem trabalho extra e é a premissa do produto. Some a parte barata de B (densidade + pergunta sobre a fonte) e faça o Passo 1 dos concorrentes na manhã de calibração em Barcelona. C é o achado mais interessante do dia, mas é outro produto (tradução); vale um teste separado se A passar.

O que **este teste não responde**: se alguém paga (H4; a resposta "pagaria €X" na entrevista é fraca) e, sem o Passo 1, se os concorrentes erram (H2).

---

## 2. Calendário

| Dia | Onde | O quê | Tempo |
|---|---|---|---|
| Qua 2 ou Qui 3, noite | casa | Ativar o Pages (se ainda não). Rodar `python3 scripts/osm_cache.py`, fazer commit e push. Escolher A/B/C. Começar o recrutamento **das duas cidades** (seção 4). Preparar o termo de consentimento (1 parágrafo). | 1h30 |
| Sex 4, noite | casa | Simulação de Barcelona com os limites atuais; conferir as âncoras da seção 3. Traçar a rota fixa no mapa. | 45 min |
| **Sáb 5**, manhã | Barcelona | **Calibração** (seção 3), em es e en. Se for B: Passo 1 dos concorrentes na mesma rota. Ajustar limites e raio; **congelar a versão** (`git tag teste-bcn`). | 3–4h |
| Sáb 5, tarde · Dom 6 · Ter 8 | Barcelona | **5 sessões** (seção 4). Dia 8 é feriado na Espanha e em Portugal (Imaculada Conceição), bom para pegar moradores. | 1h15 por sessão |
| Seg 7 a Qua 9, noites | casa | Rodar `analisa.py` nos CSVs de Barcelona; transcrever entrevistas. Corrigir só bugs; **não mexer em limites nem no raio** antes de Lisboa. | 2h |
| Qui 10 | casa | Confirmar os participantes de Lisboa. Conferir `osm/lis.json`. | 30 min |
| **Sex 11** | Lisboa | **Calibração** de Lisboa (pt e en). `git tag teste-lis`. | 3h |
| **Sáb 12 · Dom 13** | Lisboa | **5 sessões.** | 1h15 por sessão |
| **Seg 14**, noite | casa | Análise conjunta e decisão (seção 6). Registrar no DECISOES.md. | 2h |

---

## 3. Calibração (você sozinho, uma vez por cidade)

**Rota fixa por cidade, ~2 km, que será a mesma nas sessões:**
- Barcelona: Pl. Catalunya → Portal de l'Àngel → Catedral → Pl. del Rei → Via Laietana → Santa Maria del Mar → Passeig del Born.
- Lisboa: Praça do Comércio → Rua Augusta → Sé → Miradouro de Santa Luzia → Castelo → Mouraria (Largo da Severa).

Ambas ficam dentro das caixas do cache do OSM.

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
6. **Voz:** se a voz en/es do seu iPhone soa aceitável. A catalã pode não existir.

Depois disso, **congele**: os mesmos limites, raio e versão para as 5 sessões da cidade. Ajuste no meio invalida a comparação.

---

## 4. Sessões com usuários (5 por cidade)

**Perfil:** 3 turistas de verdade + 2 moradores em cada cidade. Turistas: free walking tours (aborde no fim do tour), hostels, Couchsurfing Hangouts, grupos de Meetup de expatriados. Moradores: amigos de amigos, de preferência alguém que **não** seja da área de tecnologia.

**Idioma:** cada pessoa usa o idioma em que lê melhor (registre). Em Barcelona, isso vai misturar es e en, e o catalão para moradores; o efeito do idioma entra na análise.

**Antes (5 min):**
- Termo de consentimento: o app grava posição e cliques no celular; os dados ficam com você, anonimizados por código.
- Código do participante em Registro (ex.: `B1`…`B5`, `L1`…`L5`).
- Explicação de uma frase: "ele conta histórias dos lugares quando você passa perto; use os botões se quiser; pode desligar camadas". **Não** explique o que cada camada significa nem que o teste é sobre profundidade.
- Fone de ouvido, bateria acima de 70%, tela sempre ligada.

**Durante (45 min):** a pessoa anda pela rota no ritmo dela, pode desviar. Você vai junto, sem interferir. Anote num papel: momentos em que ela para para olhar algo, ri, comenta, tira o fone ou olha o celular por mais de 10 s.

**Depois (até 10 min), nesta ordem:**
1. "Me conta uma ou duas histórias que você ouviu." (lembrança **sem pista**: anote o título; depois você marca a camada.)
2. "Teve algum momento em que você quis desligar? Por quê?"
3. "Teve alguma que você queria ouvir mais?"
4. **Só para B:** "Você reparou de onde vinham as histórias? Faz diferença para você?"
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
| **Quero mais** por camada | `deeper` ÷ `narrated` | Sinal de profundidade desejada. |
| **Camadas desligadas** | último `layer_toggle` de cada pessoa | Se desligam a 3, a tese cai. |
| **Densidade** | narrações e pontos com texto da camada 3 por 10 min | Responde a H1 (barata): há conteúdo profundo suficiente? |
| **Confiabilidade** | eventos `fetch` com `fetch_err`; `fetch_via` | Separar "não gostou" de "não carregou". |

Da entrevista: % das histórias lembradas que são das camadas 2–3; "usaria de novo"; e-mails deixados.

**Limites honestos da leitura:** são 10 pessoas e cerca de 20–40 narrações cada. Os números são direcionais, não estatísticos. Por isso os critérios abaixo estão escritos **antes** do teste e não mudam depois. Também sabemos que: o tom enciclopédico pesa igual em todas as camadas (então a comparação entre camadas ainda vale); a fila prioriza a camada 0 em área densa (por isso usar taxas, não contagens); e o idioma muda a profundidade disponível em Barcelona.

---

## 6. Critérios de decisão (fixados antes do teste)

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
- [ ] Diferencial escolhido (A, B ou C)
- [ ] Termo de consentimento
- [ ] 5 + 5 participantes marcados (com 2 reservas em cada cidade)
- [ ] Fone, carregador portátil, papel para anotações
- [ ] `git tag teste-bcn` e `teste-lis` nas versões congeladas
