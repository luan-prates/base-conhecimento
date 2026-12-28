---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Apronfundando em validações"
aula: 2
titulo: "Sobre lançamento de exceções do validar entidades"
duracao: "06:04"
status: transcrita
conteudo_id: 11570
video_id: "727d31ff-d5a9-4d7b-8a9a-7156bcc96904"
temas: []
---

# Sobre lançamento de exceções do validar entidades

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Apronfundando em validações](f344-m09-apronfundando-em-validacoes.md)

← [Sobre validação de sintaxe vs validação de domínio](../m09-apronfundando-em-validacoes/f344-m09-a01-sobre-validacao-de-sintaxe-vs-validacao-de-dominio.md) · [Criando notification pattern](../m09-apronfundando-em-validacoes/f344-m09-a03-criando-notification-pattern.md) →

## Transcrição

**[00:00]** Salve, Daz, beleza? Continuamos a acessar aqui o nosso CodeFlix, nosso admin do catálogo. Nesta aula também nós vamos falar sobre um outro assunto que diverge muito entre as pessoas que trabalham com uma modelagem de domínio, com domínio do InDesign, com Clean Architecture, que é sobre o lançamento de exceções e o assunto também totalmente relacionado à validação. No momento ali também, na nossa aplicação, toda vez que a categoria já é invalidada, nós acabamos lançando uma exceção. E esse é um modelo que a gente pode trabalhar. Mas eu quero fazer uma mudança para a gente poder ter mais flexibilidade. Em questão de domínio, sempre quando eu tenho mais possibilidade de ter flexibilidade, eu prefiro, porque isso vai trazer benefícios para a gente.

**[00:51]** Então, vamos discutir um pouquinho sobre isso. A gente estava falando na aula passada sobre syntax validation e domain validation, que são dois dos objetivos da gente fazer a separação. Mas o nosso modelo aqui de domínio, toda vez que algo não é válido, ele vai lançar ali um Ant Validation Error, que no caso dos casos de uso, de criação e de update especificamente, que a gente trabalha diretamente com a entidade, eu não tenho que ter nenhum tratamento de erro aqui, porque isso iria ficar burocratizando o meu use case, isso deveria ser tratado em camadas exteriores. Então, a gente fica fazendo assim, um try catch aqui para circular isso, para poder fazer alguma coisa, iria fazer um code smell tremendo aqui no meio do nosso código.

**[01:43]** Mas pegando o caso do update em si, que a gente vê aqui uma situação que jogar, cuspir uma exceção diretamente, ela tem uma consequência para o nosso código. Porque a gente tem aqui dois métodos que acabam sendo validados. Depois que a gente fizer a separação do syntax validation, o change description nem vai ter validação especificamente, porque a gente já vai receber aqui uma string, mas vamos idealizar que os dois aqui estejam sendo validados. Nesse cenário aqui de categoria que é muito simples, não tem nenhuma regra de negócio mais apurada dentro desses métodos, a gente poderia muito bem executar esse aqui, executar os outros métodos e consolidar o apanhado de todos os erros para poder devolver o usuário, o cliente aqui da minha aplicação, vai ter ali uma história sobre o problema que aconteceu de forma mais completa.

**[02:53]** Ele não vai precisar, espera aí, deu erro no nome, aí acessou de novo, deu erro na descrição. A gente já retorna o apanhado. No caso da criação, a gente tem esse apanhado todo porque na criação ali já estava lidando tudo. Mas aqui no update é um cenário interessante porque a gente está vendo que eu posso pegar uma entidade e coordenar várias operações nela. Então, a exceção, ela prende a gente, ela correnta porque você vai ser obrigado sempre a lançar a exceção e interromper o processamento. Então, o que eu prefiro fazer é trabalhar com o padrão que a gente já viu lá no módulo de Clean Architecture, o Wesley já mostrou, que é o Notification Pattern. Então, a gente vai usar esse padrão porque aí eu consigo chegar em cada método, ter validações do tipo...

**[03:47]** Ah, eu coloquei o name ali, então... Poderia fazer um if assim, diz o name é igual a qualquer coisa. Então, a gente vai ter aqui uma variável. A gente notifica dos problemas que aconteceram. Vou adicionar aqui um erro para essa variável. Melhor, um erro desse nome que aconteceu. Então, a gente vai adicionando esses erros sem lançar a exceção, permitindo que a camada de aplicação vai chegar no momento lá... Opa, deixa eu pegar a categoria aqui. Category Notification Has Error. Será que eu tenho um erro aqui? Ah, eu tenho um erro.

**[04:33]** Então, aqui eu vou decidir lançar, nesse momento, um new Entity Validation Error. Poderia até usar lá o mesmo. Lançou ele, beleza. Mas aqui eu escolhi, então, você ter essa flexibilidade na camada de aplicação em orquestrar essa regra de negócio, essa beleza que a gente está trabalhando com essa metodologia, é o mais interessante. Não que a entidade está meio que sendo impositiva. Quem tem que orquestrar vai ser a camada de aplicação. Ela que tem que definir quando ela vai decidir lançar um erro aqui. Ah, não, espera aí. Em um determinado Entity ali, se eu fiz aqui o processamento de uma regra de negócio, não teria sentido processar as outras.

**[05:20]** Eu já verifico se tem um erro e eu já lanço um Entity Validation Error. Mas no caso aqui da categoria e também das outras entidades que a gente vai ter, exceto a do vídeo lá, que a do vídeo é mais complexa, não teria muito sentido a gente fazer isso. Então, acho que ficou bem clara essa questão. O Notification Pattern, espero que vocês já tenham visto lá no módulo do Wesley, mas a gente vai acabar vendo aqui também do zero. Para quem não viu lá, não tem problema, mas recomendo que você veja o módulo de Clioark se você não viu. Mas outro desafio também é tornar a nossa camada de aplicação mais dona aqui da orquestração das regras de negócio. Então, pessoal, vamos seguir a nossa saga. É isso aí e até a próxima.

---

← [Sobre validação de sintaxe vs validação de domínio](../m09-apronfundando-em-validacoes/f344-m09-a01-sobre-validacao-de-sintaxe-vs-validacao-de-dominio.md) · [Criando notification pattern](../m09-apronfundando-em-validacoes/f344-m09-a03-criando-notification-pattern.md) →
