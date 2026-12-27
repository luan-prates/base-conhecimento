---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Acoplamento e saúde da aplicação ao longo do tempo"
aula: 11
titulo: "Iniciando Execução do Plano"
duracao: "08:33"
status: transcrita
conteudo_id: 18121
video_id: "8a621f31-c928-462f-8bc4-f0c9fe3d67bd"
temas: []
---

# Iniciando Execução do Plano

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Acoplamento e saúde da aplicação ao longo do tempo](fc11-m02-acoplamento-e-saude-da-aplicacao-ao.md)

← [Reescrevendo Planejamento](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a10-reescrevendo-planejamento.md) · [Handoff para Agentes e Inicio da Refatoração](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a12-handoff-para-agentes-e-inicio-da-refatoracao.md) →

## Transcrição

**[00:00]** Bom, pessoal, voltando aqui, ele terminou o processo e eu vi uma coisa bem interessante. Primeira coisa, ele soltou três agentes, um para ver edge case de fluxo de pedido, outro edge case na parte do preço, promoção, frete e imposto e outros pontos cegos de infraestrutura de teste. Agora, olha só que interessante, por isso que eu falei para vocês. Os três agentes encontraram um conjunto enorme de pontos cegos e muitos são exatamente os defeitos plantados. Por quê? Porque eu falei aqui que a gente tem um curso e tem erro ali dentro do nosso sistema. Oversell com linha duplicada, três totais divergentes, frete de e-mail diferente do frete cobrado, imposto fora do total, round two aqui errando meio centavo. Então, isso muda a natureza da rede de segurança. Ela precisa travar o comportamento atual.

**[00:52]** inclusive os bugs, por caracterização, para que qualquer refatoração que os altere seja sinalizada. Galera, isso é uma coisa importante que eu quero que você tenha em mente, que é o seguinte, mesmo que um teste, e você vai pedir para IA fazer os testes, etc., mesmo que você saiba que o software tem um bug, pede para ele fazer o teste que não corrija esse bug. mas que o teste mantenha esse bug do jeito que está. Por que eu estou dizendo isso? Porque você quer manter o comportamento do software inalterado enquanto você tem essa linha de teste. Porque se a gente sair corrigindo o bug agora, a gente desvia do nosso ponto principal. E aqui ele reanalisou, aqui para a gente, e ele falou que encontrou um conjunto enorme de pontos cegos. Então...

**[01:42]** Olha como faz diferença você buscar por edge cases. Então, fica aí a dúvida. Olha o que estava fora do plano. Infraestrutura, e-mail, cobertura órfã, edge cases de negócio, muitos são defeitos plantados. Aqui, o que o plano mudou? A rede de segurança agora explicitamente caracterização. Trava o comportamento atual, incluindo os bugs, etc. Então, está aqui, né? Plano, cobertura determinística, rede de segurança de teste, refatoração piloto. Esse aqui é o nosso plano aqui, que ele separa por parte A, parte B, parte C, e aqui ele bota limpeza, ou seja, ele está trazendo de forma geral o plano, ele está verificando os testes de comportamento baseado nos valores do SIDS. Então ele está fazendo toda a coisa, eu não vou olhar aqui com todos os detalhes do mundo, tá?

**[02:30]** E aqui é uma das partes importantes, que é a refatoração piloto via TDD, usando Dependency Inversion Principle, utilizando o Payment Gateway no Order Service, etc. A verificação aqui, a gente tem uma verificação End-to-End, que ele pede para testar, e ele trouxe riscos, etc. Agora, o que eu posso fazer aqui nesse momento? Eu posso pedir para ele fazer a execução, e ele vai sair executando isso. Eu estou usando o Cloud Code e tem um milhão de janelas de contexto, se eu quisesse eu desse um Enter, provavelmente nessa janela ainda eu conseguiria resolver esse problema, tá? Mas na realidade eu vou pedir para ele fazer algo diferente, tá? Eu vou escrever aqui para ele, aqui ó, faça com que esse plano gere um documento extremamente explicativo na pasta docs barra plan .md. Vou colocar uma coisa assim.

