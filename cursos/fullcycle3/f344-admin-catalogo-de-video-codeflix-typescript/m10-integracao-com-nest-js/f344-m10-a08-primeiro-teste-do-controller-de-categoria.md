---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Integração com Nest.js"
aula: 8
titulo: "Primeiro teste do controller de Categoria"
duracao: "10:45"
status: transcrita
conteudo_id: 11619
video_id: "e1024175-e7bc-4830-b806-4fb3ea70664d"
temas: []
---

# Primeiro teste do controller de Categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Integração com Nest.js](f344-m10-integracao-com-nest-js.md)

← [Integração do Nest.js com Sequelize](../m10-integracao-com-nest-js/f344-m10-a07-integracao-do-nest-js-com-sequelize.md) · [Criando módulo para banco de dados](../m10-integracao-com-nest-js/f344-m10-a09-criando-modulo-para-banco-de-dados.md) →

## Transcrição

**[00:00]** Salve, Daz, beleza? Continuando a nossa saga aqui no nosso CodeFlix, assistindo o catálogo. Agora, nós vamos fazer ali um teste no Categories Controller e entender um pouco mais sobre como que a gente testa dentro do ambiente do Nest e ver se a nossa primeira integração ali com o repositório desse collage de categoria está funcionando e entender algumas malícias sobre como que a gente vai organizar os módulos aqui no nosso projeto. Então, vamos lá. Quando a gente fez aquele de resource, foi gerado também um teste para o nosso controller. Então, está aqui um teste já. O Nest já trabalha, por padrão, com o Jest. Então, já é um teste que a gente não tem que mexer nada. E aí, normalmente, ele vai tender a criar ali a variável do que você está testando.

**[00:52]** E aí, no beforeEach, ele vai gerar a instância do módulo. Então, aqui a gente tem... É complicado definir, às vezes, as coisas dentro de uma pirâmide de testes, porque um teste de unidade do controller seria a gente instanciar esse controller diretamente, controlando aqui totalmente a dependência. Depois, a gente poderia usar os métodos. Mas a gente consegue usar esse testing módulo aqui do Nest e controlar as dependências que vão para lá também. Então, a gente pode, às vezes, estar criando um teste com esse cara que é um teste integrado ou um teste de unidade, porque a gente está fazendo um controle no que está ao redor desse cara.

**[01:46]** Então, no beforeEach, nós temos esse teste aqui que é uma instância do Nest. Faz esse createTestingModule. E aqui a gente está criando um módulo para testes. E aí, nós podemos passar aqui outros módulos que são necessários. O controlador, especificamente. E os serviços envolvidos aqui nesse controlador. Às vezes, esse serviço está dependente de outros serviços. Então, a gente monta esse arco aqui. Então, eu posso criar... A gente consegue fazer aqui a criação de mocs desses serviços ou passar esses serviços de forma real. Então, vamos tentar ver aqui como que esse controller está sendo criado. Esse TestingModule vai gerar a instância do módulo.

**[02:33]** A gente faz o compile para que ele habilite o módulo já com todos os serviços. E aqui nesse módulo, eu posso fazer um get para poder pegar todos os serviços bem como outras coisas também. Então, se eu passar aqui um serviço XPTO, eu consigo capturar. Esse teste aqui é bem comum e ele pode parecer um pouco bobo. Ah, espera aí. Estou definindo se a variável está... Não é undefined? Por quê? Não, é que eu estou pegando o controller. Às vezes, você pode montar o seu módulo aqui e ter algum problema que o Nest não conseguiu carregar corretamente as dependências. Aí, você passa aqui o controller, mas ele não conseguiu gerar a instância dele corretamente para algum problema de dependência.

**[03:20]** E aí, ele retorna nu. Então, esse teste aqui é muito importante. Parece bobo, mas é muito importante mesmo. Logo aqui, se está retornando nu, a gente já sabe que tem alguma coisa nas dependências. Vamos fazer aqui um console.log in controller. E aí, a gente pode fazer aqui o testwatch. Agora é bom que a gente digita menos código. Então, nós temos aqui já o primeiro erro do categoryService que a gente não tem mais. Então, tira isso aqui. Beleza. Vamos recarregar. Aí, ele já vai dar um erro categórico em relação ao controller porque ele está falando o seguinte.

**[04:09]** Olha, o Nest não conseguiu resolver as dependências do categoryController. Você precisa passar um argumento ali, que é o categoryColliderRepository, que é essa interrogação aqui, que é o argumento zero. E aí, ele vai dando aqui algumas dicas do que você precisa verificar para poder avaliar, de fato, por que essa dependência está faltando. Esse módulo que a gente está criando, que é o módulo de teste, ele chama de RootTestModule, que é como se fosse o app, mas a gente está criando um módulo zeradinho aqui para poder fazer o nosso teste. Aí, ele está falando que o categoryColliderRepository tem que ser um provedor, ele é parte desse módulo root, ou senão ele está sendo exportado em um módulo separado, porque se ele estiver registrado em um módulo separado, tem que ter um export, que não é o export do JavaScript, é o export que fica lá dentro do decoratorMod, enfim.

