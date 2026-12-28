---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "API Rest de Categoria"
aula: 1
titulo: "Melhorando registros de providers"
duracao: "07:55"
status: transcrita
conteudo_id: 11723
video_id: "67c6092a-8aa9-469a-a4d8-bb3d8190fd48"
temas: []
---

# Melhorando registros de providers

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [API Rest de Categoria](f344-m11-api-rest-de-categoria.md)

← [Organizando pastas dos modulos do Nest.js](../m10-integracao-com-nest-js/f344-m10-a16-organizando-pastas-dos-modulos-do-nest-js.md) · [Usando providers no controller de Categoria](../m11-api-rest-de-categoria/f344-m11-a02-usando-providers-no-controller-de-categoria.md) →

## Transcrição

**[00:00]** Continuando a nossa saga aqui no CodeFix, ativando o catálogo. Agora que a gente vai começar a criar a API de categorias para a gente poder finalizar essa nossa entidade, nós temos que registrar ali todos os agentes que vão lidar com as operações de categoria no container de serviços do Nest. Nós já temos registrado o repositório, mas a gente tem cinco casos de uso... cinco casos de uso para poder fazer esse registro. Então, nessa aula aqui, nós vamos discutir uma forma bacana de fazer esse registro. Vamos lá. Aqui no VS Code, nós já tínhamos registrado o serviço de repositório. Está aqui. Então, fazendo uma simulação em relação ao caso de uso de criar.

**[00:48]** Então, eu quero prover o caso de uso de criar. Como o caso de uso não tem, a gente já falou disso aqui no curso, como ele não tem o injectable lá, a gente vai ter que fazer uma factory para poder receber o category SQLiteRepository, ou aqui a gente não se importa exatamente qual que seja esse repositório, desde que ele seja do tipo ICategoryRepository. E aqui no inject que a gente vai falar que eu quero passar esse repositório daqui. Então, vai acabar que os nossos serviços é uma repetição, apenas mudando aqui classe ou alguma dependência ou outra para poder fazer essa montagem. E aí costuma acontecer uma coisa nos módulos que esse módulo vai ficando gigante ali, pode ficar complicado para você poder lidar porque daqui a pouco dentro do módulo, às vezes a gente começa o NestJS e acha que os módulos ficam vazios, eu posso ter métodos aqui, posso ter coisas acontecendo dentro desse módulo que eu posso programar.

**[01:55]** Tem outras necessidades também em relação a controllers, a import, enfim. Então, é muita carga. Eu prefiro deixar isso aqui ou numa variável fora, essa configuração toda de providers que a gente pode usar essa variável em outro lugar, ou até mesmo no arquivo. Então, eu gosto de criar esse tipo de arquivo aqui, eu já criei ele, não é difícil de entender. Então, estou separando aqui o que é repositório e o que é caso de uso, o que a gente precisa registrar. Então, tem isso aqui separadinho, mas também se eu quiser pegar o contexto relacionado à categoria, eu uso o categório providers para poder pegar repositórios e use cases.

**[02:42]** Então, nós vamos ter aqui um registro para os repositórios e observe algo interessante que nós estamos registrando o repositório em memória e o SQLite passando a referência de suas classes. No caso do repositório em memória, eu não preciso de factory porque ele não tem dependência nenhuma. Então, eu posso usar o use case. Tem várias maneiras diferentes no Nest da gente conceber um serviço. Já o category SQLite repository que eu estou colocando sempre esse nome aqui porque ele vai ser legal depois quando a gente estiver trabalhando com testes para poder pegar a referência desse serviço, apesar que a gente pode pegar a referência pela própria classe também, se eu quiser fazer lá um app get, passar uma referência da classe também vai funcionar.

**[03:34]** Então, aqui eu recebo, pego o category model que já está todo com a conexão ali bonitinho, a gente está passando ele para a factory que vai gerar o repositório. Então, eu gero mais um serviço porque eu defino qual é o meu repositório default porque daqui a pouco, se eu quiser brincar com a minha aplicação somente em memória, eu só chego aqui e falo, olha, estou criando aqui um novo serviço chamado de category repository que ele vai ser em memória, só mudo aqui. Ao invés de a gente ficar ligando exatamente cada use case, ou com memória ou com o SQLite, eu mudo no lugar, então eu posso criar um, isso aqui é um alias que a gente está fazendo. Sempre nós estamos utilizando o provide que é como nós vamos injetar esse serviço através dos decorators no controller, a gente vai ver isso depois.

**[04:30]** Então, para os use cases, a gente vai ter uma sequência de provide, use factory, inject. É tudo a mesma coisa, mas olha só como que é legal para poder pegar a referência do repositório. Aqui eu não sei qual repositório que é. Aqui, claro, colocando o curso no VS Code, ele vai falar ali quem é o category SQLite repositório justamente por causa que eu estou usando o serviço já existente. Mas eu não preciso ficar com dúvidas, eu evito erros, então a gente está usando essa nomenclatura ou até mesmo utilizando aqui na frente o category provider. Eu prefiro essa nomenclatura toda maiúscula aqui para dar justamente destaque no que a gente quer. Então, não tenho dúvidas mais, o que gera muitos problemas depois.

**[05:17]** Bastante nossos use cases só têm repositório, então eles não se interessam por quem é, sempre a gente recebe um category repositório e está aqui fazendo um import. Como que a gente vai fazer o registro agora no módulo? Olha que legal. Vou chegar aqui, a gente vai... Se eu pegar category providers repositórios, a gente vai ter um objeto. A gente vai ter esse objeto aqui com uma key dentro. Isso aqui não é o modo que o NestJS tem que receber ali os provedores. Se eu deixar dessa forma aqui ou até colocar um rest operator não vai dar certo.

**[06:03]** Então, a gente faz aqui um object .values passando justamente o que a gente quer com o rest operator. Nós estamos pegando apenas os valores. Então, a gente vai pegar... Isso aqui vai ser o valor. Isso aqui também vai ser um valor. Isso aqui vai ser o valor. Estou descartando as keys. Elas vão ser usadas em outros modos quando eu quero pegar a referência ali toda bonitinha. Então, a mesma coisa eu vou fazer para os use cases que o Copilot já sacou aqui a ideia. Então, olha só o tamanhinho que ficou o nosso módulo. Se eu quiser olhar todas as dependências, vou lá para providers.

**[06:54]** Beleza. Aí, com isso aqui registrado, a gente pode até rodar uma prévia de testes para ver se não quebrou nada aqui na nossa aplicação. Vamos dar uma olhadinha. Olha só. Tem uns console logs aqui que eu deveria tirar. Vou tirar esse carinha daqui. Config.service também não. Tem mais um. Aqui. A gente viu aquela questão do repositório. Tem mais um aqui. Para ver se ele está definido. A gente conversou sobre isso também. Então, todos os testes passando. Agora, nós vamos ver como utilizar esses providers aqui no controller porque o nosso objetivo é criar IP address.

**[07:46]** Então, vai ficar tudo concentrado aqui. Então, vamos evoluindo aqui. Vamos evoluindo aqui na nossa próxima mini saga no curso. É isso aí. E até a próxima.

---

← [Organizando pastas dos modulos do Nest.js](../m10-integracao-com-nest-js/f344-m10-a16-organizando-pastas-dos-modulos-do-nest-js.md) · [Usando providers no controller de Categoria](../m11-api-rest-de-categoria/f344-m11-a02-usando-providers-no-controller-de-categoria.md) →
