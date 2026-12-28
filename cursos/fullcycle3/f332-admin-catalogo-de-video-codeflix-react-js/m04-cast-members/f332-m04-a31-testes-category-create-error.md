---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - React.js (Front-end)"
modulo: "Cast members"
aula: 31
titulo: "Testes-category create error"
duracao: "06:05"
status: transcrita
conteudo_id: 9637
video_id: "a9f251fa-e4da-4f68-8b03-7a34b4190313"
temas: []
---

# Testes-category create error

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - React.js (Front-end)](../f332-admin-catalogo-de-video-codeflix-react-js.md) › [Cast members](f332-m04-cast-members.md)

← [Testes-category create](../m04-cast-members/f332-m04-a30-testes-category-create.md) · [Testes-category refactor slice](../m04-cast-members/f332-m04-a32-testes-category-refactor-slice.md) →

## Transcrição

**[00:00]** Fala pessoal, como é que vocês estão? Eu espero que vocês estejam muito bem, eu estou muito bem, sejam muito bem-vindos, sejam muito bem-vindas a mais uma das nossas aulas. Galera, pra você que me conhece, pra você que não me conhece, meu nome é Vito Alencar, eu sou engenheiro de software com mais de 10 anos de experiência, atualmente trabalhando e morando aqui em Berlim, na Alemanha, e vamos dar aqui continuidade a nossa parte de teste. A gente está quase terminando ali a parte de criação, mas eu acho muito importante que a gente venha e sempre fale aqui o passo a passo, como é que a gente entende o teste, o que a gente está tentando alcançar, o que a gente está tentando atingir, e hoje não é diferente, a gente conseguiu ali, na aula passada, já com poucas linhas de teste, cobrir 80% basicamente do nosso cérebro, e essa aula aqui agora vai ser bem rapidinha, a gente vai focar rapidamente nos itens que estão faltando, e a gente vai utilizar as mesmas coisas que a gente aprendeu na aula passada, então uma das coisas que a gente vai estar revisitando é o conceito da gente estar criando ali o server.use dentro do teste, para que a gente possa sobrescrever o comportamento, tá? Então vamos dar uma olhada aqui na tela, o que a gente precisa testar, o que ficou faltando foi muito pouquinho, tá bom? Simplesmente a parte do Toggle e o nosso CategoryNotCreated, então vamos endereçar passo a passo, beleza? Então a gente não está testando o nosso Toggle e lembrando o porquê, isso aqui é do design do nosso, no nosso formulário a gente tem um Toggle, que ele aqui é um pouquinho diferente, ele não é um input, e para

**[01:42]** isso a primeira coisa que a gente vai ter que vir aqui e fazer, é no meu CategoryForm, eu já até adicionei aqui, mas eu quero voltar e mostrar para vocês, eu criei um DataTestID, como esse elemento é um elemento simples, né? A gente só pode colocar o ID diretamente nele, coloquei um ID no IsActive, e a gente pode simplesmente, para não estar criando outro teste só para isso, a gente pode adicionar no mesmo teste, então vou vir aqui, no meu CreateCategoryTest, e agora eu vou adicionar também o meu Toggle OnceIsActive, e a gente vai pegar ali pelo teste, e agora a gente vai vir aqui, e vai ter um FireEvent para o click no IsActive, ou seja, como ele é um Toggle, ele tem um evento de click, e se eu fizer isso, olha só que legal, ao finalizar o meu teste, o meu Covered vai ser atualizado, e agora o nosso handle Toggle está sendo coberto, olha só, já 95% de cobertura de teste nessa tela, que por enquanto não está fazendo muita coisa, mas é importante que a gente teste todos esses elementos, e eu agora, para a gente ter 100% de cobertura de teste nessa tela, e a gente vai criar o caso aqui de falha, então eu vou vir aqui, criar um novo ItShouldHandleSubmitError, e agora eu vou ter basicamente o mesmo submit,

**[03:24]** com a diferença que eu vou ter um Server.use, que vai me retornar 500, e de resto a gente vai ter os mesmos elementos, então a gente vai ter o RenderWithProviders, a gente vai ter o nome, o DescriptionIsActive, o Submit, sendo tratados da mesma maneira, e agora o que eu posso fazer é simplesmente eu vou vir aqui, colocar o Notch na frente, vou salvar, parar meus testes aqui, a gente quer que o nosso teste dê errado, vamos ver o que ele tratou aqui, olha só, de fato esse elemento parece existir na tela, vamos ver se ficou faltando mais alguma coisa, o erro CreateEmCategory tá errado, a gente vai vir aqui no CreateCategory, e a mensagem correta é CategoryNotCreated, vamos vir aqui, agora sim eu consigo ver o Log, o Diff do elemento que de fato está na tela, então olha só, a gente tem um aqui com o texto correto que a gente quer endereçar, e esse texto agora, dado que o texto está correto eu posso vir aqui, simplesmente tirar o Notch da frente, e voilá, a nossa página de CreateCategory tá 100% testada, olha só que legal, então recapitulando o que a gente fez, nessa aula a gente adicionou aqui mais um caso de teste, agora tratando ali o erro, onde a gente

**[05:08]** sobrescreveu o nosso post para ele retornar o erro 500 dentro do meu teste, e a gente performou todas as modificações, incluindo o nosso IsActive, o nosso botão Toggle aqui que estava faltando, e agora o nosso caso de teste está 100%, olha só, agora a coisa começa a melhorar, vocês começam a ver que de fato o nosso cobertor total de teste dessa fita já está em 78%, a gente vai continuar até que tudo fique verdinho, e a gente vai ficando por aqui, eu espero que vocês tenham curtido essa aula, se ficou alguma dúvida pessoal, me manda, sua pergunta é muito importante para mim, para você, para todos nós, tá certo? me adiciona lá em todas as redes sociais, é VitorMLK, tá bom? Manda sua dúvida, vamos fazer esse networking, é muito importante, aproveita esse canal aí, e eu vou ficando por aqui pessoal, eu vejo você na próxima, até mais!

---

← [Testes-category create](../m04-cast-members/f332-m04-a30-testes-category-create.md) · [Testes-category refactor slice](../m04-cast-members/f332-m04-a32-testes-category-refactor-slice.md) →
