---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Desenvolvimento paralelo com SDD"
aula: 14
titulo: "Considerações finais"
duracao: "08:12"
status: transcrita
conteudo_id: 17803
video_id: "fcf350df-542d-4cf3-92e6-e3f2eaae399e"
temas: []
---

# Considerações finais

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Desenvolvimento paralelo com SDD](fc09-m04-desenvolvimento-paralelo-com-sdd.md)

← [Finalizando wave 3](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a13-finalizando-wave-3.md) · [Introdução e o que esperar](../m05-introducao-a-harness-engineering/fc09-m05-a01-introducao-e-o-que-esperar.md) →

## Resumo da plataforma

### SDD como continuidade da engenharia baseada em especificações
Spec-driven development não substitui a ideia tradicional de desenvolver a partir de requisitos; ele eleva o nível de rigor exigido das especificações. Em vez de documentos isolados, o processo pede specs mais robustas, coerentes entre si e capazes de orientar a integração entre partes do software. O ganho real não está no nome da abordagem, mas na capacidade de produzir artefatos que se conectam e reduzem atrito durante implementação, validação e merge.

### Especificações conectadas, não features isoladas
Uma especificação útil não descreve apenas uma feature localmente; ela também precisa “grudar” nas demais para que o sistema evolua como conjunto. Retomando o fluxo de waves, PRD e geração paralela já estabelecido, o ponto novo aqui é a exigência de consistência entre specs para evitar ilhas de implementação. Quando cada pedaço conversa com os outros desde a definição, a integração deixa de ser um remendo tardio e passa a ser uma propriedade do processo.

### Autonomia vale mais que prompts prontos
Prompts e skills não devem ser tratados como soluções finais ou universais. O valor prático está em usá-los como base customizável para adaptar o workflow ao contexto do projeto, da equipe e da stack. Ferramentas como SpecKit, GSS/Get It Done e outras iniciativas servem como referência, mas a maturidade do processo aparece quando você consegue ajustar a execução em vez de depender de receitas fixas.

### A distância entre especificação e código
Especificação e código não são equivalentes: existe uma lacuna operacional entre dizer o que deve ser feito e conseguir que um agente execute isso bem. A spec informa o objetivo, mas não resolve sozinha o método, as limitações do ambiente, o custo de execução nem a estratégia de validação. Quanto maior a ambição da automação, mais importante se torna controlar explicitamente como o agente trabalha.

### O agente precisa de ambiente, não só de instrução
Um agente não opera apenas com PRD, `spec.md` ou `plan.md`; ele depende de ferramentas, restrições e contexto operacional para executar com eficiência. Lembra do controle de portas, bancos por feature, worktrees e validações já usados anteriormente? Aqui isso aparece como parte de uma camada maior: o ambiente de execução precisa ser desenhado para evitar desperdício, reduzir erro e sustentar tarefas longas sem depender apenas de contexto bruto.

### Harness como camada de execução
Harness é o conjunto de condições em volta do agente: ferramentas disponíveis, limites, automações, integrações e regras de operação. Plataformas como Cloud Code, Codex, Open Code e Gemini já entregam parte dessa estrutura, mas projetos mais exigentes precisam ampliar esse controle com mecanismos próprios. O harness transforma uma especificação estática em um processo executável com previsibilidade maior.

### Controle além da geração de código
Quando o processo amadurece, a especificação deixa de mirar apenas o código final e passa a incluir qualidade, comportamento esperado, escolha de modelo, custo e estratégia de execução. Isso significa definir não só “o que implementar”, mas também “em que condições implementar” e “com quais garantias validar”. Esse deslocamento é central para sair de automação pontual e chegar a engenharia de agentes.