**[03:43]** Faça com que esse plano gere um documento, etc. A implementação não deverá ser executada. Basicamente o que eu fiz é, ao invés de pedir para ele fazer a implementação, eu mudei a ideia falando que não, eu não quero que você implemente, eu quero que você crie um documento e tenha os detalhes da implementação. Por quê? Com esse documento eu consigo quebrar isso em fases, eu consigo dar um clear na minha janela de contexto e fazendo isso por pedaços, tá? Então somente para a gente trabalhar com clear, com a janela de contexto mais tranquila. Mas provavelmente do jeito que eu estava, se eu mandasse ele implementar, ele iria implementar, mas eu quero ir devagar aqui para a gente.

**[04:35]** Então ele trouxe aqui o plano aqui para a gente, fazendo essa alteração, vamos só garantir que está tudo certo. Plano, código didático, e -commerce e problemas, switch passa, objetivo antes refatorar, montar uma rede de segurança, parte 2, documentação expletiva, primeira entrega aqui para a gente. Aí tem parte A, determinística e tal. Então, primeiramente, eu vou colocar a parte yes, eu vou colocar aqui, passa a parte inicial da documentação. Eu vi que ele continuou com as partes do passo a passo ainda no plano. Então, se eu der um Enter, eu não quero que ele continue executando o plano. Então, eu botei aqui para ele fazer somente a parte 1.

**[05:26]** Bom, pessoal, ele falou que criou o documento. Vou ver aqui junto com vocês o documento. E ele perguntou, inclusive, ali se eu quero que ele inicie a implementação das outras fases, tá? Então, eu vou botar aqui para a gente ver o documento. Para ficar melhor, diagnóstico inicial, cobertura de testes, uma rede de segurança ilusória, os três comportamentos, os componentes mais críticos do acoplamento, porque cada existe, é uma lógica pedagógica, obviamente por conta que a gente estava trabalhando, catálogo de edge case e pontos cegos, caracterização de efeitos, dados sujos, rede de segurança de testes, aqui para a gente. A limpeza dos testes rasos. Cinco, refatoração.

**[06:13]** E verificação de como saber se deu certo aqui. Então, a etapa zero ele já fez. Aqui a cobertura determinística. Baseline, tabela antes. E a cobertura, como é que estava antes de métricas. Para depois a gente provavelmente verificar e ver isso aí depois e tudo mais. Então, ele fez isso. O que eu vou fazer agora aqui, No final das contas, vai ser... Eu vou dar um... Um clear pra gente iniciar, tá? Essas tarefas aqui. Então, o que que eu vou fazer aqui pra gente, tá? Eu vou colocar, né? Eu tenho uma parte que eu posso fazer execução de planos independentes ou qualquer coisa desse tipo, mas no final das contas, eu quero... Como que eu posso dizer?

**[07:03]** Eu posso colocar aqui, ó. Baseado no... arroba plan.md crie, implemente as etapas A, B, aqui para mim, e depois C. Eu não quero fazer refatoração por enquanto. Utilize subagentes. Existem comandos para isso, tá, galera? Estou escrevendo... manualmente aqui pra vocês, tá? Tem diversos skills, tem o Superpowers que eu posso usar pra ele fazer desenvolvimento baseado em subagentes, tudo mais. Utilize subagentes de forma paralela paralela à medida do possível para adiantar todo o processo.

**[08:05]** Basicamente é isso que a gente tá colocando aqui. E... Vou tirar aqui do modo plan. Vou botar direto aqui. Vamos ver como é que ele vai rolar. Vou dar um enter. E vamos nessa, galera. Vou deixar esse cara rodando. E vou parar esse vídeo por aqui. Talvez para ele não ficar muito grande. A gente volta depois da implementação.

---

← [Reescrevendo Planejamento](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a10-reescrevendo-planejamento.md) · [Handoff para Agentes e Inicio da Refatoração](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a12-handoff-para-agentes-e-inicio-da-refatoracao.md) →
