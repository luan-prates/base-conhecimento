---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - React.js (Front-end)"
modulo: "Cast members"
aula: 40
titulo: "Testes cast delete error"
duracao: "07:21"
status: transcrita
conteudo_id: 9848
video_id: "7a2dd10a-04b4-42a7-bbf1-ee405e22d19b"
temas: []
---

# Testes cast delete error

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - React.js (Front-end)](../f332-admin-catalogo-de-video-codeflix-react-js.md) › [Cast members](f332-m04-cast-members.md)

← [Testes cast delete](../m04-cast-members/f332-m04-a39-testes-cast-delete.md) · [Create Genero](../m05-trabalhando-com-genre/f332-m05-a01-create-genero.md) →

## Transcrição

**[00:00]** Fala pessoal, como é que vocês estão? Eu espero que vocês estejam muito bem. Eu estou muito bem. Sejam muito bem-vindos, sejam muito bem-vindas a mais uma das nossas aulas. Para você que me conhece, para você que não me conhece, meu nome é Vitalen K. Prazer. Sou engenheiro de software com mais de dez anos de experiência, atualmente trabalhando e morando aqui em Berlim, na Alemanha, e hoje a gente está aqui dando continuidade à parte de testes na nossa feature de listagem dos cast membros, tá? As estágios ali dos membros de elenco. Então, o que está faltando para a gente fazer aqui é muito simples, a gente tem que lidar agora com a parte de erro, né? A tratativa de erro da nossa deleção de categoria e com isso a gente já consegue ali deixar o nosso code coverage já acima de 90%, o que é o nosso foco aqui. Então a gente já consegue deixar bastante testado aqui os nossos elementos e com isso a gente consegue de fato finalizar esses módulos aqui de teste para que a gente dê continuidade no próximo módulo já trabalhando ali lado a lado com um TDD, com o nosso teste aqui de comportamento.

**[01:08]** Então, nos próximos módulos a gente vai ver isso muito mais rápido porque a gente cobriu toda a base de teste, de criação de componentes nesse módulo. Então, com isso, sem mais delongas, vamos dar uma olhada aqui no nosso code coverage, tá bom? Então, olha só pessoal, a gente está muito bem, a gente já tem 94.59%, né? E aí, vindo aqui na minha parte de listagem, uma das coisas que eu quero testar é esse Cast Members Not Deleted. A gente já sabe como resolver esses testes, tá? Então, nada de novo aqui. O que eu vou fazer agora, a gente vai vir aqui e criar o nosso caso Então, a primeira coisa que eu vou fazer aqui, a gente vai vir aqui e a gente vai criar um novo test case. Então, shouldHandleDeleteCategory erro. E aqui dentro a gente vai, agora, mocar o nosso servidor para que ele retorne 500. Então, aqui, primeira coisa, a gente vai ter o nosso server.use E aí, dentro do server.use, a gente vai ter o nosso cast.delete Aqui dentro dele, a gente vai ter o nosso BaseURL apontando com o nosso CastMembers A gente já está passando até o ID aqui, tá bom? E aí, logo em seguida, a gente vai ter a função que a gente vai ter o request, response, contexto e a gente vai retornar aqui com a E aí, a resposta dessa função, ela vai ser um status 500. Com isso, quando essa função

