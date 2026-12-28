---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Camada de aplicação categorias"
aula: 15
titulo: "Melhorando os testes de paginação do usecase"
duracao: "06:25"
status: transcrita
conteudo_id: 7528
video_id: "ef53d83c-2c39-4fa6-9532-8256c5813106"
temas: []
---

# Melhorando os testes de paginação do usecase

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Camada de aplicação categorias](f338-m04-camada-de-aplicacao-categorias.md)

← [Implementar o usecase de listagem de categorias](../m04-camada-de-aplicacao-categorias/f338-m04-a14-implementar-o-usecase-de-listagem-de-categorias.md) · [Finalizando os testes do usecase de listagem de categorias](../m04-camada-de-aplicacao-categorias/f338-m04-a16-finalizando-os-testes-do-usecase-de-listagem-de.md) →

## Transcrição

**[00:00]** Continuando aqui o nosso use case de listagem de categorias, faltam algumas coisinhas nele e também faltam algumas implementações no nosso teste, ou seja, finalizar nosso teste para validar está chamando da 7.1.1 Vamos lá no nosso use case de categoria, temos aqui o nosso de listagem de categorias, que é esse daqui, esse disto aqui ainda não está completo, porque eu preciso passar nele exatamente o que esse paginate aqui está me retornando, ou seja, eu preciso passar para lá todos esses dados, porque eu preciso passar isso depois para o meu controller, que vai chamar esse use case para o meu controller depois através de um press enter, o próprio press enter do meu controller, ele formatar esses dados. Então vamos passar isso aqui para o nosso GTO, vamos deixar esse GTO agora completo, dele aqui, control, então a gente já passou para cá os itens, o total, e agora vou passar os demais, first page, first page, front page, back page, total, front, vamos embora.

**[01:02]** Aí, esses caras aqui, deixa eu até copiar aqui para, já vou deixar eles meio que pré-configurados para o padrão depois do press enter do lado, vamos chamar ele de last page, como é a saída eu deixo do jeito que eu quiser, eu vou ter o first page, first page, show, show final.

**[01:48]** Como eu fiz isso agora, isso já quebra nossos testes e também o nosso use case já para de funcionar. Agora eu preciso passar esses dados para o meu GTO de saída, vamos passar aqui os demais dados, o que o nosso GTO de saída precisa, o last page, last page, opa, last page, próximo, first page, back page, show, new file, perfeito.

**[02:48]** Tudo ok, o parágrafo está tudo ok, deixe eu dar um ctrl J, abro o nosso terminal e rodo o nosso teste novo, opa, quebrou alguma coisa, last page, o que esse last page está retornando, talvez tenha um erro na própria interface, aqui, last page, retorna mentira, tá certo, last page, tá certo, inteiro, vou dar um ctrl J de novo, ler direito o que estou falando aqui, ah sim, veja que o nosso repositor, presta bastante atenção, ele não tem o last page, então a gente tem que melhorar os testes, então o que eu vou fazer, deixa eu dar um ctrl J aqui, já tem corrigido o teste, já vem a gente ver a nova implementação, list de categorias, então ctrl C, a gente tem que implementar os demais metas desse cara aqui, o que eu vou fazer, eu vou jogar esse aqui para o meta abaixo, e faltou também a gente fazer o mock reclose, vou fazer esse mock reclose, no clear down, que vai ser chamado depois no final, como a gente vai ter mais um meta agora nesse nosso teste, é importante fazer isso, vou pegar o nosso mock reclose, e eu vou criar aqui, um meta que vai criar

**[04:45]** para mim esse mock repugnation, que eu vou depois poder reaproveitar, que a gente vai fazer um teste, tanto para, no caso aqui, um com a listagem vazia, outro com a listagem de dados, então a gente vai simular esses dados aqui agora, novos dois comportamentos, embora o meta de integração faça mais sentido, vou criar o nosso mock repugnation, eu pego isso daqui, jogo para cá, no final eu retorno isso, aqui eu criei uma variável, mock repugnation, que vai receber, mock repugnation, e agora o que a gente tem que fazer, vou ter que implementar todos aqueles metas lá na interface, não vai ter como, então, temos o total, próximo, é o last page, first page, é first page mesmo, first page, to and from, todos aqui retornam inteiros, só isso aqui que retorna re, e agora sim, nosso mock está completinho.

**[06:18]** Perfeito, passou com sucesso.

---

← [Implementar o usecase de listagem de categorias](../m04-camada-de-aplicacao-categorias/f338-m04-a14-implementar-o-usecase-de-listagem-de-categorias.md) · [Finalizando os testes do usecase de listagem de categorias](../m04-camada-de-aplicacao-categorias/f338-m04-a16-finalizando-os-testes-do-usecase-de-listagem-de.md) →
