---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Use cases vídeo"
aula: 9
titulo: "Corrigir mocks das interfaces"
duracao: "09:10"
status: transcrita
conteudo_id: 8538
video_id: "122cb5ca-fb43-4bb7-b198-09c9c629a0eb"
temas: []
---

# Corrigir mocks das interfaces

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Use cases vídeo](f338-m23-use-cases-video.md)

← [Definindo o processo de armazenamento de mídia do vídeo no caso de uso](../m23-use-cases-video/f338-m23-a08-definindo-o-processo-de-armazenamento-de-midia-do.md) · [Mudar as interfaces dos repositórios de genres e castmenbers](../m23-use-cases-video/f338-m23-a10-mudar-as-interfaces-dos-repositorios-de-genres-e.md) →

## Transcrição

**[00:00]** Continuando aqui, agora o que a gente vai fazer? A gente vai corrigir alguns errinhos que tem em nossos testes, mas antes disso quero te parabenizar, porque sinceramente, começar um curso, qualquer um começa, se você chegou esse curso até esse ponto aqui, realmente fazendo as aulas, isso eu garanto que é pra poucos, porque como é um curso longo, é um curso que tem muito conteúdo, é bem difícil chegar nesse nível aqui, pra mim que faço é difícil fazer, mas pra quem acompanha é muito mais difícil, eu falo isso por experiência própria. Então, fio aqui os meus parabéns pra você, você é realmente uma pessoa bem diferenciada, continue aí que a tua jornada vai ser brilhante. Então, feio dessa condolência, então vamos continuar aqui no nosso projeto. A gente vai dar os testes aqui agora, como a gente fez mais algumas implementações aqui no nosso Create Videos Case, ainda falta muita coisinha pra fazer ele ainda, faltam alguns patterns que a gente vai aplicar aqui, só que se a gente for nos testes aqui, esses testes, com o ctrl alt L aqui, pra rodar todos os testes, veja que tá falhando aqui um teste, que é justamente a questão dos nossos mockers, já que veja que é justamente o rollback que tá faltando, que a gente implementou ele, tem o nosso rollback, tem o commit, então a gente que implementou os mocks, como eu implementei diretamente o mock da interface, logo a gente não tem ainda esses métodos pra definir, se a gente tivesse criado o mock da class em si, que é justamente a class transaction, etc, teria dado tudo certo, porque ela já tem justamente esses métodos, então vamos começar aqui pelo nosso repositor, então se conferir aqui, primeiro, o repositor, a gente tá utilizando o método insert, então já faltou esse método insert nele, eu faço agora um mock de mock, repositor, e agora

**[01:55]** que a gente define os métodos, no class save, esse método insert, e ele vai retornar, no return, nossa entidade, pra ver se eu tenho um mock da entidade, não tenho, eu vou criar aqui um mock da entity, vamos criar o nosso mock da entity, e o que a nossa entidade vai ter, aí eu já posso pegar justamente a class da entidade, só que eu não vou pegar essa entidade ali, eu posso até cortar ela, mas eu quero o vídeo, melhor não era pra print, beleza, ela vai ter um método lá, mas por enquanto eu não preciso, por enquanto eu vou simplesmente retornar aqui nossa entidade direta, aqui no construtor, eu passo quais são os parâmetros que a nossa entidade precisa, ou seja, o título, as informações aqui são obrigatórias, eu passo aqui, vou dar um CTRL D, removo tudo isso, e agora que a gente passa os valores, na realidade eu não preciso passar o parâmetro, eu só passo os valores em si,

**[03:50]** eu posso editar aqui tudo isso, vou deixar aqui o título, você já sabe aqui o título, e o rating, eu tenho que pegar a nossa rating, e aqui eu pego qualquer valor, perfeito, pronto, agora a nossa entidade aqui está prontinha, e aqui o método insert do repositório, esse aqui, ele retorna justamente essa entidade, então diz MockPrint, e perfeito, o próximo agora que a gente tem que trabalhar aqui é justamente esse Transaction, ele tem o método aqui, vamos caracterizar o nosso MockTransaction, e ele tem dois métodos, um insert, um insert

**[05:34]** e um commit, que não vai retornar nada, só um commit, e ele tem o rollback, o que mais aqui, esse FileStorage, aqui é o que a gente utilizou do FileStorage por hora, onde a gente fez o upload, aqui está o metastore, ele tem o metelit também, etc, mas por hora eu vou criar aqui apenas o metastore, perfeito, o metastore, que vai cadastrar um arquivo, e ele vai retornar, deixa eu pegar aqui o endReturn, ele retorna justamente o path onde a gente armazenou, por enquanto, como a gente está fazendo o mock, eu faço aqui path barra file.png, por exemplo, ótimo, ok, o nosso EventManager, deixa eu ver se eu já comparei ele aqui, bem, então eu tenho que criar o MatSpec dele, vamos clicar no MatSpec,

**[07:23]** aqui ele vai ver o nosso mock do EventManager, aqui ele vai ver justamente o método de MatSpec, perfeito, e foi isso, agora roda os testes de novo, ainda está falhando, vamos ver por que, por que, por que, aqui está a declaração do nosso interface, do nosso EventManager interface, certo, e vamos lá na linha 8630, vamos ver os dois erros, aqui na linha 86 aqui, deixa eu ver se é fácil, aí ele vai chamar o objeto, aqui, roda de novo, e passou, é isso aí, a gente corrigiu então os nossos testes, agora a gente pode

**[09:06]** progredir para a próxima etapa do nosso projeto.

---

← [Definindo o processo de armazenamento de mídia do vídeo no caso de uso](../m23-use-cases-video/f338-m23-a08-definindo-o-processo-de-armazenamento-de-midia-do.md) · [Mudar as interfaces dos repositórios de genres e castmenbers](../m23-use-cases-video/f338-m23-a10-mudar-as-interfaces-dos-repositorios-de-genres-e.md) →
