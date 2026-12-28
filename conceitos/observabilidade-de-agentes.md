---
tipo: conceito
conceito: "Observabilidade de agentes"
estado: aprovado
aprovado: 2026-12-28
temas: ["observabilidade", "agentes"]
criado: 2026-12-28
---

# Observabilidade de agentes

> **Aprovado pelo Luan em 28/12/2026.** As frases com link vêm das aulas; o que está marcado com **Nossa leitura** é conclusão nossa. Nas referências, `fc` é Full Cycle e `d` é UniPDS, seguidos da aula e do minuto.

## Em uma frase

É conseguir reconstruir o que o agente fez, por que fez, quanto custou e se o resultado prestou, sem precisar reproduzir o caso.

## Resposta rápida: como colocar um agente em produção e acompanhar

1. **Dê um identificador a cada execução** e registre cada passo: chamadas ao modelo, ferramentas, erros e motivo da parada. [fc11-m07-a16 · 00:47](../cursos/fullcycle/engenharia-de-software-com-ia/fc11-arquitetura-na-era-da-ia/m07-observabilidade/fc11-m07-a16-checklist-de-producao-para-observabilidade-com-ia.md) [d04-m07-a01 · 09:16](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d04-criacao-de-agentes-autonomos/m07/d04-m07-a01-criando-estrategias-de-observabilidade.md)
2. **Ponha limites antes de publicar:** máximo de passos, de novas tentativas, de tempo por ferramenta [fc11-m07-a15 · 04:08](../cursos/fullcycle/engenharia-de-software-com-ia/fc11-arquitetura-na-era-da-ia/m07-observabilidade/fc11-m07-a15-operacao-de-agentes-e-tool-calling.md) e de gasto. [fc11-m07-a13 · 02:24](../cursos/fullcycle/engenharia-de-software-com-ia/fc11-arquitetura-na-era-da-ia/m07-observabilidade/fc11-m07-a13-custos-budgets-e-governanca-operacional.md)
3. **Exija aprovação humana** para ações destrutivas ou irreversíveis. [fc11-m07-a15 · 04:58](../cursos/fullcycle/engenharia-de-software-com-ia/fc11-arquitetura-na-era-da-ia/m07-observabilidade/fc11-m07-a15-operacao-de-agentes-e-tool-calling.md) [d04-m07-a01 · 01:50](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d04-criacao-de-agentes-autonomos/m07/d04-m07-a01-criando-estrategias-de-observabilidade.md)
4. **Meça a qualidade, não só a saúde do sistema.** Tudo pode estar verde e a resposta estar errada. [d08-m05-a02 · 10:57](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d08-arquitetura-de-sistemas-com-ia/m05/d08-m05-a02-arquitetura-enterprise-pt-2.md)
5. **Decida o que não registrar** e por quanto tempo guardar o resto. [fc11-m07-a10 · 05:49](../cursos/fullcycle/engenharia-de-software-com-ia/fc11-arquitetura-na-era-da-ia/m07-observabilidade/fc11-m07-a10-privacidade-cardinalidade-sampling-e-retencao.md)

## Por que o monitoramento comum não basta

- Uma requisição pode devolver sucesso e ainda assim ter usado o modelo errado, custado demais ou respondido sem evidência. [fc11-m07-a01 · 00:52](../cursos/fullcycle/engenharia-de-software-com-ia/fc11-arquitetura-na-era-da-ia/m07-observabilidade/fc11-m07-a01-o-problema-de-operar-sistemas-com-ia.md)
- Latência, tráfego, erros e saturação continuam necessários, mas não percebem queda de qualidade nem um usuário manipulando o agente. [d08-m05-a02 · 08:26](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d08-arquitetura-de-sistemas-com-ia/m05/d08-m05-a02-arquitetura-enterprise-pt-2.md) [d08-m05-a02 · 12:38](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d08-arquitetura-de-sistemas-com-ia/m05/d08-m05-a02-arquitetura-enterprise-pt-2.md)
- Um agente planeja, age, observa e decide de novo. Sem limite, pode entrar em loop; sem registro, gasta sem ninguém perceber. [fc11-m07-a15 · 02:26](../cursos/fullcycle/engenharia-de-software-com-ia/fc11-arquitetura-na-era-da-ia/m07-observabilidade/fc11-m07-a15-operacao-de-agentes-e-tool-calling.md) [fc11-m07-a15 · 03:14](../cursos/fullcycle/engenharia-de-software-com-ia/fc11-arquitetura-na-era-da-ia/m07-observabilidade/fc11-m07-a15-operacao-de-agentes-e-tool-calling.md)

