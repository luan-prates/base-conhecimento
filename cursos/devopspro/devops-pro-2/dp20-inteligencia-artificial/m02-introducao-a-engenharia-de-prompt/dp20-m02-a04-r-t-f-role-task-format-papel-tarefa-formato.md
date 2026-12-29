---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Inteligência Artificial"
modulo: "Introdução a Engenharia de Prompt"
aula: 4
titulo: "R-T-F: Role, Task, Format (Papel, Tarefa, Formato)"
duracao: "08:26"
status: transcrita
conteudo_id: 1263
video_id: "51fb11fd-20b7-4af8-9930-3d23ea2fa070"
temas: []
---

# R-T-F: Role, Task, Format (Papel, Tarefa, Formato)

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Inteligência Artificial](../dp20-inteligencia-artificial.md) › [Introdução a Engenharia de Prompt](dp20-m02-introducao-a-engenharia-de-prompt.md)

← [Frameworks para construir Prompts](../m02-introducao-a-engenharia-de-prompt/dp20-m02-a03-frameworks-para-construir-prompts.md) · [Framework T-A-G: Task, Action, Goal (Tarefa, Ação, Objetivo)](../m02-introducao-a-engenharia-de-prompt/dp20-m02-a05-framework-t-a-g-task-action-goal-tarefa-acao.md) →

## Conteúdo

**❌ Forma Errada:**

Me ajude com Docker

**✅ Forma Certa:**

**Papel**: Você é um consultor sênior em estratégia de containerização com experiência em otimização de infraestrutura.

**Tarefa**: Analise os prós e contras de migrar nossa arquitetura monolítica atual para containers Docker, considerando nossa equipe de 8 desenvolvedores e orçamento limitado.

**Formato**: Apresente uma análise estruturada com: benefícios, desafios, custos estimados, timeline de implementação e recomendações finais.

## Transcrição

**[00:00]** Vamos falar primeiro aqui do Holy Task Format, ou papel, tarefa e formato. O objetivo desse framework aqui é criar o seu prompt de uma forma estruturada e simples, dando um direcionamento de persona e também de saída. Ou seja, aqui o foco é qual vai ser o papel que a minha inteligência artificial vai exercer e qual vai ser o formato de saída. Eu quero ir em Markdown, JSON ou deixar ali uma estrutura bem clara do que você quer que seja retornado. E quando é que você vai utilizar esse cara? Quando você precisa de clareza de papel e também na estrutura de saída. E aí, aqui, eu tenho três elementos básicos na minha estrutura. Primeiro, o papel, que é bem parecido com o que a gente já fez, que é a entidade, a persona que eu quero que a IA assuma.

**[00:51]** Eu vou botar lá, você é um engenheiro DevOps, ou você é um especialista, você é um mentor, enfim. Eu vou definir qual é o papel que ele exerça. Depois, eu vou dizer a tarefa, vou dizer a ação ou conjunto de ações que eu quero que a IA realize. E aí eu posso botar informações também de contexto, dar recomendações, dar um direcionamento para resolver o problema ou criar ali o que eu estou precisando. E o formato, que também é um dos pontos importantes, é a estrutura ou estilo de saída que eu quero que ele apresente. Então, por exemplo, se eu quiser criar uma saída personalizada com um tom de voz específico, não, mas um tom de comunicação, eu vou utilizar aqui tudo declarado no formato.

**[01:42]** Então, eu posso colocar o formato de texto, posso botar aqui a estrutura que eu quero de retorno ou também o tom de comunicação vamos ver um exemplo prático aqui deixa eu compartilhar aqui a minha tela e aí aqui eu tenho a abordagem com o exemplo errado e o exemplo correto então deixa eu mostrar aqui para você por exemplo eu tenho aqui deixa eu conferir aqui ver se tá aqui beleza eu tenho aqui ó um prompt simples ó me ajuda com o doc vamos ver o que que ele vai falar aqui ó claro vou ajudar com doc e para tá chegando aqui vamos lá claro vou te ajudar com doc para te ajudar, preciso saber qual o seu objetivo.

**[02:28]** Ou assim, o que você está tentando fazer com o Docker. Deixa eu ver se dá para diminuir aqui. Dá. É aqui, ó. Ele vai perguntar qual é o sistema operacional que eu estou utilizando. Vai pedir exemplos. Aqui, no caso, eu não dei nenhum direcionamento. Eu simplesmente coloquei, ó, me ajuda aí, e eu vejo muita gente fazendo isso em fórum, colocando lá na hora de tirar alguma dúvida, fazendo dessa forma, pô, me ajuda com o doc, você não tem clareza no que você está querendo ali de ajuda, então é importante fazer dessa forma, colocar aqui exatamente o que você está precisando precisando então vou colocar aqui agora uma estrutura de exemplo utilizando aqui o rtf e aí aqui ó vamos ver deixa eu colocar aqui no notepad inicialmente para ficar melhor de mostrar aqui para você então aqui ó vamos lá, aqui ficou melhor. Então aqui eu botei um papel, eu coloquei aqui a role.

