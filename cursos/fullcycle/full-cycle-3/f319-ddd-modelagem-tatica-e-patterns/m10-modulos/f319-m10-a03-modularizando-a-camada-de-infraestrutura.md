---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Módulos"
aula: 3
titulo: "Modularizando a camada de infraestrutura"
duracao: "09:04"
status: transcrita
conteudo_id: 7813
video_id: "39ae6871-8314-4421-b6a6-79858b946377"
temas: []
---

# Modularizando a camada de infraestrutura

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Módulos](f319-m10-modulos.md)

← [Modularizando a camada de domínio](../m10-modulos/f319-m10-a02-modularizando-a-camada-de-dominio.md) · [Conceituando Factories](../m11-factories/f319-m11-a01-conceituando-factories.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior, a gente modularizou a nossa camada de domínio. Agora a gente vai fazer a mesma coisa para a camada de infraestrutura. Então perceba galera, se quando eu chego na minha aplicação e quero ver a camada de domínio, então perceba, eu estou separando a minha aplicação em camadas, mas quando eu entro nas camadas, eu consigo ver cada módulo e eu sei, eu consigo encontrar cada coisa aqui para mim, porque faz sentido. A mesma coisa tem que ser a nossa camada de infraestrutura. Nada é obrigatório, galera, quando a gente está trabalhando nesses casos, mas faz muito mais sentido a minha infraestrutura acompanhar a modelagem do meu domínio.

**[00:47]** Então se eu chegar aqui em infraestrutura, o que eu vou fazer? Eu vou criar um módulo de product. Dentro do módulo de product, eu vou criar a parte de repositório. Ou dentro de product, eu vou criar a parte do SQLite, onde eu tenho os módulos específicos do SQLite. Ou, eventualmente, a parte de repositório pode conter tanto a modelagem do SQLite, como ela pode conter essa separação. Por que eu estou dizendo isso? Porque se você olhar a implementação nossa de repositório, ela tem tudo a ver com o SQLite.

**[01:39]** Faz sentido o que eu estou dizendo, né? O tanto que a nossa implementação do nosso repositório, ela está específica para o SQLite. Você concorda comigo? Então, o que pode fazer sentido para mim? Pode fazer sentido de eu chegar aqui no meu repositório, onde eu tenho meu order repository aqui, e essa minha especificação, e aqui dentro de repositório, eu jogar o meu SQLite aqui dentro. Porque eu posso ter o repositório com SQLite, eu posso ter o repositório com o TypeORM, eu posso ter o repositório com SQL puro. Então, o que eu posso fazer? Eu posso pegar aqui o meu repositório e jogar aqui dentro do SQLite.

**[02:28]** Não estaria errado. E dentro de DB, onde eu tenho o módulo do SQLite, eu posso separar o order e o order item, que são esses módulos que eu vou trabalhar aqui especificamente no SQLite. Então, olha só que interessante, galera. Se você olhar agora, o meu módulo product tem repositórios, e a implementação desse repositório está sendo baseada no SQLite. Então, olha só que interessante aqui que a gente está colocando. E se eu entro nessa implementação, eu tenho os módulos do SQLite, e eu tenho a implementação concreta do SQLite que eu vou trabalhar aqui. Da mesma forma que eu posso fazer isso com outros módulos, como customer, onde eu tenho repository, onde eu tenho o SQLite.

**[03:25]** E agora, onde eu vou aqui especificamente, onde eu tenho o customer repository, eu vou chegar aqui e vou jogar esse cara aqui dentro. Vou aqui nos meus módulos do SQLite e vou jogar o customer aqui dentro também. Legal? Então, começa a fazer mais sentido agora para mim. Eu tenho o customer, eu tenho o product. Ah, eu troquei os nomes, né, galera?

**[04:10]** Eu vou chamar isso aqui, esse cara aqui é order, não é product. E agora, por último, eu tenho o customer. Agora sim, galera. Customer, barra repository, barra SQLite. E agora, dentro de repository... Galera, eu acho que eu fiz um rolo aqui com os nossos caras, que eu vou falar aqui para você. Dentro de infraestrutura eu tenho o order, eu tenho o customer, e eu tenho o product, que eu tenho que ter também. Vamos lá. Product, barra repository, barra SQLite.

**[04:55]** Essa parada aqui é muito maluca, né, galera? Então, vamos lá. Vamos organizar a parada aqui agora. Repository, eu tenho o product repository, que vai dentro de product SQLite. Beleza. Essa pasta repository, ela não existe mais. Show. Dentro de DB, eu tenho o product model, que eu vou jogar aqui dentro de SQLite também. E está tudo certo, essa pasta DB não serve mais para mim. Então, o product está fechado. Order. Dentro de order, eu tenho o repositório de order, tudo certinho com os models aqui. E dentro de customer, eu tenho todos os caras aqui também para mim.

**[05:42]** Então, galera, olha só que interessante, tá? Eu tenho a minha representação aqui, na minha infraestrutura, tudo que é referente ao customer. Agora você deve estar questionando, Wesley, vale a pena realmente colocar essa pasta SQLite, se eu só tenho uma implementação? E agora que vem o grande ponto, tá? Depende, não necessariamente. Se você sabe que você vai ter só uma implementação, que vai ser só o SQLite, você pode evitar a complexidade acidental, jogar tudo dentro da pasta repositório e você está feliz. E se um dia você tiver uma nova implementação, aí você joga, cria uma pasta SQLite e faz essa migração.

**[06:36]** Isso aí ajuda bastante. Então, pode ser que isso aí consiga te ajudar nesses aspectos, para evitar a complexidade acidental. Uma outra forma que você pode fazer, obviamente, é você simplesmente nomear os arquivos com o nome da implementação que você está trabalhando. Então, aqui dentro, eu poderia chamar customer.model.sqlite, customer.repository.sqlite. Então, a gente poderia fazer dessa forma, ou criar realmente essa pasta SQLite, para dizer que tudo referente a SQLite está aqui dentro.

**[07:21]** Então, lembre-se, galera, o quanto menos complexo ficar para você a sua aplicação, melhor. Isso aqui, na minha opinião, não vai gerar uma complexidade muito grande, já está separadinho e está bem expressivo o que a gente está colocando. Mas, não seria errado eu jogar tudo isso dentro da pasta repository, e se um dia eu tiver uma implementação diferente do SQLite, eu crio uma pasta SQLite e migro esse cara aqui também. Eu vou deixar dessa forma, mas lembre-se que existem essas opções. O meu VS Code está reclamando, ele estava reclamando, tudo que estava vermelhinho aqui para mim, eu acho que agora está ok. Eu vou rodar os nossos testes aqui, somente para ver se está tudo passando aqui para a gente, só para garantir que a gente não fez nenhuma besteira.

**[08:13]** E agora, a gente vai começar a cair nos pontos. Customer.model.sqlite, aqui no product ele deve estar reclamando. Product.model, onde ele faz a chamada direta do DB ainda aqui. Galera, é o seguinte, eu não vou ficar corrigindo agora aqui esses imports. Eu corrijo aqui depois e comito no repositório já corrigido. Eu acho que a grande sacada mesmo aqui é você entender como que agora a coisa faz muito mais sentido. Eu olho, eu sei tudo o que está acontecendo e faz muita diferença, beleza?

**[09:00]** Um grande abraço para você, tudo de bom e até a próxima.

---

← [Modularizando a camada de domínio](../m10-modulos/f319-m10-a02-modularizando-a-camada-de-dominio.md) · [Conceituando Factories](../m11-factories/f319-m11-a01-conceituando-factories.md) →