## O que registrar

| O quê | Para responder | Fonte |
|---|---|---|
| **Execução:** identificador, fluxo, usuário ou cliente, resultado | O que aconteceu neste caso? | [fc11-m07-a16 · 00:47](../cursos/fullcycle/engenharia-de-software-com-ia/fc11-arquitetura-na-era-da-ia/m07-observabilidade/fc11-m07-a16-checklist-de-producao-para-observabilidade-com-ia.md) [fc11-m07-a13 · 04:47](../cursos/fullcycle/engenharia-de-software-com-ia/fc11-arquitetura-na-era-da-ia/m07-observabilidade/fc11-m07-a13-custos-budgets-e-governanca-operacional.md) |
| **Passos:** quantidade, repetições, motivo da parada | Entrou em loop? Parou por quê? | [fc11-m07-a15 · 02:26](../cursos/fullcycle/engenharia-de-software-com-ia/fc11-arquitetura-na-era-da-ia/m07-observabilidade/fc11-m07-a15-operacao-de-agentes-e-tool-calling.md) |
| **Ferramentas:** nome, duração, erro, nova tentativa | A falha foi do modelo ou da ferramenta? | [fc11-m07-a15 · 00:46](../cursos/fullcycle/engenharia-de-software-com-ia/fc11-arquitetura-na-era-da-ia/m07-observabilidade/fc11-m07-a15-operacao-de-agentes-e-tool-calling.md) |
| **Modelo:** nome, versão do prompt, tokens, custo | O que mudou? Quem gastou? | [d08-m05-a02 · 16:03](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d08-arquitetura-de-sistemas-com-ia/m05/d08-m05-a02-arquitetura-enterprise-pt-2.md) |
| **Qualidade:** aprovado sem edição, rejeitado, amostra revisada | O resultado presta? | [d08-m05-a02 · 16:03](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d08-arquitetura-de-sistemas-com-ia/m05/d08-m05-a02-arquitetura-enterprise-pt-2.md) |

A execução inteira é o *trace*, e cada etapa é um *span*. [fc11-m07-a02 · 03:32](../cursos/fullcycle/engenharia-de-software-com-ia/fc11-arquitetura-na-era-da-ia/m07-observabilidade/fc11-m07-a02-logs-metricas-traces-e-spans-em-aplicacoes-com-ia.md) Um desenho sugerido para agentes: `agent.run`, `agent.step`, `model.call`, `tool.call` e `tool.result`. [fc11-m07-a15 · 04:08](../cursos/fullcycle/engenharia-de-software-com-ia/fc11-arquitetura-na-era-da-ia/m07-observabilidade/fc11-m07-a15-operacao-de-agentes-e-tool-calling.md)

**Com vários agentes,** o identificador precisa viajar de um para o outro. Se ele se perde, sobra um registro órfão. [fc16-m07-a04 · 08:11](../cursos/fullcycle/engenharia-de-software-com-ia/fc16-protocolos-de-comunicacao/m07-arquiteturas-multi-agente/fc16-m07-a04-observabilidade-otel.md) [fc16-m07-a04 · 08:56](../cursos/fullcycle/engenharia-de-software-com-ia/fc16-protocolos-de-comunicacao/m07-arquiteturas-multi-agente/fc16-m07-a04-observabilidade-otel.md) A passagem de trabalho entre agentes também entra no registro. [d04-m09-a01 · 01:49](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d04-criacao-de-agentes-autonomos/m09/d04-m09-a01-implementando-multi-agentes.md)

## Limites: observar não impede nada

Um painel mostra o gasto, mas não o interrompe. [fc11-m07-a13 · 00:00](../cursos/fullcycle/engenharia-de-software-com-ia/fc11-arquitetura-na-era-da-ia/m07-observabilidade/fc11-m07-a13-custos-budgets-e-governanca-operacional.md)

