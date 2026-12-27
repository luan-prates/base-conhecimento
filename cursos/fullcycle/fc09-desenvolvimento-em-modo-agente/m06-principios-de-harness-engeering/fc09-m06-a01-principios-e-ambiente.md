---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Princípios de Harness Engeering"
aula: 1
titulo: "Principios e Ambiente"
duracao: "02:25"
status: transcrita
conteudo_id: 17885
video_id: "be1181d9-8a9f-422e-bbaf-72036ed03c5d"
temas: []
---

# Principios e Ambiente

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Princípios de Harness Engeering](fc09-m06-principios-de-harness-engeering.md)

← [Context anexiety e Self-evaluation](../m05-introducao-a-harness-engineering/fc09-m05-a08-context-anexiety-e-self-evaluation.md) · [Orquestração de subagentes](../m06-principios-de-harness-engeering/fc09-m06-a02-orquestracao-de-subagentes.md) →

## Resumo da plataforma

### Ambiente antes do modelo
Harness Engineering parte da ideia de que o ambiente de execução influencia o resultado tanto quanto, e muitas vezes mais do que, o modelo em si. O modelo continua sendo condição necessária, porque sem capacidade suficiente ele não executa bem a tarefa, mas isso não basta para produzir um sistema utilizável. O desempenho real depende de quão bem o contexto, as restrições e as condições de operação foram organizados. Em sistemas agentes, um modelo forte em um ambiente mal definido ainda produz resultados fracos.

### Melhoria de modelo não elimina a necessidade de estrutura
Modelos melhores tendem a exigir menos restrições explícitas, porque conseguem inferir mais contexto e lidar melhor com ambiguidades. Mesmo assim, essa evolução não remove a importância do ambiente; ela apenas reduz parte da rigidez necessária para orientar a execução. O ponto central é que capacidade do modelo e qualidade do ambiente não competem entre si: elas se complementam. Quando o ambiente continua mal especificado, o ganho trazido pelo modelo não se converte integralmente em resultado.

### Custo, tempo e qualidade de entrega
Entregas rápidas e baratas podem até gerar algo que parece uma feature pronta, mas isso não garante funcionamento real. O contraste citado entre uma execução de 20 minutos com custo de 9 dólares e outra com mais tempo e mais gasto mostra que velocidade isolada pode produzir um sistema inferior ou até quebrado. Quando há mais investimento na condução da tarefa, o resultado tende a incluir funcionamento correto e melhor UX. Em Harness Engineering, otimizar apenas custo e latência sem controlar qualidade do ambiente costuma gerar falsa eficiência.

### UX como critério avaliável
UX, nesse contexto, não é apenas aparência visual; envolve um sistema funcional, utilizável e alinhado a critérios de qualidade perceptível. Esses critérios podem ser explicitados e até usados para pedir que uma IA avalie o que está “bonito” ou “feio” segundo parâmetros definidos. Isso transforma uma noção subjetiva em algo parcialmente operacionalizável dentro do processo. O ambiente, portanto, também inclui a forma como qualidade é medida.

### Ambiente subespecificado limita o agente
Quando o progresso é mais lento do que o esperado, a causa pode não estar na incapacidade do modelo, mas na falta de especificação do ambiente. Foi esse o ponto destacado no caso do Codex: o problema não era simplesmente competência insuficiente da ferramenta, e sim ausência de definição adequada das condições de trabalho. Um agente precisa de fronteiras, contexto e critérios claros para operar com consistência. Sem isso, falhas se repetem porque o sistema não sabe exatamente o que caracteriza sucesso.

### “Try harder” não corrige falhas estruturais
Mandar o modelo “tentar melhor” não resolve problemas causados por um ambiente mal construído. Esse tipo de correção atua no esforço, mas não na estrutura que orienta a execução. Quando a falha vem de contexto incompleto, critérios vagos ou organização ruim do harness, insistir no mesmo processo apenas repete erro com mais custo. A correção efetiva exige domar o ambiente: especificar melhor, organizar melhor e reduzir ambiguidades.

### Harness como principal determinante do resultado
O resultado final de um sistema agente depende fortemente do harness usado para enquadrar a execução. Isso inclui como o ambiente foi organizado, quais critérios foram definidos e como o trabalho foi conduzido até a entrega. Por isso, diferenças grandes de qualidade entre execuções podem surgir mesmo com o mesmo modelo. O modelo fornece capacidade; o harness converte essa capacidade em comportamento útil.

## Transcrição

**[00:00]** Bom pessoal, seguinte, Agora entrando no capítulo aqui de princípios de Harness Engineering. Primeira coisa que a gente tem que pensar é em ambiente. Quando a gente está falando em ambiente... Muitas vezes esse ambiente vai ser mais importante do que o próprio modelo que você vai estar rodando. É óbvio que quando você tem um modelo muito melhor, as tarefas vão sair cada vez mais concisas. E conforme esses modelos vão melhorando, cada vez a gente vai tirando mais restrições de forma geral do ambiente. Por outro lado, olha só, tanto quanto a Anthropic quanto a OpenAI, eles chegaram a algumas conclusões. Às vezes eles pediam para desenvolver ali features e simplesmente em 20 minutos, 9 dólares, eles conseguiram desenvolver, mas com um resultado extremamente inferior, com simplesmente um sistema que não funcionava. Agora, com um tempo muito maior dedicado, gastando bem mais no final das contas, o que acontece?

**[01:00]** Eles tiveram a feature funcionando e uma UX significativamente melhor. E aqui, quando a gente está falando de UX, é realmente você ter ali um sistema bonito, funcional que você, de forma geral, consegue medir o que é bonito, entre aspas, o que é feio, baseado nos seus critérios que você pode pedir para uma IA avaliar daquela forma. Já no caso da OpenAI, se você olhar, eles colocam assim, olha, o progresso... foi mais devagar do que a gente esperava, mas não por conta de o Codex, da ferramenta deles, era incapaz, mas porque o ambiente não estava totalmente especificado.

**[01:46]** Quando alguma coisa falhava, a correção era nunca ali colocar ali try harder, tente melhorar naquilo. Não, no final das contas, a grande diferença dos resultados que eles chegaram foi na realidade em como que eles domaram, como que eles organizaram o ambiente, para que eles tivessem tido aquele resultado. Então, os resultados, de forma geral, eles são muito mais referentes ao harness que você está trabalhando e não necessariamente ao modelo. O modelo é a condição necessária, mas não é o suficiente para você ter o seu sistema rodando bonitinho da forma como você quer.

---

← [Context anexiety e Self-evaluation](../m05-introducao-a-harness-engineering/fc09-m05-a08-context-anexiety-e-self-evaluation.md) · [Orquestração de subagentes](../m06-principios-de-harness-engeering/fc09-m06-a02-orquestracao-de-subagentes.md) →
