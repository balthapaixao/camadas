# Arquitetura proposta: guia híbrido com micro-agentes

Status: **proposta, nada construído.** Só vale construir se o Mágico de Oz do PLANO-TESTE.md mostrar que as pessoas preferem a conversa à narração. Ambição atual: **validar barato primeiro** (D13).

## A experiência: híbrida

Decidido em 01/12/2026 (D13):
- **O guia toma a iniciativa:** puxa assunto com um gancho curto e uma pergunta, escolhendo poucas histórias boas. Por exemplo: "Esta placa é de 1686, e manda carruagens darem ré. Por que você acha que Lisboa precisava disso?"
- **Oferece, não despeja:** depois do gancho, sugere três perguntas prontas. Explicação longa só quando pedem.
- **Responde o que a pessoa perguntar**, a qualquer momento, por voz.
- **Nunca inventa com cara de fato.** A resposta segue esta ordem:
  1. ficha do ponto;
  2. memória de curiosidades da cidade;
  3. conhecimento geral do modelo, **dito como tal** ("isso não está nas minhas fontes verificadas, mas em geral…").

**[Fato, 01/12/2026]** Os concorrentes que conversam narram e respondem quando você pergunta: Guidude, Matzu, Dorai, Audiala, Wexplo, Storia. Dorai, Lumiro e Citypik identificam por foto; Pocket Tour Guide e What's That deixam escolher o narrador. Nas páginas lidas, nenhum diz que o guia pergunta, nem separa o que é verificado do que é conhecimento geral.

**Honestidade sobre o fosso:** o estilo de conversa se copia com um prompt. O que não se copia num fim de semana são os dados: fichas verificadas por ponto, a memória de curiosidades de cada cidade, o ranking de qual história contar e a visão restrita aos pontos próximos.

## Duas bases por cidade (o "contexto por trás de cada cidade")

| Base | O que é | Exemplo | Usada para |
|---|---|---|---|
| **Fichas de ponto** | 5–10 fatos atômicos por lugar com coordenada, cada um com fonte | Placa de 1686 na Rua do Salvador | Ganchos ao passar perto; perguntas sobre "isto aqui" |
| **Memória de curiosidades da cidade** | Fatos de contexto **sem endereço**, de história, arquitetura e nomes **e de cultura viva** (festas, costumes, comida), marcados por tema, bairro e gatilho visual, cada um com fonte, confiança e validade (perene / sazonal / verificar) | Por que há azulejo nas fachadas; o terremoto de 1755; por que o Eixample tem esquinas cortadas; "fer el vermut"; o caganer no presépio | Perguntas gerais ("por que os prédios são coloridos?"); assunto entre pontos; contexto que liga duas histórias |

A memória da cidade cobre a lacuna que o exemplo do ChatGPT deixou à mostra. A pergunta "por que os prédios de Lisboa são coloridos?" não tem ponto no mapa. Sem a memória, o guia cai na generalidade sem fonte.

**Como montar a memória [Hipótese]:**
- Partir dos artigos de tema da cidade (história, arquitetura, costumes, bairros) na Wikipédia local e na do usuário, de páginas oficiais de patrimônio e de livros de história do bairro.
- Extrair fatos curtos e concretos (data, nome, número, causa).
- Pontuar cada fato como "surpreendente × manjado".
- Etiquetar com tema, bairro e o que se vê na rua (azulejo, fachada colorida, rua estreita).
- O primeiro corte: rascunho gerado por IA com fontes e revisado por você, com 15 a 20 itens por cidade (exemplo: `memoria/bcn.md`, 20 itens).
- Cultura viva envelhece: o curador só usa um item "verificar" se a data de verificação for recente, e itens sazonais só na época certa.

## Princípio para gastar pouco token

**A maior parte da conversa é decidida antes do passeio.** Ganchos, perguntas sugeridas e respostas a essas perguntas são gerados offline, em lote, verificados e guardados. Na rua, o LLM só entra quando a pessoa faz uma pergunta livre ou manda uma foto. Mesmo assim, recebe um contexto pequeno: a ficha do ponto e as curiosidades recuperadas, nunca a conversa inteira.

## Componentes