- **Orçamento** por cliente, usuário, funcionalidade ou período. [fc11-m07-a13 · 02:24](../cursos/fullcycle/engenharia-de-software-com-ia/fc11-arquitetura-na-era-da-ia/m07-observabilidade/fc11-m07-a13-custos-budgets-e-governanca-operacional.md) A verificação vem antes da chamada cara, não depois. [d08-m05-a02 · 19:27](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d08-arquitetura-de-sistemas-com-ia/m05/d08-m05-a02-arquitetura-enterprise-pt-2.md)
- **Ao atingir o limite,** bloquear ou degradar: modelo mais barato, menos contexto, resposta parcial. [fc11-m07-a13 · 02:24](../cursos/fullcycle/engenharia-de-software-com-ia/fc11-arquitetura-na-era-da-ia/m07-observabilidade/fc11-m07-a13-custos-budgets-e-governanca-operacional.md) [d11-m05-a02 · 10:35](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d11-projeto-integrador-capstone-project/m05/d11-m05-a02-metricas-budget-de-tokens-e-rate-limiting.md)
- **Autonomia em quatro faixas:** decide sozinho; decide e registra; pede aprovação; nunca faz. [d04-m07-a01 · 01:50](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d04-criacao-de-agentes-autonomos/m07/d04-m07-a01-criando-estrategias-de-observabilidade.md) [d04-m07-a01 · 03:31](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d04-criacao-de-agentes-autonomos/m07/d04-m07-a01-criando-estrategias-de-observabilidade.md)
- **Alertas** quando o gasto cresce ou alguém deixa algo em loop. [d02-m07-a02 · 00:08](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d02-apis-de-ia-generativa-e-prompt-engineering/m07/d02-m07-a02-monitoramento-de-apps-com-langfuse-e-evaluation.md) [d11-m05-a01 · 13:26](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d11-projeto-integrador-capstone-project/m05/d11-m05-a01-langfuse-tour-e-instrumentacao-por-no.md)

## Como saber se está bom

Em agentes, avalia-se o caminho, e não só a resposta final. [fc11-m08-a19 · 05:59](../cursos/fullcycle/engenharia-de-software-com-ia/fc11-arquitetura-na-era-da-ia/m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a19-evaluation-de-tool-calling-e-agentes-simples.md)

- Escolheu a ferramenta certa? [fc11-m08-a19 · 01:55](../cursos/fullcycle/engenharia-de-software-com-ia/fc11-arquitetura-na-era-da-ia/m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a19-evaluation-de-tool-calling-e-agentes-simples.md)
- Passou os argumentos certos e concluiu a tarefa? [fc11-m08-a19 · 02:41](../cursos/fullcycle/engenharia-de-software-com-ia/fc11-arquitetura-na-era-da-ia/m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a19-evaluation-de-tool-calling-e-agentes-simples.md)
- Repetiu passos, usou ferramenta proibida ou deixou de pedir esclarecimento? [fc11-m08-a19 · 03:30](../cursos/fullcycle/engenharia-de-software-com-ia/fc11-arquitetura-na-era-da-ia/m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a19-evaluation-de-tool-calling-e-agentes-simples.md)

**Para começar simples:** conte, toda semana, quantos resultados foram aprovados sem edição e quantos voltaram para correção. [d08-m05-a02 · 21:08](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d08-arquitetura-de-sistemas-com-ia/m05/d08-m05-a02-arquitetura-enterprise-pt-2.md)

## Onde os cursos divergem

**1. Guardar o texto das conversas?**
- **Full Cycle (Arquitetura):** em produção, não enviar pergunta, prompt e resposta completos sem decisão explícita. Registrar contagens, versões e identificadores. [fc11-m07-a10 · 01:43](../cursos/fullcycle/engenharia-de-software-com-ia/fc11-arquitetura-na-era-da-ia/m07-observabilidade/fc11-m07-a10-privacidade-cardinalidade-sampling-e-retencao.md)
- **UniPDS (Arquitetura):** sem o texto completo, não dá para reconstruir o que o sistema disse. [d08-m05-a02 · 10:57](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d08-arquitetura-de-sistemas-com-ia/m05/d08-m05-a02-arquitetura-enterprise-pt-2.md) Com dado sensível, manter a ferramenta em casa. [d08-m05-a02 · 05:04](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d08-arquitetura-de-sistemas-com-ia/m05/d08-m05-a02-arquitetura-enterprise-pt-2.md)
- **Full Cycle (DevOps):** a demonstração mostra a conversa inteira no Langfuse, sem discutir essa restrição. [fc15-m04-a12 · 03:14](../cursos/fullcycle/engenharia-de-software-com-ia/fc15-devops-e-sre-com-ia/m04-monitoramento-observabilidade/fc15-m04-a12-observabilidade-de-agentes-pt2.md)
- **Nossa leitura:** metadados sempre. O texto fica em local separado, com acesso restrito e prazo curto, e só quando houver motivo definido.

