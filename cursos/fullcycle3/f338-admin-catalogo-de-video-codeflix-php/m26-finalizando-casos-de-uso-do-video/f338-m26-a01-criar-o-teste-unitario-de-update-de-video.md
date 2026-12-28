---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Finalizando casos de uso do video"
aula: 1
titulo: "Criar o teste unitário de update de vídeo"
duracao: "04:05"
status: transcrita
conteudo_id: 8730
video_id: "362ac984-0b92-4431-a8ad-dc423346b325"
temas: []
---

# Criar o teste unitário de update de vídeo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Finalizando casos de uso do video](f338-m26-finalizando-casos-de-uso-do-video.md)

← [Usar o base unit test de video](../m25-refactor-tests/f338-m25-a14-usar-o-base-unit-test-de-video.md) · [Criar o caso de uso para atualizar um vídeo](../m26-finalizando-casos-de-uso-do-video/f338-m26-a02-criar-o-caso-de-uso-para-atualizar-um-video.md) →

## Transcrição

**[00:00]** Continuando agora o nosso processo de desenvolvimento do microcatálogo de vídeos, o que a gente pode fazer? Primeiramente vamos fazer o teste. No teste a gente vai pegar vários bugzinhos e depois então criar o nosso use case de update de vídeo. Lembrando que eu estou considerando nesse caso aqui que as ações serão as mesmas, ou seja, eu vou alterar a estrutura do nosso vídeo, ou seja, a identidade de vídeo e também eu estou considerando que eu vou trabalhar com todos os recursos, por exemplo, o upload de vídeos, despachar eventos, então estou considerando tudo isso. Então seguindo essa linha, o que a gente pode fazer, o que é importante fazer aqui nesse caso? Nós já criamos nossa base, obviamente vai pegar alguns bugzinhos ainda nela, que é esse cara aqui, que é o nosso teste unitário, use case, vídeo e nós temos aqui o nosso base vídeo centralizado e temos o nosso create vídeo.

**[00:52]** Ok, nós temos isso, então o que a gente pode fazer? Eu vou pegar o nosso create, que está bem enxuto, veja, está bem enxuto, e já vou então criar o nosso de update, para definir como vai ficar a estrutura, vou dar um CTRL SHIFT S, vou ver esse cara como de update vídeo use case unit test, vamos trocar o create por update e vamos trabalhar nele aqui. Então aqui eu coloco o update, vamos utilizar o rating, o que mais aqui? Vamos utilizar um, como a gente está fazendo o teste primeiro, um update, use case chamado update video use case, a gente não tem esse cara ainda, e aqui no nosso método que retorna qual que é o nosso use case, eu atualizo aqui, e o método que vai chamar o repositório para fazer o SPIES depois, é o método update, beleza.

**[01:49]** O meu GTO agora, ele vai ficar dentro de update, um update dentro de GTO, com o nome de update, eu simplesmente vou usar um replace, mas eu quero mostrar bem passo a passo, para não passar nada batido, então o nosso create de entrada, agora que a gente foi utilizar o nosso update output vídeo, beleza, depois aqui a gente tem que fazer um teste para ver se não passou nada batido, a action já está ok, use case já atualizou, e o nosso mock do input, ele já está com a dinâmica bem interessante, a única coisa que eu vou mudar aqui, é que no nosso GTO de entrada, eu preciso do ID, obrigatoriamente eu vou precisar do ID, porque eu preciso saber qual ID de qual entidade, ou seja, de qual vídeo eu vou estar editando, é uma informação extremamente importante, para identificar a nossa entidade no nosso sistema, então logo, o primeiro valor que eu vou ter lá no nosso GTO, que ainda não existe, vai ser o nosso ID, então eu vou pegar o nosso ID, que é o nosso objeto de valor, vou gerar um ID só para ter alguma coisa, pronto, já tem um ID válido, onde a gente está mockando ele aqui, ou seja, estou passando ele de forma simulada, beleza, então perceba que nossos GTOs são semelhantes, especialmente o de saída, o de saída vai ser a mesma coisa, então está ok, se eu rodar, obviamente vai falhar, a gente tem que falhar mesmo, tem uma série de erros aqui, porque obviamente não existe essas classes aqui, ou seja, não tem o nosso use case, a gente não tem o nosso GTO de entrada, nem o GTO de saída, o teste, ele está, abre aspas, pronto, mas ainda faltam

**[03:33]** algumas coisinhas no nosso teste, como, por exemplo, os spies, no nosso update, por exemplo, o nosso repositório, ainda não tem o método findById, a gente vai precisar dele, vai gerar um erro em algum momento, mas assim, no geral, o que a gente precisa ter para o nosso teste de update é isso, veja que ficou bem simples, e o que vai mudar é uma coisinha ou outra, que no caso são os parâmetros que eu vou passar aqui para o nosso createUseCase, que vai mudar de um para o outro, mas no geral é isso, é exatamente isso que a gente precisa, então é isso aí, e bora para a nossa próxima aula.

---

← [Usar o base unit test de video](../m25-refactor-tests/f338-m25-a14-usar-o-base-unit-test-de-video.md) · [Criar o caso de uso para atualizar um vídeo](../m26-finalizando-casos-de-uso-do-video/f338-m26-a02-criar-o-caso-de-uso-para-atualizar-um-video.md) →