**[03:27]** E aí eu botei, você é um consultor sênio em estratégia de containerização, com experiência em otimização de infraestrutura. Isso aqui foi a minha role, o meu papel. E aí como eu falei, eu gosto de colocar aqui em formato Markdown. Então aqui eu botei um negrito com dois pontos. Poderia ser aqui também daquela forma que eu fiz antes sem problema nenhum. Depois eu coloquei aqui, tarefa. Analise os prós e os contras de migrar nossa arquitetura monolítica atual para containers Docker, considerando nossa equipe de oito desenvolvedores e orçamento limitado. Então aqui eu coloquei a tarefa, mas também adicionando contexto. Eu falei aqui, olha, eu quero análise de prós e contras para migrar a nossa arquitetura, considerando, dando um contexto adicional, que a nossa equipe é formada por oito desenvolvedores e tem orçamento limitado, ou seja, o dinheiro não é infinito.

**[04:26]** E aí aqui eu tenho o formato de saída. Apresente uma análise estruturada com benefícios, desafios, custos estimados, timeline de implementação e recomendações finais. Então você vê que eu defini exatamente como eu quero o formato de entrega. Os tópicos, eu poderia colocar aqui subtópicos também. Eu quero um tópico de benefício, de desafios, custo estimado, timeline de implementação e recomendações finais. Então, cara, utilizar essa estrutura para, por exemplo, gerar uma documentação ou um resumo, cara, ajuda bastante. Você vê que aqui eu consigo definir exatamente a saída que eu quero. É claro que dá para você utilizar com outras coisas.

**[05:13]** Então, aí, ó, executei. E aí, olha só que legal. Ele me dá aqui exatamente o que eu solicitei. Olha lá. Me dá todas as informações. Aqui, eu tenho exatamente os benefícios. Aí me fala portabilidade, escalabilidade de manutenção, processo de deploy automatizado, colocando-se ICD, melhoria de gerenciamento de dependências, experiência e capacitação da equipe. E aí eu boto os desafios. Curva de aprendizado. Ou melhor, ele bota, né? Curva de aprendizado, sobrecarga operacional inicial. Então, cara, faz todo sentido. Você está começando ali com o Docker, você tem a curva de aprendizado. Você tem uma sobrecarga operacional ali inicial.

**[06:00]** Complexidade de debug, sim. Até você estruturar essa nova forma de execução, o Complexidade de debug, sim, até você estruturar essa nova forma de execução, o debug, a resolução de problemas, vai ser mais complexo. Performance, ele diz aqui sobre a containerização, raramente introduzir overhead significativo, mas um ambiente muito restrito de recurso pode ser um ponto de atenção. É verdade, isso é verdade, pode ser um ponto de atenção. Gestão de dados persistente, o problema de volume que o Docker tem. Inclusive ele fala aqui, custo estimado. E aí ele coloca aqui um custo. É claro que, assim, custo estimado varia. Ele colocou aqui treinamento de 800 reais, botou tempo de estudo aqui de duas semanas. Talvez aqui, essa parte de custo, eu teria que colocar mais insumos, colocar mais informações para ter mais precisão, mas, olha, é um exemplo aqui bem palpável, e aí ele dá aqui um resumo de investimento, legal, então você que quer, de repente, defender um treinamento, você colocar ali as informações e montar o seu prompt aqui, utilizando essa estrutura, vai te ajudar. E aí, aqui, timeline de implementação, ele coloca aqui, de novo, depende, teria que, de repente, colocar aqui mais insumos e tal, colocar mais informações. E aí, ele dá aqui as recomendações finais, vai mostrar aqui as etapas e depois dá aqui um resumo.

**[07:28]** Então aqui ele me entrega exatamente o que eu quis, o que eu pedi aqui, definindo ali também o papel e se coloca realmente numa posição de um consultor sênior em containerização, você vê que a forma que ele estrutura, até a forma que ele escreve, o tom que ele retorna ali, o output, mostra que é realmente um consultor sênior. Então, o RTF você vai utilizar principalmente nesses casos, quando você precisa ter aqui o papel muito bem definido e também o formato de retorno. Você vai utilizar esse carinha aqui. É claro que, eu já vou até adiantar, não existe um framework absoluto.

**[08:17]** Cada caso é um caso, depende da demanda, da complexidade do prompt e o resultado que você espera. Então, agora vamos para o próximo.

---

← [Frameworks para construir Prompts](../m02-introducao-a-engenharia-de-prompt/dp20-m02-a03-frameworks-para-construir-prompts.md) · [Framework T-A-G: Task, Action, Goal (Tarefa, Ação, Objetivo)](../m02-introducao-a-engenharia-de-prompt/dp20-m02-a05-framework-t-a-g-task-action-goal-tarefa-acao.md) →