**2. Registrar o raciocínio?**
- **Full Cycle:** não. Auditar o comportamento, sem expor a cadeia de pensamento. [fc11-m07-a15 · 03:14](../cursos/fullcycle/engenharia-de-software-com-ia/fc11-arquitetura-na-era-da-ia/m07-observabilidade/fc11-m07-a15-operacao-de-agentes-e-tool-calling.md) [fc11-m07-a15 · 04:08](../cursos/fullcycle/engenharia-de-software-com-ia/fc11-arquitetura-na-era-da-ia/m07-observabilidade/fc11-m07-a15-operacao-de-agentes-e-tool-calling.md)
- **UniPDS:** guarda justificativas curtas que o próprio agente escreve, para explicar a decisão depois. [d04-m07-a01 · 01:50](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d04-criacao-de-agentes-autonomos/m07/d04-m07-a01-criando-estrategias-de-observabilidade.md)
- **Nossa leitura:** dá para conciliar. Um campo "motivo" curto ajuda na auditoria, mas é uma explicação gerada pelo modelo, não prova do que o levou à decisão.

**3. Guardar tudo ou uma amostra?**
- **Full Cycle (Protocolos):** cerca de 1% do tráfego em produção, ou o que a escala permitir. [fc16-m07-a04 · 24:40](../cursos/fullcycle/engenharia-de-software-com-ia/fc16-protocolos-de-comunicacao/m07-arquiteturas-multi-agente/fc16-m07-a04-observabilidade-otel.md)
- **Full Cycle (Arquitetura):** amostra do que deu certo, mas todos os erros, casos caros e lentos. [fc11-m07-a10 · 04:13](../cursos/fullcycle/engenharia-de-software-com-ia/fc11-arquitetura-na-era-da-ia/m07-observabilidade/fc11-m07-a10-privacidade-cardinalidade-sampling-e-retencao.md)
- **UniPDS (Arquitetura):** trilha de auditoria com cada etapa registrada. [d08-m01-a02 · 02:50](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d08-arquitetura-de-sistemas-com-ia/m01/d08-m01-a02-fundamentos-de-arquitetura-ai-first-pt-2.md)
- **Nossa leitura:** são duas coisas. O detalhe técnico pode ser amostrado; a trilha das ações do agente, não.

## Que ferramenta usar

Os dois cursos demonstram o **Langfuse** e recomendam o padrão aberto **OpenTelemetry**, que permite trocar de ferramenta depois. [fc11-m07-a12 · 05:29](../cursos/fullcycle/engenharia-de-software-com-ia/fc11-arquitetura-na-era-da-ia/m07-observabilidade/fc11-m07-a12-ferramentas-de-mercado-e-categorias-de.md) [d11-m05-a01 · 07:13](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d11-projeto-integrador-capstone-project/m05/d11-m05-a01-langfuse-tour-e-instrumentacao-por-no.md)

- A empresa já usa Datadog, New Relic ou as ferramentas da própria nuvem? Avalie primeiro o que o time já opera. [fc11-m07-a12 · 05:29](../cursos/fullcycle/engenharia-de-software-com-ia/fc11-arquitetura-na-era-da-ia/m07-observabilidade/fc11-m07-a12-ferramentas-de-mercado-e-categorias-de.md)
- Quer só ver o caminho e os tempos? Jaeger pode bastar. [fc11-m07-a12 · 05:29](../cursos/fullcycle/engenharia-de-software-com-ia/fc11-arquitetura-na-era-da-ia/m07-observabilidade/fc11-m07-a12-ferramentas-de-mercado-e-categorias-de.md)
- Precisa de prompt, tokens, custo e avaliação? Langfuse, Phoenix ou LangSmith. [fc11-m07-a12 · 05:29](../cursos/fullcycle/engenharia-de-software-com-ia/fc11-arquitetura-na-era-da-ia/m07-observabilidade/fc11-m07-a12-ferramentas-de-mercado-e-categorias-de.md)

