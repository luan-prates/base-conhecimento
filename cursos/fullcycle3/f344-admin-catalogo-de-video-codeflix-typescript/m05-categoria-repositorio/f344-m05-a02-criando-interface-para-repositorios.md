---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Repositório"
aula: 2
titulo: "Criando interface para repositórios"
duracao: "07:08"
status: transcrita
conteudo_id: 11499
video_id: "2cb67bd7-4f69-4bf6-9293-ca2fbbee8455"
temas: []
---

# Criando interface para repositórios

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Repositório](f344-m05-categoria-repositorio.md)

← [Introdução aos repositórios](../m05-categoria-repositorio/f344-m05-a01-introducao-aos-repositorios.md) · [Criando abstração para repositórios em memória](../m05-categoria-repositorio/f344-m05-a03-criando-abstracao-para-repositorios-em-memoria.md) →

## Transcrição

**[00:00]** Salve, Devs. Beleza? Continuando essa saga aqui do nosso CodeSix, nosso diminuindo catálogo, na última aula nós estávamos conversando sobre o que são os repositórios, sobre a utilidade deles, sobre o que não fazer. A gente não coloca regra de negócio em repositórios, somente em armazenamento. E também nós falamos sobre que seria interessante criar uma abstração, um contrato para os repositórios de todas as nossas entidades. Que aí todo mundo utiliza esse mesmo contrato e fica mais padronizado para poder trabalhar. Então, vamos criar esse contrato aqui no nosso código. Aqui no shared também, tudo vai indo aqui dentro de domain, nós vamos colocar aqui um repository, como uma pasta, e aqui nós vamos colocar algumas coisas.

**[00:45]** A primeira delas vai ser o repository interface. Então, nós vamos ter aqui uma interface, que vai ser o irepository, eu estou trabalhando com interface utilizando essa anotação aqui. Então, aqui nós vamos colocando todos os métodos necessários. Eu preciso inserir no banco de dados, então, eu vou ter um insert que eu passo essa entidade. A gente não sabe ainda o que é. Eu quero fazer o update, então, eu tenho o update da minha entidade, eu tenho que fazer a exclusão. Aqui no caso da exclusão, a gente não precisa passar a entidade, eu posso passar apenas o ID dela, eu vou passar a Entity ID assim. Essas aqui seriam as operações de escrita no meu storage, mas eu posso colocar também as operações de leitura.

**[01:40]** Então, eu tenho o findByID, porque está óbvio que eu vou passar o meu Entity ID, e poderia ter um findOut também. Tá. Mas a gente precisa já pensar aqui em um formato para poder trabalhar, porque senão a gente vai começar a fazer coisas em cada um dos repositórios. Quando eu vou inserir essa entidade, eu preciso retornar alguma coisa? A gente está muito acostumado a utilizar repositórios de ORM, que você insere e ele retorna. A nossa entidade aqui já vai estar prontinha, totalmente preparada. Eu vou só persistir, então, não retorno nada. E, obviamente, isso aqui vai ser uma promessa que não retorna nada, porque, no final das contas, quando eu acessar o storage, vai ser leitura, ou melhor, vai ser escrita em disco, então, a gente tem que usar promessa.

**[02:31]** Beleza. Quando a gente fizer o update, eu preciso também, porque o update também a nossa entidade está pronta. Não, eu não preciso, então, void. Quando eu fizer a minha exclusão, também eu não preciso retornar nada. Mas e se eu não conseguir excluir? Lanço um erro. Isso aqui já, de eu não ter que retornar nada, que já me ajuda bastante a fazer os métodos em qualquer tipo de repositório que eu esteja. Na hora que eu quero consultar um só, fácil, eu vou retornar alguma coisa que eu não sei. E, na hora que eu vou consultar muito, eu vou retornar alguma coisa que eu não sei. Vocês estão vendo que é uma necessidade dessa abstração de conhecer, pelo menos, um tipo? A gente não sabe qual.

**[03:17]** Aí, seria interessante utilizar generics. Eu posso, então, colocar aqui e falar assim, eu vou ter uma entidade que vai ser... Ela precisa ser do tipo Ent, por isso que a marcação é legal. Então, na hora que eu vou inserir uma entidade, precisa ser uma entidade. Na hora que eu vou atualizar uma entidade, precisa ser uma entidade. Na hora que eu vou excluir, precisa ser uma entidade também. Pronto. Na hora que eu vou retornar aqui uma entidade, então, eu coloco o E, e aqui um E array. Pronto. Isso aqui já melhorou bastante. E no caso aqui de um Ent ID? A gente sabe que... Ou melhor, a gente espera que toda a entidade que tem ali o ID vai ser um objeto de valor, então, a gente pode colocar aqui um Ent ID dependendo de um objeto de valor.

**[04:11]** Eu posso falar aqui que o meu find by ID vai ter que ser um objeto de valor. E aí, se eu precisar de outros métodos também, beleza. A gente vai usando esses dois generics aqui. Na verdade, aqui é Ent ID, não é Value Object. Pronto. Então, eu tenho dois generics. Toda vez que alguém for usar esse contrato, vai ter que especificar. Então, no caso da categoria, vai colocar lá Category aqui e o UID como o nosso objeto. Mas vamos criar mais algumas coisas também. Às vezes, a gente precisa fazer uma inserção em loco. Eu quero inserir vários, então, eu posso passar várias entidades. Também não retorno nada. Lá na frente, a gente vai precisar de um método para saber qual é o nome da entidade.

**[05:05]** Isso aqui vai ser interessante. Então, vou forçar com que todo mundo implemente um Get Entity. No final das contas, ele vai ser um new que recebe qualquer argumento. Eu estou colocando um construtor genérico que devolve uma entidade. Devolve o E. Então, na hora que a gente implementar... Vamos implementar a categoria. Acho que a gente colocou já tudo o que precisa. Vamos pegar aqui, então, um CategoryRepository.pass. A gente vai ter a nossa interface de CategoryRepository. Vamos colocar aqui um i na frente.

**[05:55]** Então, ele vai estender da outra interface. Aqui eu tenho o meu iRepository. Importo aqui a categoria e aqui o ID nosso é o UUID. Tá. Beleza. Então, no momento que eu fizer lá um Get Entity, para ficar mais claro aqui, a gente vai retornar isso aqui. Eu não vou fazer aqui porque é a interface, é apenas a delimitação. Então, aqui também, se eu quiser criar outros métodos XPTO da vida e tudo mais, que é uma necessidade específica da nossa interface, uma necessidade específica daquela entidade ali, ok. Lembrando que a gente sempre cria repositórios para agregados. Eu não quero entrar nesse conceito ainda de agregados, apesar de você já ter visto lá para trás no curso.

**[06:43]** Daqui a pouco a gente fala mais sobre agregados quando a gente chegar ali na parte do gênero. Tá. Então, aqui está o meu contrato. Isso aqui vai ser agora parametrizado para todas as outras entidades, fica bem melhor para a gente poder trabalhar. Maravilha. Então, pessoal, vamos seguindo aqui a nossa saga. É isso aí e até a próxima.

---

← [Introdução aos repositórios](../m05-categoria-repositorio/f344-m05-a01-introducao-aos-repositorios.md) · [Criando abstração para repositórios em memória](../m05-categoria-repositorio/f344-m05-a03-criando-abstracao-para-repositorios-em-memoria.md) →