### Eficiência operacional: tokens, iteração e automação
Economia de tokens, divisão em iterações e automação de verificações não são otimizações cosméticas; são requisitos para escalar tarefas longas com confiabilidade. Retomando a preocupação anterior com janela de contexto e exploração redundante, o avanço aqui é tratar essas restrições como parte do design do processo. Um workflow bem estruturado reduz sofrimento do agente, melhora qualidade e evita depender de contextos gigantescos para produzir resultado consistente.

### Harness Engineering como próximo nível
Harness Engineering concentra o trabalho de definir como o código será gerado, validado e restringido dentro de um ecossistema controlado. As guidelines deixam de ser apenas instruções soltas e passam a compor uma arquitetura operacional para agentes. A complexidade cresce porque esse desenho depende do projeto, mas é justamente essa adaptação contextual que torna a automação sustentável.

## Transcrição

**[00:00]** Bom, pessoal, seguinte, só para você saber, eu deixei rodando as especificações aqui da quarta wave com quatro features que vão rodar em paralelo. Vou deixar rodando aqui no meu computador e depois, basicamente, eu vou replicar o mesmo processo que eu fiz com as outras três. E eu não quero, obviamente, que você fique olhando a gente desenvolver features. A nossa ideia aqui é entender a ideia do spec-driven development, tá? Então, o que é importante eu ressaltar antes de a gente acabar esse nosso capítulo, onde a gente fala sobre SDD. O SDD é algo extremamente importante. Honestamente, eu não sei como todas essas coisas com inteligência artificial, as mudanças que acontecem ao longo do tempo, nomes como esse podem mudar.

**[00:53]** Mas o fato é que, desde quando a gente se conhece como desenvolvedor, lá atrás, especificações de alguma forma, elas existem, tá? E o grande ponto agora é que, se a gente pensar, a gente sempre desenvolveu de forma geral, pensando nas especificações. Agora, essas especificações têm que estar mais robustas, elas têm que se conversar, e a gente tem que ser capaz de gerar elas de uma forma mais coerente, de uma forma que elas consigam se falar, que os pedaços do software consigam se integrar de uma forma que vai facilitar, na realidade, a nossa vida. Então, eu só queria deixar claro aqui, inclusive, em relação a... possíveis, entre aspas, objeções que você possa ter e possa ter tido, inclusive, ao longo desses capítulos, tá? Então, ponto principal aqui, tá?

**[01:49]** Meu ponto principal aqui não foi analisar a qualidade de código, pode ver que eu não abri absolutamente nenhum artigo, nenhum arquivo, tá? Outra coisa muito clara aqui também, os prompts, essas skills que eu trouxe aqui para vocês, elas não são... Aquelas skills matadoras que vão resolver ali todos os problemas da sua vida. O que eu quero é que você tenha autonomia para que você consiga sim, ter uma experiência onde você consiga customizar o seu processo de desenvolvimento. Existem diversas soluções, GitHub, SpecKit, nós temos o GSS, chama de Get It Done, tem diversas outras. Iniciativas, o Be Mad, então tem bastante coisa que você pode utilizar, usar como referência e tudo mais.

**[02:41]** Mas o meu objetivo aqui foi te dar clareza de como que a gente pode especificar e, na outra ponta, sair um software. Mas lembrando que, no meio do caminho, ali, muita coisa vai poder acontecer. Principalmente, por exemplo, quando eu terminar uma determinada feature, e se eu quiser colocar algo no meio do caminho. Ou, eu terminei tudo isso, e se agora eu quiser começar a trabalhar com outra parte do meu projeto, como é que eu consigo fazer? Obviamente, até mesmo trabalhando com esse PRD, com coisas que a gente acabou de fazer, é possível, inclusive, fazer isso com essas três skills que a gente trabalhou. O principal aspecto aqui que eu quero que você tenha consciência é que...