## Quando não exagerar

- **Projeto pessoal ou experimento** muitas vezes dispensa isso. [d11-m05-a02 · 15:36](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d11-projeto-integrador-capstone-project/m05/d11-m05-a02-metricas-budget-de-tokens-e-rate-limiting.md)
- **Não abra um *span* por item** em um laço de milhares de repetições: o custo de medir pesa. [fc16-m07-a04 · 31:40](../cursos/fullcycle/engenharia-de-software-com-ia/fc16-protocolos-de-comunicacao/m07-arquiteturas-multi-agente/fc16-m07-a04-observabilidade-otel.md)
- **Não use texto livre como filtro,** como a pergunta do usuário: encarece, polui e pode vazar dado. [fc11-m07-a10 · 02:32](../cursos/fullcycle/engenharia-de-software-com-ia/fc11-arquitetura-na-era-da-ia/m07-observabilidade/fc11-m07-a10-privacidade-cardinalidade-sampling-e-retencao.md)

## Antes de publicar um agente

- [ ] Consigo reconstruir uma execução pelo identificador?
- [ ] Sei em qual passo foram o tempo e o dinheiro?
- [ ] Há máximo de passos, de tentativas, de tempo e de gasto?
- [ ] Ações irreversíveis pedem aprovação?
- [ ] Alguém é avisado quando o custo ou os erros sobem?
- [ ] Existe pelo menos uma medida de qualidade?
- [ ] Está definido o que não se registra, quem acessa e quando apagar?

**Nossa leitura:** a lista junta os dois cursos. O roteiro mais próximo dela é o da Full Cycle. [fc11-m07-a16 · 00:00](../cursos/fullcycle/engenharia-de-software-com-ia/fc11-arquitetura-na-era-da-ia/m07-observabilidade/fc11-m07-a16-checklist-de-producao-para-observabilidade-com-ia.md)

## Por onde estudar

1. [Operação de agentes e tool calling](../cursos/fullcycle/engenharia-de-software-com-ia/fc11-arquitetura-na-era-da-ia/m07-observabilidade/fc11-m07-a15-operacao-de-agentes-e-tool-calling.md) — 6 min. A melhor porta de entrada.
2. [Arquitetura Enterprise (pt. 2)](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d08-arquitetura-de-sistemas-com-ia/m05/d08-m05-a02-arquitetura-enterprise-pt-2.md) — 23 min. Por que tudo verde não basta.
3. [Evaluation de tool calling e agentes](../cursos/fullcycle/engenharia-de-software-com-ia/fc11-arquitetura-na-era-da-ia/m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a19-evaluation-de-tool-calling-e-agentes-simples.md) — 6 min. Avaliar o caminho.
4. [Criando estratégias de observabilidade](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d04-criacao-de-agentes-autonomos/m07/d04-m07-a01-criando-estrategias-de-observabilidade.md) — 14 min. Na prática, com código.
5. [Observabilidade de Agentes pt. 1](../cursos/fullcycle/engenharia-de-software-com-ia/fc15-devops-e-sre-com-ia/m04-monitoramento-observabilidade/fc15-m04-a11-observabilidade-de-agentes-pt1.md) — 10 min. Demonstração do Langfuse.

**Código:** [Unidade 7 da UniPDS](../codigos/unipds/modulo04-criacao-de-agentes-autonomos-novo/07-observabilidade-e-limites-de-autonomia/UNIDADE.md), com registro persistido e aprovação humana.

## Limites desta página

- **Aula e código não batem.** A aula da UniPDS mostra uma tabela de custo [d04-m07-a01 · 12:36](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d04-criacao-de-agentes-autonomos/m07/d04-m07-a01-criando-estrategias-de-observabilidade.md) e as quatro faixas de autonomia, mas o repositório avisa que o custo em dólar, o teto de gasto e o contrato de autonomia não foram implementados.
- **Falta nos cursos, no que foi lido:** valores de referência para alertas e um passo a passo de publicação de agentes.
- **Cobertura:** foram lidas 18 aulas, algumas só nos trechos citados. A busca aponta outras sobre o tema, em [Observabilidade](../temas/observabilidade.md).
- As transcrições são automáticas. Antes de citar em público, ouça o trecho.
