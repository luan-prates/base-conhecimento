---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Entidade"
aula: 12
titulo: "Sobre validação de entidades"
duracao: "09:30"
status: transcrita
conteudo_id: 11486
video_id: "a757543a-ad9a-483f-8a2c-f7e323a5cdb2"
temas: []
---

# Sobre validação de entidades

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Entidade](f344-m04-categoria-entidade.md)

← [Adicionando uuid na entidade Categoria](../m04-categoria-entidade/f344-m04-a11-adicionando-uuid-na-entidade-categoria.md) · [Criando classe de validação para categoria](../m04-categoria-entidade/f344-m04-a13-criando-classe-de-validacao-para-categoria.md) →

## Transcrição

**[00:00]** Salve, Zé. Beleza? Continuando essa saga aqui no nosso CodeFlix, nosso admin do catálogo, vamos falar agora sobre validação de entidades. É muito importante que, condensando essa modelagem rica, a gente vai ter ali as nossas regras de negócio, os dados, os comandos, os métodos que estão fazendo as alterações nas informações, eles estejam garantindo a consistência daquelas operações. Então, algo que a gente deve ter com o Domain Dream Design em uma modelagem rica é garantir que essa entidade esteja em um estado válido. Às vezes, ela pode estar em um estado inválido, porque alguma informação que foi processada ou que foi passada para ela fez com que as informações não estejam condizentes com a regra de negócio que tem que ser executada.

**[00:52]** Nesse caso aqui da categoria, e muitas vezes em algumas entidades que a gente tem, não tem muitas regras de negócio, como cálculo de salário e coisas desse tipo. A gente vai acabar tendo mais algumas verificações mais básicas. Eu quero verificar ali se há uma string, se não está nulo e etc. Então, o que eu quero dizer é que tem vários tipos de validações em entidades, e também existem várias abordagens de como a gente vai lidar com essas validações. Então, nessa aula, eu quero conversar sobre isso com vocês. Vamos pegar aqui o caso do próprio JavaScript, que é uma linguagem de tipagem dinâmica, ou seja, se eu tenho uma variável aqui definida com o valor a, se depois eu quiser fazer um true aqui, não com const, mas com let, eu consigo.

**[01:53]** E depois eu consigo mudar esse valor aqui para outro valor. Apesar do TypeScript começar a chiar, porque ele tem aqui a inferência de tipo, ele vai falar que var1 é string, mas eu consigo fazer essa mudança. Se eu forçar aqui, eu consigo. Então, é muito perigoso que a gente não faça essas validações primordiais. A gente tem que... Nome obrigatório, eu tenho que garantir que, de fato, o nome foi passado antes de conseguir fazer outras operações, até mesmo salvar isso no banco de dados. Então, esse tipo de verificação, a gente vai ver se é string, se é número, se não é nu. Isso aqui a gente chama de syntax validation. Inclusive, tem muitas pessoas que, na hora do DDD, preferem não fazer essas validações dentro da própria entidade, preferem fazer em uma camada mais exterior, ou deixar ali até mesmo para dentro do repositório.

**[02:55]** Eu quero apenas alertar essas formas de validar que não estão erradas, apenas são visões diferentes. Tem outra coisa também que pode-se fazer, justamente quando eu recebo aqui um valor, a gente tem aqui alguma classe de validação, e aí eu quero fazer uma validação aqui no nome, eu quero verificar se ele não é nu, se ele tem no máximo de 255 caracteres, então, tem uma classe que eu vou colocar aqui dentro, eu não vou usar ela propriamente aqui no curso, mas ela vai ficar como referência. Aqui dentro de Domain, eu vou criar uma pasta validators, eu vou colocar aqui um validator rules.ts, que é essa classe aqui, ela vai ser uma classe que vai utilizar o design pattern fluente, que a gente consegue fazer na seguinte situação.

**[03:54]** Então, eu faço assim, ela tem um método aqui para colocar o valor. Eu passo o valor e passo o nome da propriedade, então, vai ser validator rules, aí eu inicio com values, passo qual é o valor que eu estou querendo verificar, e aí eu quero que ele seja requerido, ele precisa ser uma string e precisa ser uma x-length. Isso aqui se torna bem simples de ler, quando você olha para isso aqui, você sabe de fato quais as intenções. E aí você vai fazendo isso para outras informações que você tenha. Isso aqui é muito legal para poder fazer essas validações mais simples, que é essas validações ali do formato do dado.

