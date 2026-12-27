---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Fundamentos"
aula: 3
titulo: "Nossos workflows de desenvolvimento com IA"
duracao: "04:33"
status: transcrita
conteudo_id: 17644
video_id: "935c7626-7e63-4da3-9e25-4aad028accac"
temas: []
---

# Nossos workflows de desenvolvimento com IA

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Fundamentos](fc08-m07-projeto-pratico-workflow-base.md)

← [Dinâmica de desenvolvimento do projeto Greenfield](../m07-projeto-pratico-workflow-base/fc08-m07-a02-dinamica-de-desenvolvimento-do-projeto-greenfield.md) · [Artefatos do Claude Code que vamos usar](../m07-projeto-pratico-workflow-base/fc08-m07-a04-artefatos-do-claude-code-que-vamos-usar.md) →

## Resumo da plataforma

### Workflow apressado versus workflow com engenharia
Workflows de desenvolvimento com IA se dividem, na prática, entre um uso apressado e um uso orientado por engenharia. O caminho apressado começa pedindo código cedo demais, sem preparar contexto, regras ou arquitetura, e por isso a IA responde com base em padrões genéricos ou parcialmente inferidos do projeto. O resultado costuma ser código inconsistente, bugs e alucinações. Quando isso acontece, o desenvolvimento entra em retrabalho: ou a correção volta a ser manual, ou surge um ciclo improdutivo de novos prompts tentando consertar saídas mal fundamentadas.

### Fundação da IA no projeto
A fundação da IA é a base que sustenta o uso consistente dos modelos dentro do desenvolvimento. Ela inclui contexto do projeto, padrões adotados, regras de implementação, definição de prompts, ferramentas, agentes e automações. Essa camada existe para alinhar a geração da IA à arquitetura real do sistema, em vez de deixar o modelo decidir sozinho como estruturar a solução. Sem essa fundação, a IA produz algo plausível; com ela, produz algo mais aderente ao que o projeto exige.

### Planejamento antes da geração de código
Código consistente surge depois que a arquitetura já está estabelecida e o que deve ser desenvolvido foi planejado. Nesse fluxo, os prompts deixam de ser tentativas isoladas e passam a operar sobre uma base previamente definida, o que reduz ambiguidade e melhora a previsibilidade da resposta. O valor do prompt estruturado não está apenas na forma do texto, mas no fato de ele carregar decisões anteriores sobre contexto, restrições e direção técnica. A geração de código passa a ser uma etapa de execução orientada, não um ponto de partida improvisado.

### O custo-benefício de investir na base
Construir a fundação exige mais esforço no começo, e por isso é comum haver hesitação inicial. Esse custo inicial, porém, evita ficar preso em um fluxo de correções, tentativas e frustração ao longo do desenvolvimento. O ganho aparece na consistência do código, na redução de retrabalho e na capacidade de manter a IA alinhada ao projeto. Em vez de parecer mais lento, o processo se torna mais eficiente porque reduz desvios acumulados.

### Fundação vale para Greenfield e Brownfield
A necessidade de fundação não depende de o projeto ser Greenfield ou Brownfield. Em ambos os casos, é preciso escolher bem os modelos, entender os contextos, definir prompts adequados e organizar o uso de agentes e automações. A diferença entre os cenários muda o contexto disponível e as restrições do sistema, mas não elimina a necessidade de preparar a base. O uso responsável da IA começa pela adaptação ao ambiente real do projeto.

### IA como extensão da disciplina de engenharia
Desenvolver com IA não substitui decisões clássicas de engenharia de software; amplia a importância delas. Arquitetura, design, escolha de componentes, boas práticas e boas decisões continuam sendo o que orienta a construção correta da aplicação. A diferença é que agora essas definições também servem para guiar a IA, e não apenas a equipe humana. Se a base técnica não estiver definida, o objetivo do projeto até pode existir, mas não será construído de forma correta.

## Transcrição

