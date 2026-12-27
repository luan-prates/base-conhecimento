---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Acoplamento e saúde da aplicação ao longo do tempo"
aula: 10
titulo: "Reescrevendo Planejamento"
duracao: "09:34"
status: transcrita
conteudo_id: 18120
video_id: "4e76ce03-a05d-4483-b3d3-e095341e6726"
temas: []
---

# Reescrevendo Planejamento

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Acoplamento e saúde da aplicação ao longo do tempo](fc11-m02-acoplamento-e-saude-da-aplicacao-ao.md)

← [Planejando Refatoração](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a09-planejando-refatoracao.md) · [Iniciando Execução do Plano](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a11-iniciando-execucao-do-plano.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente caiu nessa situação, a gente criou um plano e etc. Mas como eu falei para vocês, a gente precisa de uma rede de segurança. Então o que eu vou falar é o seguinte, aqui para o meu Cloud no modo planejamento. Uma vez que você tem de forma determinística a cobertura nesse plano, quero adicionar uma das etapas... mais importantes que não colocamos que é uma rede de segurança de testes para os componentes dessa forma teremos menos medo de refatorar ok?

**[00:59]** de refatorar então eu vou colocar assim, logo avalie profundamente os testes atuais, com um plano de criar os testes que realmente importam para o negócio, ou seja, que trabalham e mudam o comportamento do sistema, incluindo integrações e regras de negócio.

**[01:52]** E remova testes óbvios e rasos que não agregam valor, tá? Agora tem um ponto aqui, tá, pessoal? Isso aqui é uma observação importantíssima nesse prompt, tá? Tome muito cuidado pra você fazer o que eu tô fazendo aqui, tá? Que é definir quais são os testes que são importantes pro negócio e pedir pra ele remover teste. Galera... Eu recomendo que, principalmente se você estiver num sistema grande ou qualquer coisa desse tipo, não faça necessariamente um prompt raso dessa forma. Eu estou colocando aqui muito mais por questão de tempo. Nosso aspecto aqui não é criar o melhor código do mundo, tá? Mas você tem que tomar muito cuidado e ter uma definição muito clara do seu projeto, da sua equipe, da estratégia que vocês têm de teste, principalmente, para dizer... O que é um teste importante ou o que é um teste que não?

**[02:53]** Qual teste que é redundante eu posso remover? Qual teste eu devo criar? Somente para você fazer um negócio desse e o sistema sair removendo um monte de testes que às vezes eram importantes e às vezes ele criar até testes demais. No nosso caso aqui eu escrevi de forma simplificada porque é um exemplo pequeno e tudo mais. Mas, novamente, tome muito cuidado na hora de você fazer a refatoração e na hora de fazer a criação de testes. E vou colocar, se tiver que fazer alguma modificação em arquivos para refatoração, utilize TDD, que é Test Driven Development. Ou seja, Ele escreve o teste primeiro e depois faz o teste não passar, faz a alteração do código e depois disso faz o teste passar.

**[03:46]** Ou seja, não sei se você tem conhecimento de TDD. Mas eu super recomendo. E uma das formas que eu vejo que é uma das formas mais seguras hoje em dia de trabalhar com IA é também utilizando TDD, porque você consegue focar bastante no negócio. Então, vai uma dica boa. Faça alguns testes utilizando o Test Driven Development. Tudo que eu tenho feito ultimamente, utiliza. E eu tenho tido, assim, muitos bons resultados, tá? Não é regra e não é algo que você possa falar Wesley está falando para todo mundo só usar TDD. Não. O que eu estou dizendo é que TDD está sendo muito efetivo para muitos tipos de projetos que eu desenvolvo, tá? Então, vou dar um Enter aqui para ver a nossa iteração. Perceba, galera, estou fazendo isso da forma mais simples possível e manual, porque o meu objetivo aqui não é te dar uma skill pronta para você dar um Enter e resolver os seus problemas dos seus testes.

**[04:38]** Não, o que eu quero aqui é que você entenda realmente, de fato, em nível mais arquitetural, em nível mais baixo nível, né? Como você deve se preocupar com os componentes do seu sistema? Aí, se em algum momento você quiser automatizar, você criar skills, fazer um monte de coisa, fica na liberdade. Mas o que eu quero trazer agora aqui para você são questões... mais arquiteturais, um pouquinho mais de baixo nível, e por isso que eu acredito que seja importante eu fazer manual, mesmo que eu não tenha um prompt preciso, eu poderia estar copiando e colando, mas eu estou iterando aqui e fazendo esse processo junto com vocês, e o interessante é que durante esse processo eu não sei o que vai acontecer. A gente tá fazendo isso em conjunto, né?

**[05:25]** Eu tô gravando essa aula de forma não determinística, não consigo forçar o resultado dessa aula aqui pra gente, então vamos aguardar. Bom, pessoal, ele gerou a parte aqui, a gente vai ler junto, eu não li, tô fazendo isso com vocês aqui, tá? Uma coisa que ele falou é que ele encontrou um ponto crítico do SIDS. Não são idempotentes. Eu não sei se você sabe o que é idempotência, mas basicamente é algo que prevê algum tipo de duplicação. Imagina que eu rodo duas vezes o sistema para preencher meu banco de dados e ele vai duplicar os dados. Idempotência é quando você consegue perceber que aquela informação já está lá, logo, ela não precisa ser mexida. Como a gente está trabalhando com, entre aspas, um banco de dados em array aqui, etc.

**[06:13]** Ele fala que não está sendo idempotente, logo, ele vai ter que ter um helper para fazer um reset e um recede ali por testes. Se ele vai criar um teste, ele tem que conseguir zerar a base e criar de novo. Aí ele colocou aqui, plano atualizado, nova parte C, rede de segurança com os testes, o coração do plano. C0, isolamento, descobrir que os seeds não são idempotentes. Ele colocou aqui a solução, limpeza, remover 18 testes rasos. Testes que importam desconto real, A regra se é elegível, estoque, multa e etc., etc., etc. Abordagem por tipo de mudança. A rede de segurança usa a caracterização, Trava o comportamento atual, passa a ver. Ou seja, ele está falando o importante. A refaturação piloto, A parte D usa TDD para ele fazer a refaturação.

**[07:01]** O detalhe que corrigi é que o skip original acertava a ordem por status, Mas o create order lança falha. Então, Ele trouxe alguns pontos aqui. Agora, olha só que interessante. Ele está perguntando se eu quero que... Se eu tenho alguma ressalva, Ordem ou coisa desse tipo, tá? Ele manteve o plano e esse piloto não derruba o Order Service ainda e etc. A prova de que a linha se sustenta É ser criado mais três testes críticos verdes, Cobertura nova e dar um npm start inalterado. Agora, galera, Eu vou passar uma dica para você, tá? Uma dica com todo o coração do meu carinho. O que eu faço, eu vou falar o seguinte. Reanalise, Reanalise todo o plano. E Principalmente na parte De testes automatizados, Busque por edge cases E pontos cegos que Eventualmente não seriam testados.

**[08:20]** Galera, sempre quando você fizer um módulo de planejamento, Independente da ferramenta, tá? Se você quiser ter uma chance maior de sucesso ali na IA, Quando ela gerar um plano, escreve assim pra ela. Analise seu plano e busque por edge cases ou qualquer coisa que Possa fazer com que o resultado esperado não funcione da melhor forma possível. Algo desse tipo. E estou falando isso de forma manual aqui, tá? Perceba que tudo que eu estou fazendo é manual E eu quero que você tenha essa experiência. Eu sei que a gente já veio de módulos de SDD, né? Módulos de Harness, Engineer, muita coisa roda automático de implementações, Mas para você criar toda essa linha de proteção e etc., Você tem que ter fundamento e por isso que eu estou Fazendo as coisas aqui de uma forma mais manual.

**[09:15]** Aqui pra gente tá então basicamente essa é a pegada Vamos aguardar agora que a IA terminar e assim que Ela terminar a gente volta no próximo vídeo porque eu não Quero deixar esse vídeo gigante aqui pra gente, vamos nessa

---

← [Planejando Refatoração](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a09-planejando-refatoracao.md) · [Iniciando Execução do Plano](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a11-iniciando-execucao-do-plano.md) →
