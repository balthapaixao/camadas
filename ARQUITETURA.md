# Arquitetura proposta: modo conversa com micro-agentes

Status: **proposta, nada construído.** Só vale construir se o Mágico de Oz do PLANO-TESTE.md mostrar que as pessoas preferem a conversa à narração.

## O que o produto faz de diferente

**[Fato, 01/12/2026]** Os concorrentes que já conversam fazem isto: o guia narra e responde quando **você** pergunta.
- Guidude, Matzu, Dorai, Audiala, Wexplo, Storia: "pergunte qualquer coisa".
- Dorai, Lumiro, Citypik (Barcelona e Madri) e outros identificam monumentos pela foto.

Nas páginas que li, nenhum diz que o guia **pergunta** ou que fica quieto até ser chamado.

**O Camadas:**
- O guia puxa assunto com uma frase e uma pergunta. Por exemplo: "Esta placa é de 1686, e manda carruagens darem ré. Por que você acha que Lisboa precisava disso?"
- A pessoa responde, ignora ou pede "conta mais". O silêncio é uma resposta válida, e o guia não insiste.
- Explicação longa só quando pedem.
- No máximo uma puxada de assunto a cada poucos minutos, escolhida pelo curador.
- Tudo o que o guia afirma vem de uma ficha com fonte. Se não está na ficha, ele diz que não sabe.

**Honestidade sobre o fosso:** o estilo de conversa se copia com um prompt. O que não se copia num fim de semana é:
1. A base de fichas verificadas do bairro, em vários idiomas.
2. O ranking de qual história contar.
3. O reconhecimento restrito aos pontos próximos.

A conversa é a experiência; a vantagem está nos dados.

## Princípio para gastar pouco token

**A maior parte da conversa é decidida antes do passeio, não durante.** Ganchos, perguntas e respostas prováveis são gerados offline, em lote, verificados e guardados. Na rua, o LLM só entra quando a pessoa fala algo fora do roteiro ou manda uma foto, e mesmo assim recebe um contexto pequeno (a ficha do ponto, não a conversa inteira).

## Componentes

```
OFFLINE (pipeline de dados, por cidade = "skill da cidade")
  Wikipédia ca/es/pt/en + OSM + Wikidata
        │
        ▼
  [Extrator]      → ficha de fatos por ponto (5–10 fatos atômicos, cada um com fonte e idioma)
  [Curador]       → nota "surpreendente × manjado", camada, prioridade
  [Roteirista]    → gancho de 1 frase + 1 pergunta + "conta mais" (por idioma)
  [Verificador]   → cada frase gerada precisa estar sustentada por um fato da ficha; senão, descarta
  [Visão-ref]     → foto de referência por ponto (Wikimedia Commons), para o agente de visão
        │
        ▼
  pacote da cidade: fichas + roteiros + fotos de referência + nomes locais

NA RUA (no celular)
  GPS → disparo e fila (sem LLM)
  Curador local → escolhe no máximo 1 gancho a cada N minutos (sem LLM)
  TTS → fala o gancho pré-gerado (sem LLM)
  Microfone (aperta para falar) → transcrição
        │
        ▼
  [Roteador]      modelo pequeno, ~300 tokens: "conta mais" | pergunta sobre o ponto |
                  "o que é aquilo?" | papo fora do tema | parar
     ├─ "conta mais"        → próximo trecho pré-gerado (sem LLM)
     ├─ pergunta sobre ponto → [Conversador]: ficha do ponto + resumo de 3 turnos (~1–2 mil tokens),
     │                        resposta em 2–3 frases, só com fatos da ficha
     ├─ foto                 → [Visão]: foto + 10–20 candidatos num raio de 100 m (nome, tipo,
     │                        foto de referência) → escolhe um ou "nenhum"
     └─ fora do tema         → resposta curta e volta ao passeio (ou "não sei")
  Memória da sessão: lista do que foi ouvido e do que a pessoa curtiu, não a transcrição
```

### Por que "micro-agentes" aqui

- **Cada agente recebe só o que precisa.** O roteador não vê fichas; o conversador não vê o histórico inteiro; a visão não vê a conversa. O contexto fica em centenas ou poucos milhares de tokens por chamada.
- **Modelos diferentes por tarefa:** o roteador é pequeno e rápido; o conversador é médio; o pipeline offline pode usar um modelo maior em lote, porque a latência ali não importa.
- **Visão geo-restrita:** em vez de "que prédio é este no mundo?", a pergunta vira "qual destes 15 é?". **[Hipótese]** Isso é mais barato e erra menos em fachada de bairro, que é justamente onde o reconhecimento aberto deve falhar.
- **"Skill da cidade":** o pacote de cada cidade (fichas, roteiros, fotos de referência, nomes locais) só é carregado naquela cidade.

## Riscos e o que testar primeiro

| Risco | Como medir barato |
|---|---|
| As pessoas não querem conversar andando (preferem ouvir quietas) | Mágico de Oz (PLANO-TESTE.md): metade do passeio com narração, metade com você fazendo o papel do guia por telefone |
| Ser perguntado irrita ("parece prova") | "Quis desligar?" na entrevista; a taxa de perguntas ignoradas |
| Latência de voz → resposta longa demais para andar | Medir no protótipo com LLM: meta de menos de 2 s até começar a falar **[Hipótese]** |
| Reconhecimento de voz no navegador do iPhone | Testar a Web Speech API (reconhecimento) no Safari antes de escolher entre web e nativo |
| Alucinação | Verificador offline + conversador preso à ficha; registrar toda resposta com os ids dos fatos usados |
| Custo por minuto | Medir tokens por sessão no protótipo; a meta é a maior parte das falas sem LLM |
| Chave da API exposta | Precisa de um servidor (proxy) mínimo; não dá para ficar só no GitHub Pages |

## Ordem sugerida, se o teste passar

1. Pipeline offline das fichas para os bairros de teste (Gòtic, Baixa/Alfama). É dado e verificação, sem app.
2. Roteirista e verificador em lote. Medir quantas frases o verificador barra (taxa de alucinação).
3. Protótipo de conversa com aperta-para-falar, roteador e conversador, usando as fichas.
4. Visão geo-restrita.
5. Conquistas (BACKLOG #6), por último.