**[02:51]** for invocada, quando esse teste for criado, a gente já tem ali o retorno de erro que é o que a gente está esperando, beleza? E aí, com isso, agora a gente pode pegar a mesma seção que a gente fez aqui em cima e a gente pode fazer aqui também na parte do nosso teste. Então, vamos lá renderizar com providers. E aí, a gente vai esperar que o nome esteja na tela Vou vir aqui fechar. Depois, a gente vai ter que pegar o botão de delete Vamos clicar no botão de delete. E agora, a diferença é que eu espero que a mensagem de erro seja mostrada na tela. E aí, vou vir aqui agora. A mensagem de erro da gente é castmembernotdeleted Vou vir aqui. Vamos salvar. E agora, com isso, eu já devo ter tudo que eu preciso para fazer a parte de teste de erro. Vamos esperar aqui o nosso teste. Perfeito, olha que legal. A gente começou com basicamente todas as linhas em amarelo ou em vermelho e agora a gente já tem aqui muitas delas com 100%, 100%, 100%, 100%. O que me deixou muito feliz. Agora, eu vou vir aqui, vou minimizar aqui o nosso projeto e a gente pode verificar, validar aqui tudo que foi feito até então. Então, eu vou salvar. Olha só, o nosso teste agora está passando. Vamos dar uma olhadinha. A gente tem 95,94% coverage. E uma das coisas que eu queria mostrar para vocês é como é que está o coverage da

**[04:33]** aplicação inteira. A gente não falou sobre isso, mas olha só que legal. A gente vai excluir alguns arquivos, por exemplo, esses arquivos de configuração aqui no src. Esses arquivos aqui, o index. A gente não precisa testar eles. Basicamente, eles são wrappers. Então, não tem muito o que testar. Esse app, a gente vai fazer um teste dele sim. Mas esse reportwebvitals a gente vai remover. A gente vai editar um pouco ali o nosso arquivo de teste para dizer o que inclui, o que não inclui. Então, não precisa se preocupar. O mais importante está aqui, tá certo? Nosso teste coverage agora, ele está muito bom. Então, no total, a gente tem quase 90% em todos os arquivos. Se a gente tirar esses arquivos que eles não estão contando ali para o nosso teste, a gente vai atingir uma nota ainda maior. E agora está fácil de ver aqui como é que está o status, como é que está a saúde de cada funcionalidade que a gente criou junto. Então, dos dois, fazendo uma recapitulação aqui de tudo que a gente fez até então. Na parte de componentes, a gente já tem 100%. A gente tem todos os snapshots testados. Na parte das features, a gente falta um testezinho aqui, tá bom? Que a gente já deixou como desafio para vocês, mas a gente vai estar cobrindo também. E a gente tem aqui alguns componentes, tá? Que a gente vai estar vendo que basicamente todos os statements estão sendo testados. Então, o nosso test coverage está muito legal, está muito bom. A gente já pode pegar tudo que a gente aprendeu até então e já partir para o próximo modo, tá? A gente vai fazer algumas modificações na UI para que a gente tenha um pouquinho mais de facilidade na hora de movimentar,

**[06:16]** de criar aqueles elementos para navegação, por exemplo. Mas, fora isso, a gente já está num ponto bem legal onde a gente já pode dar continuidade. A gente já pode, sim, chegar e utilizar tudo que a gente tem aqui para partir para o próximo modo, beleza? Então, é isso, pessoal. Eu espero que você tenha gostado dessa aula. Se ficou alguma dúvida, não deixe de me mandar a sua opinião. A sua dúvida é muito importante para mim, é muito importante para você também. Então, não deixa, não fica com vergonha, manda lá. Me adiciona em todas as redes sociais. É VitorMLK. Instagram, LinkedIn, GitHub. Todos os lados você vai me encontrar com esse nickname, tá? Então, manda lá. Sempre que eu tenho tempo, eu respondo todos vocês. Eu sinto muita alegria, eu fico muito feliz de ver que vocês têm dúvidas, porque aí eu posso chegar e posso trazer o meu conhecimento para ajudar a sanar essas dúvidas, tá bom? Então, é isso, galera.

**[07:11]** Eu espero que você esteja gostando até aqui. Me deixe aí o seu comentário, me deixe aí o seu feedback, tá bom? Eu vou ficando por aqui e eu vejo você na próxima. Até mais!

---

← [Testes cast delete](../m04-cast-members/f332-m04-a39-testes-cast-delete.md) · [Create Genero](../m05-trabalhando-com-genre/f332-m05-a01-create-genero.md) →