```
OFFLINE (por cidade = "skill da cidade")
  Wikipédia ca/es/pt/en + OSM + Wikidata + páginas de patrimônio
        │
        ▼
  [Extrator]      → fichas de ponto  +  memória de curiosidades da cidade (sem coordenada, com tags)
  [Curador]       → nota "surpreendente × manjado", camada, prioridade
  [Roteirista]    → por ponto: gancho de 1 frase + 1 pergunta + 3 perguntas sugeridas e suas respostas
  [Verificador]   → toda frase gerada precisa de um fato que a sustente; senão, descarta
  [Visão-ref]     → foto de referência por ponto (Wikimedia Commons)
        │
        ▼
  pacote da cidade: fichas + memória + roteiros + fotos de referência + nomes locais

NA RUA
  GPS → disparo e fila (sem LLM)
  Curador local → no máximo 1 gancho a cada N minutos; entre pontos, uma curiosidade da memória (sem LLM)
  TTS → fala o gancho pré-gerado; mostra as 3 perguntas sugeridas (sem LLM)
  Toque numa sugerida → resposta pré-gerada, em áudio (sem LLM)
  Microfone (aperta para falar) → transcrição
        │
        ▼
  [Roteador]      modelo pequeno, ~300 tokens: "conta mais" | pergunta sobre o ponto |
                  pergunta geral da cidade | "o que é aquilo?" | parar
     ├─ "conta mais"          → próximo trecho pré-gerado (sem LLM)
     ├─ sobre o ponto          → [Conversador]: ficha do ponto + resumo de 3 turnos
     ├─ geral da cidade        → [Conversador]: 3–5 curiosidades recuperadas da memória (por tag/embedding)
     │                          → se nada servir: conhecimento geral, AVISANDO que não é de fonte verificada
     ├─ foto                   → [Visão]: foto + 10–20 candidatos num raio de 100 m → um deles ou "nenhum"
     └─ parar                  → silêncio
  Enquanto prepara a resposta: aviso de espera visível ("pensando…")
  Resposta sempre em áudio, curta (2–3 frases), com o rótulo [verificado: fonte] ou [geral]
  Memória da sessão: o que foi ouvido e curtido, não a transcrição
```

### Por que "micro-agentes" aqui
- **Cada agente recebe só o que precisa.** O roteador não vê fichas; o conversador não vê o histórico inteiro; a visão não vê a conversa.
- **Modelos diferentes por tarefa:** roteador pequeno; conversador médio; pipeline offline maior, em lote.
- **Visão geo-restrita [Hipótese]:** "qual destes 15 é?" sai mais barato e certeiro do que "que prédio é este no mundo?".
- **"Skill da cidade":** fichas, memória, roteiros e fotos de referência são carregados por cidade.

## Ideias de interface aproveitadas (estudo da Lore, Bella Goldberg)

O estudo é uma referência de interface, não validação: não tem pesquisa nem teste com usuários.
- **Histórias perdidas ficam guardadas** ("passou às 13h45"): resolve o descarte da fila (no Gòtic, cerca de 9 em cada 10 pontos). BACKLOG #3.
- **Perguntas sugeridas** ao abrir a conversa: aqui, pré-geradas por ponto.
- **Resposta em áudio no mesmo player**, com transcrição opcional.
- **Espera visível** enquanto a IA prepara a resposta.
- **Funciona com o app fechado** (notificação "você está perto de…"): exige app nativo. BACKLOG #9.
- **Permissões explicadas antes do pedido do sistema, conta por último.**

## Riscos e o que testar primeiro

| Risco | Como medir barato |
|---|---|
| As pessoas não querem conversar andando | Mágico de Oz: metade narração, metade você como guia por telefone |
| Ser perguntado irrita | "Quis desligar?"; taxa de perguntas ignoradas |
| Perguntas gerais sem resposta verificada | No Mágico de Oz, anotar cada pergunta livre e se a memória de curiosidades respondeu |
| Latência de voz | Protótipo com LLM: meta de menos de 2 s até começar a falar **[Hipótese]** |
| Reconhecimento de voz no navegador do iPhone | Testar a Web Speech API no Safari antes de decidir entre web e nativo |
| Alucinação | Verificador offline; conversador preso a fichas e memória; rótulo [geral] quando sair delas |
| Custo por minuto | Medir tokens por sessão; meta de a maior parte das falas sem LLM |
| Chave da API exposta | Precisa de um servidor (proxy) mínimo |

## Ordem sugerida, se o teste passar
1. Memória de curiosidades e fichas para os bairros de teste (Gòtic; Baixa e Alfama): dado e verificação, sem app.
2. Roteirista e verificador em lote; medir quanto o verificador barra.
3. Protótipo híbrido: ganchos, perguntas sugeridas, aperta-para-falar, roteador e conversador.
4. Histórias perdidas e visão geo-restrita.
5. Personalidades e conquistas (BACKLOG), por último.