**[04:44]** Mas a gente acaba tendo, às vezes, algum processamento aqui, que a gente vai, ah, eu quero verificar se o salário é maior que zero, e se tal coisa. E aí você geraria aqui um erro se isso não estivesse válido. Esse validator rules aqui, ele vai acabar estourando um erro a cada tipo de validação. Então, sempre quando chegou ali numa linha que está inválido, ele nem vai testar o resto. É uma forma de lidar com isso. Tem outras abordagens, isso é uma discussão muito calorosa na comunidade de modelagem rica, domínio do design, que é se você, no momento de executar um comando, uma operação, você já deve garantir o estado válido da entidade, ou se você deveria separar isso em outro método.

**[05:47]** Essa aqui, todas essas formas que a gente está discutindo aqui, é sempre você viu que tem um erro e estoura. Mas tem outras pessoas que preferem criar um isValid. Ah, eu executo uma série de operações ali, vamos supor, eu tenho categoria.changeName, categoria.changeDescription, isso aqui não vai validar nada. Depois que eu faço um isValid em pessoas que gostam de trabalhar dessa forma, fazendo a validação depois, aqui se eu me retornaria ou apenas um validate também, me retornaria o conjunto de erros ou nada se não estivesse inválido.

**[06:34]** Depois que eu faria alguma coisa. Então, essa validação é posterior. Tem gente que é contra, justamente falando, mas aí eu vou criar uma entidade no estado inválido. Isso aqui, na verdade, a minha visão sobre isso é uma abordagem diferente que não está errada. A questão é que você tem que saber as consequências. Quando você está separando, você tem um risco de estar operacionalizando uma entidade que está inválida. Então, você sempre vai ter que fazer um isValid ali para ver se ela está válida ou não. Existe outra abordagem que é a Notification Pattern que o Wesley mostrou ela no Domain Dream Design, na parte prática, mostrando o Clean Architecture. Não estou lembrado, mas mostrando o Clean Architecture no Domain Dream Design, que a cada validação que a gente vai fazendo aqui, eu tenho um container chamado de Notification, que a gente vai adicionar ali um erro.

**[07:28]** Aí eu posso adicionar qual campo, enfim. A gente tem um carinha que vai ser nesse container de erros. Na hora que eu estou em uma camada que eu vou lidar com essa entidade, eu verifico lá se eu tenho algo nesse meu Notification que ele já fez a validação, a gente já sabe se está inválido ou não. Então, existem todas essas abordagens para a gente poder fazer o nosso trabalho. Nesse nosso caso aqui, como a gente não tem muitas regras de negócio, regras de negócio mais complexas, são apenas validações mais diretas ali, verificar se a string, verificar se está presente, verificar se a data está ok. A gente vai usar uma classe de validação separada também, que é uma abordagem que eu gosto bastante, porque você até tira essa responsabilidade da entidade de validar.

**[08:24]** Na verdade, o Vernon, o Evans, eles não falam que a entidade necessariamente tem que validar. Ela tem que conseguir se validar. A ideia é que eles estão passando. Mas nada se está falando que você não possa atribuir isso a uma classe externa. E isso fica legal porque a gente tira essas responsabilidades daqui. Então, a gente vai fazer isso e vai facilitar muito o nosso trabalho com a categoria e também com as outras entidades. Então, fica aqui esse Validator Rules, para se alguém quiser utilizar essa abordagem também. Isso aqui é muito parecido, inclusive, com várias libs do próprio JavaScript, que trabalham com validação, como o IAMP, como o Zod, o Joy também, outra lib também bem legal de validação.

**[09:13]** Essa validação fluente é bem legal de fazer, de deixar claro ali as intenções. Maravilha, pessoal. Então, na próxima aula, a gente vai criar essa nossa validação e deixar a nossa categoria no estado Val. Então, vamos seguir na nossa saga. É isso aí. E até a próxima.

---

← [Adicionando uuid na entidade Categoria](../m04-categoria-entidade/f344-m04-a11-adicionando-uuid-na-entidade-categoria.md) · [Criando classe de validação para categoria](../m04-categoria-entidade/f344-m04-a13-criando-classe-de-validacao-para-categoria.md) →