**[00:00]** Nesta aula nós vamos falar sobre workflows de desenvolvimento com IA. E aqui o foco não é falar sobre boas práticas e etapas, mas mais para o nosso uso diário. Nós devemos mudar essa mentalidade de como nós usamos IA. Com certeza, nesta disciplina, você já tem uma visão totalmente da forma que tem que ser usado IA no dia a dia. Mas vamos deixar isso bem claro. Essa nossa experiência que não é padronizada, que não segue nenhum paradigma, ela deve ser abandonada, porque ela vai só nos trazer problemas. Então, eu quero falar sobre esse workflow apressado com a IA e o workflow que nós vamos ver, que está aqui em verde, que é usando engenharia com inteligência artificial, que é o objetivo do nosso MBA.

**[00:56]** Porque quando nós estamos utilizando a IA sem fundação, ou entendemos a IA de maneira incorreta, nós queremos já começar com os prompts, eu quero pegar alguma coisa pronta e ver a IA gerar um código. Aí ela não vai seguir padrão, ela vai seguir o padrão dela, ou talvez usar até alguns padrões quando ela consegue identificar no projeto, mas vai acontecer uma série de bugs, a IA vai alucinar, vai gerar um código inconsistente. E aí você vai desistir, vai fazer as correções manualmente. Não, a IA não está conseguindo mexer aqui, então eu mesmo vou fazer a correção. Ou senão você entra no loop de pedir para a IA corrigir com mais prompts, vai atrás de mais prompts, imaginando que este é exatamente o problema entrando nesse loop.

**[01:49]** Então veja, você começa apressado aqui, não dá fundação para a IA. Diferente de quando você trabalha com engenharia, porque nós nos preocupamos com as fundações. Trabalhamos no contexto, em padrões, em regras, nos prompts, ferramentas, mais uma série de coisas, tudo para dar essa base necessária, sustentando a arquitetura do projeto. Então, a partir disso, planejamos o que tem que ser desenvolvido. Usamos prompts estruturados, com tudo isso que foi feito, com a arquitetura já estabelecida, com o que nós queremos, aí sim temos o código alinhado para ter um resultado consistente.

**[02:40]** Esse é o nosso objetivo. Você deve mudar essa mentalidade se ainda acha que às vezes pode ficar nesse ponto aqui. Então veja, no começo nós rateamos um pouco nessa fundação. Mas o custo-benefício dela é imenso. Já aqui em cima, ficamos sempre presos aqui e, na verdade, perdidos. E é justamente todas aquelas raivas que nós já passamos com o IA. Portanto, isso que nós estamos falando de fundação da IA é essencial. Não interessa se o seu projeto é Greenfield ou Brownfield. É necessário escolher muito bem, saber trabalhar com os modelos, definir, entender os contextos, definir prompts, trabalhar com os agentes, trabalhar com as automações.

**[03:29]** É aqui que vai ser o nosso foco agora. Para aí sim, Conseguirmos desenvolver a aplicação seguindo a arquitetura estabelecida, os designs, as boas práticas e boas decisões. Quando você não trabalha com essa fundação, o seu foco... Fica exatamente aqui, você está focando na aplicação. E óbvio que nós queremos desenvolver essa aplicação para ter o projeto e o produto à disposição, para que ele gere valor para a empresa. Mas tudo começa com uma boa fundação. Sabe quando não tínhamos IA, você tinha que fazer boas definições de arquitetura, escolher bons designs, escolher bons componentes?

**[04:20]** É a mesma coisa agora quando nós estamos utilizando inteligência artificial. Sem isso definido, o nosso alvo, o nosso objetivo não vai ser construído de forma correta.

---

← [Dinâmica de desenvolvimento do projeto Greenfield](../m07-projeto-pratico-workflow-base/fc08-m07-a02-dinamica-de-desenvolvimento-do-projeto-greenfield.md) · [Artefatos do Claude Code que vamos usar](../m07-projeto-pratico-workflow-base/fc08-m07-a04-artefatos-do-claude-code-que-vamos-usar.md) →