**[03:33]** Especificação para código é algo, como que eu posso dizer, Que tem uma distância grande, tá? E a distância disso aqui está como O que o agente vai conseguir fazer. E para que esse agente faça isso, Ele não vai precisar de ter apenas a nossa especificação, Tá? A Nossa especificação vai mostrar o que ele tem que fazer. A gente vai ter que entender ao longo do tempo como ele vai fazer isso. Quais as ferramentas que a gente vai colocar na mão Desse nosso agente para ele não ficar perdendo tempo e sofrendo.

**[04:20]** Como que a gente consegue economizar tokens. Como que a gente consegue fazer coisas de uma Forma mais automatizada para garantir mais qualidade. Como que eu não fico dependendo, sei lá, De uma janela de um milhão de tokens para fazer uma tarefa longa? Como que eu trabalho com essas iterações? Então, tudo isso vai depender de coisas que a gente Vai colocar em volta de todo esse sistema ou ecossistema, Normalmente a gente chama isso de harness, Que na realidade acaba se tornando o ambiente em que o agente vai trabalhar. E ele vai ter as suas especificações, As suas restrições, as suas ferramentas, além do harness, vamos dizer assim, Que o Cloud Code, o Codex, que o Open Code, que o Gemini, Com todas essas ferramentas trazem. Então, Muitas dessas restrições de organizações a gente já tem pronto, Por isso que a gente consegue já programar bem com a IA.

**[05:21]** Mas quando a gente quer dar um passo a mais, A gente tem que aumentar esse nível de controle. E esse nível de controle, Ele vai além apenas da especificação para o código. Ele vai da especificação para a qualidade, Ele vai da especificação para o comportamento, Ele vai da especificação pelo tipo de modelo, pelo custo que você pode ter, Pelas estratégias que você pode utilizar, pelas ferramentas que você vai utilizar. Então, eu espero profundamente que você tenha curtido. Essa experiência que a gente teve durante esse aspecto com o SDD, Foram bastante vídeos. Como sempre, Eu gosto de passar alguns pontos mais densos para Que você entenda a linha de raciocínio, Mas obviamente a gente teve que ver comandos sendo rodados, A gente teve que ver pull requests, conflitos, Coisas que hoje você já vai encontrar.

**[06:14]** Então, eu espero que... Com esse capítulo você já seja capaz de colocar o pé na Areia e que você já consiga ter esses fluxos um pouco mais automatizados, Você conseguir entender melhor como você consegue, Como que eu posso dizer, ter Autonomia para especificar o que o agente tem que fazer. Então, especificações elas estão aí para isso e novamente a dica que Eu dou é tente sempre fazer com que uma especificação grude na outra. Para que o processo como um todo acabe Funcionando e que você não tenha ali features isoladas. Beleza? Nosso agente está rodando aqui para gerar as especificações dele.

**[07:01]** E assim que ficar pronto, eu vou fazer todo aquele processo, Vou subir no repositório e também vou deixar disponível para vocês esses... Essas três skills que você pode usar, alterar, E eu super recomendo que você altere essas skills para o seu workflow, Mas que você possa usar como base, comparar, Usar como benchmark, eventualmente você já tem algo parecido, Tem muita coisa que o Luiz mostrou para você que você vai poder utilizar e agregar, Mas daí o nosso próximo passo é a parte de Harness Engineering, Que eu acho que... é o momento onde a gente toma conta dos detalhes, Não só de uma especificação gerando o código, Mas o como esse código vai ser gerado e quais vão Ser as guidelines que a gente vai usar para isso.

**[07:50]** E aí o nível de complexidade realmente começa a aumentar, Mas isso vai depender muito do nível de detalhe E complexidade que o seu projeto vai ter, Porque isso vai variar de projeto para projeto. Beleza? Então, pessoal, prazer! Terminamos esse capítulo falando sobre SDD, Espero que você tenha curtido e até aí o nosso próximo capítulo.

---

← [Finalizando wave 3](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a13-finalizando-wave-3.md) · [Introdução e o que esperar](../m05-introducao-a-harness-engineering/fc09-m05-a01-introducao-e-o-que-esperar.md) →