**[05:12]** Então, ele dá essas dicas aqui e a gente montou esse módulo de forma incorreta. Então, vamos pensar o seguinte. Aqui no nosso módulo, nós temos esse código aqui do categoryColliderRepository, eu tenho que passar ele para cá, de um providers. Então, eu tenho que importar a classe do repositório, o módulo e o getToken. Mas só isso aqui não vai ser suficiente, porque ele não vai conseguir pegar esse serviço do nosso próprio módulo do SQLite, porque ele não existe, porque a gente não registrou o SQLite módulo.

**[05:58]** Então, vou precisar pegar essa partezinha daqui e jogar para cá. Então, importo. Aqui o SQLiteMod, a gente já era, a gente está no banco de dados, tem aqui o categoryModel e eu tenho que fazer um SQLiteMod for feature passando o módulo. Então, nesse caso, o que a gente está tornando, o nosso teste é, a princípio, eu posso ter um teste de unidade para o meu controller, mas ele vai ser um teste de integração, que já está envolvendo o banco de dados e outras partes aqui. A gente conseguiria criar mocks e passar para esse serviço aqui, por exemplo.

**[06:45]** E eu não precisaria fazer o bootstrap aqui do SQLite, eu poderia criar uma instância fake aqui com o get e aí eu conseguiria brincar ali embaixo. Agora, eu acho que eu esqueci de algum fechamento aqui, porque ele está cheiando comigo. A conta da extensãozinha aqui do VSCode. Beleza, vamos atualizar aqui. E agora, já deu certo? Vamos avaliar se a gente tem o categoriesController. Então, agora sim, ele tem a instância certinha. Nesse caso, que a gente está passando a referência errada, ele lançou um erro, ele não chega nem no it.

**[07:31]** Ele deu um erro aqui no próprio before it, quando a gente tentou pegar o controller, aí ele tentou construir e não conseguiu. Então, a gente pode ter um erro aqui também, mas às vezes, como eu falei, pode ter uma cilada que tem alguma questão envolvida aqui, dependência circular, escopos do serviço que você está colocando, porque a gente vai falar disso depois, tem o escopo totalmente compartilhado, tem o transient, tem o request. Então, aqui eu posso poder ter um nu e os meus testes não funcionariam. Então, na verdade, é melhor dar erro do que ter um nu aqui. Então, daqui para frente, eu posso pegar esse controller. Agora, ele foi totalmente gerado ali pelo módulo do Nest.

**[08:18]** Eu posso fazer um create, um findAll, um findOne e etc. Consigo brincar passando os parâmetros aqui. Então, a gente conseguiria fazer esse teste de integração. Mas o que eu quero puxar a atenção de vocês aqui nessa aula é justamente para essa configuração aqui. Olha só o que a gente está fazendo, pessoal. Nós estamos puxando esses dois módulos aqui, aí fazendo essa configuração de provider. Imagina quando daqui a pouco a gente tiver casos de uso e outras coisas também, porque o nosso controller vai ter ali quatro casos de uso. São cinco casos de uso, porque são dois de consulta.

**[09:05]** São cinco casos de uso, mais o repositório. Imagina que eu tenha um teste de unidade e um teste de integração. E aí, esse createTestingMod vai ficando enorme, vai ficando repetitivo, mesmo que a gente trabalhe aqui com variáveis de ambiente, tem como a gente configurar isso no Nest. Dispersar essa configuração dessa forma aqui, ela vai ficando em cada arquivo. Daqui a pouco vem castMembers, vem gênero. E aí, se você precisa fazer uma mudança, você tem tantas pecinhas para poder montar o seu Lego, elas são tão segregadas que vai ficar difícil a manutenção desses testes. É isso que eu quero alertar a vocês. Então, quando a gente começa a ter esse tipo de cenário aqui, já é um indicativo, já é um cold email, já é um cheirinho ruim em que a gente tem que ter um módulo separado para poder fazer esse tipo de configuração aqui.

**[10:06]** Então, o que eu quero alertar a vocês é quando você começa a ter um before each. Fora, às vezes, que você tem que fazer um smox e aí pode ficar um pouquinho maior aqui. Mas quando você vê que esse teste em mod está ficando grande, é um indicativo que talvez você teria que criar um módulo separado para poder distrair algumas coisas. Isso vai ter sérias consequências para a sua aplicação. Então, começando aqui com essa questão de banco de dados, nós vamos criar um módulo separado para poder organizar essa questão aqui do SQLite, pessoal. Então, vamos continuar na nossa saga. Na próxima aula, a gente vai fazer isso. É isso aí e até a próxima.

---

← [Integração do Nest.js com Sequelize](../m10-integracao-com-nest-js/f344-m10-a07-integracao-do-nest-js-com-sequelize.md) · [Criando módulo para banco de dados](../m10-integracao-com-nest-js/f344-m10-a09-criando-modulo-para-banco-de-dados.md) →
