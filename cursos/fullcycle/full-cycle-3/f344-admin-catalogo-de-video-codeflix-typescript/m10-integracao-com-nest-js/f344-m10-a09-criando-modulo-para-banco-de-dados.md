---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Integração com Nest.js"
aula: 9
titulo: "Criando módulo para banco de dados"
duracao: "06:53"
status: transcrita
conteudo_id: 11620
video_id: "37af590f-0fc3-40be-9862-dd4b6a1fe93e"
temas: []
---

# Criando módulo para banco de dados

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Integração com Nest.js](f344-m10-integracao-com-nest-js.md)

← [Primeiro teste do controller de Categoria](../m10-integracao-com-nest-js/f344-m10-a08-primeiro-teste-do-controller-de-categoria.md) · [Criando módulo para configuração](../m10-integracao-com-nest-js/f344-m10-a10-criando-modulo-para-configuracao.md) →

## Transcrição

**[00:00]** Saudades, beleza? Continuamos essa saga aqui no nosso Código Secreto, assistindo o catálogo. Agora que a gente já viu ali na última aula a questão de dispersão das configurações dos módulos, a gente tem módulos, mas vai replicando as configurações nos testes, e isso vai tornando cada vez mais difícil criar testes, manter os testes, nós vamos organizar, nós vamos ver aqui muitas dicas de como organizar muito bem as aplicações com o Nest, nós vamos criar um módulo para poder abrigar a nossa configuração de banco de dados. Então, bora lá no nosso VS Code. A gente vai criar aqui com o D, um módulo que eu vou chamar de Database.

**[00:46]** Aqui já está bem taxativo o que a gente vai fazer. Então, aqui em Módulo, nós vamos colocar um Imports, que vai abrigar aquela parte que está lá no AppModule. Então, vou pegar essa partezinha daqui, o DatabaseModule já está ali, vou inverter ele, porque logicamente a gente tem que ter o DatabaseModule carregado para depois carregar o nosso módulo de categoria e outras coisas também, o banco de dados vem primeiro. Então, eu passo para cá, a gente vai ter o forRoot aqui, e aqui vem os módulos. A gente pode até criar uma variávelzinha aqui em cima com os módulos, à medida que isso vai crescendo, a gente só vai mexendo nessa variável, e aqui embaixo vai deixando mais estável.

**[01:38]** Daqui a pouco a gente vai trabalhar com variável de ambiente e tal, a gente não vai se preocupar exatamente com isso nesta aula. Beleza, então aqui nós temos as nossas configurações, e aonde que entraria o forFeature? O forFeature não vai entrar aqui, ele vai sempre ficar dentro do módulo filho, como ele já está aqui. Então, isso aqui não vai mudar. O que vai acontecer agora no nosso teste de controle? Olha como que fica bem mais fácil. Vamos pegar aqui... A verdade é aqui, né, que é o teste. Então, isso aqui tudo vai ser extraído.

**[02:24]** Eu passo aqui o databaseModule. E agora, outra dica importante também é que eu estou fazendo o teste desse controller, eu poderia só passar... Esse colar esse forFeature já seria suficiente para poder montar o arco aqui de dependências para o controller, ou eu poderia passar, se eu quisesse aqui, o CategoriesController... Ou melhor, o CategoriesModule, porque ele montando aqui o módulo inteiro, eu só quero o controller, não tem problema também. É até uma forma da gente ver se o módulo está sendo carregado corretamente.

**[03:10]** Então, agora, eu não preciso desse provider, porque ele está dentro do CategoriesModule, e também não preciso especificar aqui o controller, porque o controller está dentro do próprio CategoriesModule. Então, agora, na hora que a gente for atualizar aqui o nosso teste, a gente tem o mesmo resultado de antes, mas olha o tanto de código. Toda essa lógica, essas regras de como montar o módulo está dentro do próprio módulo. É claro que a gente ainda precisa configurar as variáveis de ambiente, permitir que a gente mude essas configurações, mas vamos pensar que o CategoriesModule aqui não vai mudar. Às vezes, pode ser que você necessite montar um módulo mais manualmente, colocando aqui as dependências em si, mas não é o nosso caso aqui.

**[04:05]** Quanto mais a gente testar, rodar o CategoriesModule, vai ser melhor. Se por acaso a gente precisar fazer um... Ah, eu quero fazer aqui mais agora um teste de unidade. Então, se eu quisesse trabalhar aqui com esse controller sem banco de dados, trabalhar diretamente com o CategoriesModule, seria ruim porque ele já está enfiando um SQLiteModule aqui, Firefeature já está envolvendo o SQLite de qualquer maneira. Então, nesse caso, a gente poderia montar ele de forma manual, da forma que ele estava antes passando os serviços, e aí eu pegaria o CategoriesController.

**[04:55]** Mas nesse caso também, se eu estou querendo criar ele de forma tão manual, não seria melhor a gente fazer um new CategoriesController, passando aqui as dependências, já que a gente está querendo testar dessa forma? Aí é um tipo de escolha, fazendo dessa forma que ele vai gerar o arco com os módulos. Às vezes pode ser interessante porque você quer testar o fluxo de como o Nest vai trabalhar com os módulos, mesmo com os testes de unidade, enfim. Mas o quanto mais a gente for simples passando módulos, a gente vai simplificar aqui os nossos testes.

**[05:41]** Olha para isso, a gente pode chegar aqui em cima, tira isso, tira isso, tira isso. A gente montou o nosso módulo inteiro com apenas duas linhas. Isso aqui obviamente vai ser repetitivo se eu tiver outros testes, mas toda a lógica está para cima do próprio módulo. Então, pessoal, a gente tem essa configuração do DatabaseMod, a gente vai configurar mais coisas ainda. A gente tem que pensar agora em como tornar essa aplicação selectiva, inclusive esse global que eu tinha feito, estava brincando aqui, não tem. Deixa eu até colocar aqui o teste. Depois a gente vai habilitar esse cara. A gente tem que criar uma maneira selectiva aqui de colocar essas opções de qual é o dialeto que a gente quer trabalhar, qual é o host, o login e etc.

**[06:29]** E variável de ambiente é uma das respostas, mas não é suficiente porque trabalhando lá com os 12 fatores que o pessoal do Heroku criou, a parte de configuração não pode necessariamente estar presa à variável de ambiente. A variável de ambiente pode ser um modo que a gente vai colocar essas informações aqui. Então, a gente vai resolvendo isso nas próximas aulas. Vamos seguir na nossa saga. É isso aí e até a próxima.

---

← [Primeiro teste do controller de Categoria](../m10-integracao-com-nest-js/f344-m10-a08-primeiro-teste-do-controller-de-categoria.md) · [Criando módulo para configuração](../m10-integracao-com-nest-js/f344-m10-a10-criando-modulo-para-configuracao.md) →
