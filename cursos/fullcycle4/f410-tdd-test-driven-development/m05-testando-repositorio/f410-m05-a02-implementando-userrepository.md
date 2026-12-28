---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Testando repositório"
aula: 2
titulo: "Implementando UserRepository"
duracao: "11:41"
status: transcrita
conteudo_id: 15077
video_id: "f99d88d8-d75a-4036-b29e-2e0a84aa4f3a"
temas: []
---

# Implementando UserRepository

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Testando repositório](f410-m05-testando-repositorio.md)

← [Iniciando com repositórios com banco de dados](../m05-testando-repositorio/f410-m05-a01-iniciando-com-repositorios-com-banco-de-dados.md) · [Fazendo teste passar](../m05-testando-repositorio/f410-m05-a03-fazendo-teste-passar.md) →

## Transcrição

**[00:00]** Bom, pessoal, no vídeo anterior a gente começou a nossa configuração e agora vamos terminar essa parada aqui. Então, basicamente, eu preciso de um User Entity e de um TypeRM User Repository para a gente conseguir botar esses caras para funcionar, para a gente poder rodar o nosso teste. Legal? Então, vamos fazer isso agora aqui. Bom, a primeira coisa que eu vou fazer é criar o meu user entity, porque não dá pra gente fugir desse cara, legal? Como é que eu vou fazer aqui nesse meu caso quando eu for trabalhar com esse cara? Basicamente, eu vou, e daí você chama do jeito que você quiser, tá? Eu vou separar esse cara, a gente está dentro aqui infrastructure e repositories, eu vou separar esse cara aqui, tá?

**[00:55]** E eu vou criar uma pasta chamada de persistence. Persistence, tá? Por que que eu estou criando uma pasta chamada persistence e não estou criando isso dentro do repositório? Porque aqui é onde eu vou ter as minhas entidades de persistência. E agora a gente acaba falando um pouco sobre design de software, porque depende muito da pessoa, de quem vai trabalhar. Pessoal, é o seguinte, o que é muito comum nos dias de hoje? A gente chegar, por exemplo, na minha entidade de domínio de user, por exemplo, e sair fazendo aqui as anotações do type ORM. Eu não gosto de fazer isso porque eu estou misturando, de uma forma geral, a minha camada de persistência à minha entidade que é o core da minha aplicação.

**[01:49]** Eu, Wesley, não misturo. Uma coisa não tem nenhuma relação com a outra. A forma de como eu armazeno dados não tem nada a ver com a minha entidade. Simples assim. São coisas diferentes. Elas se modificam por razões diferentes, tá? Isso aí é o primeiro princípio do Solid, né? Que é o Single Responsibility Principle, tá? Se eu mudo algo por razões diferentes, significa que esses caras são separados. Então, nesse meu caso aqui, eu separo sem dó, tá? Então, aqui dentro de persistence, eu vou criar uma pasta chamada de entities, e dentro dessa minha pasta de entities, eu vou criar o meu aqui, user, opa, user entity.ts Galera, não misture as bolas quando você está programando.

**[02:52]** É persistência? Cara, tem entidades? A entidade de persistência não é a entidade que você trabalha no core da aplicação, apesar de ser um tipo de entidade, ok? Elas estão em contextos diferentes. Então, não misture. Se um dia você trocar de ORM, a sua entidade principal lá não pode ser afetada por isso. Eu não quero, aqui dentro do meu user, ter um monte de import de type ORM aqui dentro, tá? Então, isso aí é super importante pra você se ligar, tá? Dica mesmo, assim, feroz pra você. E agora que eu tenho essa meu user entity, eu vou implementar esse user entity pra gente garantir que essa parada tá funcionando.

**[03:38]** Então eu vou ter que colocar entity, tá? Isso é padrão do type ORM, tá? Entity users. Eu vou colocar aqui um export. tá? E isso é padrão do do type urm, tá? entity users eu vou colocar aqui um export tá? class user entity tá? e aqui eu vou colocar primary column e aqui eu vou falar que ele é do tipo uuid e se não é do tipo uuid eu já vou dar um npm install uuid menos menos save aqui pra mim só pra garantir que eu já tenho esse cara tá? e eu vou colocar id aqui como string e aqui eu vou colocar id aqui como string.

**[04:28]** E aqui eu vou colocar uma column normal, que vai ser um name aqui para mim. E obviamente agora eu tenho que importar esses caras aqui, tá? E vamos ver. Cara, que loucura, ele não acha as minhas importações. Então, eu vou colocar aqui um import, column entity e primary column aqui para mim. Show de bola? Mais ou menos, né? Porque ele não está encontrando o meu column aqui para mim. Deve ser algum erro do VS Code. Depois a gente entra nesse cara aqui. Aqui, user entity. Realmente ele não está encontrando. Mas eu tenho fé que é erro do VS Code, galera.

**[05:17]** Porque isso aqui aparentemente está certo. Entity, export class, primary column, name. Aparentemente isso aqui tá certo eu vou dizer que isso aqui seria algum problema do cara aqui, eu vou até deixar organizadinho esse cara aqui, que primeiro eu tenho entidade, depois eu tenho meu primary column, assim ele já bota direto aqui pra mim e recarrega essas dependências aqui pra mim que é ele não tá encontrando, depois a gente dá uma olhada nisso aqui ó mas ele tá falando que é undefined esses caras, depois a gente dá uma olhada nesses decorators, mas eu sei que é dessa forma aqui agora que a gente tem esses caras aqui declarados, a gente sim, nós vamos precisar, né?

**[06:11]** Obviamente nesse caso, importar esse nosso user entity, que para ajudar ele não está importando, né? Mas vamos lá. Então eu vou colocar import. E o nome desse cara aqui, ele userEntity, basicamente isso, então vou ter que dar um import, userEntity, e aqui eu vou dar um from, e dentro desse from eu tenho que descer para persistence, barra entities, barra user entity aqui para mim. Beleza, ele já importou. E agora, por último, falta a gente fazer o nosso type urm user repository.

**[07:06]** Lembrando, pessoal, aqui não tem muito pra onde correr. Roda o teste, faça falhar, né? Aqui sim, né? Se a gente rodar o nosso teste, ele vai ter que falhar, porque a gente não tem esse cara pra gente trabalhar, né? Então, mas novamente, eu não vou gastar nem meu tempo fazendo falhar, porque eu tenho certeza nesse caso que vai falhar. Lembra aquela certeza nesse caso que vai falhar. história? Faça, Lembra aquela história? Faça, não fique fazendo coisas tão óbvias, né, pra gente não gastar tempo. Então, ah, eu tenho que fazer falhar, óbvio que eu tenho que fazer falhar. Aqui eu não tenho nenhum arquivo, então eu vou criar já primeiramente esse arquivo pra gente garantir aqui, então. Então vamos lá. Aqui dentro, então, de repositórios, agora, eu vou criar o meu type urm user repository.ts.

**[07:53]** Agora aqui. E agora sim, né, que eu tenho esse cara, eu vou ter que fazer a implementação dele, né? Que é export class, aí eu vou chamar type, rm, user repository, implement, user repository, que eu sei que eu tenho que implementar exatamente a assinatura que eu preciso. E aqui, o construtor, eu sei que eu vou precisar de um construtor onde eu preciso ter um repositório, né? Então, aqui eu vou definir, antes de um construtor onde eu preciso ter um repositório. Então aqui eu vou definir antes do meu construtor private read only repository do tipo repository user entity aqui pra mim repository deixa eu ver se ele importa cara, é incrível como ele não tá importando nada, cara export class type urm user repository implement esse cara, aqui eu já vou pedir para ele implement a interface aqui para a gente, esse private aqui ele vai lá para cima, e aqui ele deveria importar o nosso repository aqui pra gente. Então, vamos lá.

**[09:27]** Ele tem que importar o user entity e ele tem que importar o type urm aqui pra mim. Maravilha! Então, é assim que a gente tá com esse cara colocando e agora a gente precisa de um construtor, finalmente. Constructor. Que ele vai receber um repositório do tipo UserEntity, né? E ele está fazendo atribuição. O que isso significa? Que quando eu estou aqui nos meus testes, né? Lembra que quando eu dou um new a TypeORM UserRepository, eu estou passando o repositório aqui para o TypeORM. Legal? E esse repositório aqui para o type ORM. Legal? E esse repositório, basicamente, vai ser baseado naquele nosso data source. Então, por isso que eu tive que colocar o meu construtor aqui.

**[10:15]** Legal? Por isso que eu digo, galera, nesse momento a gente tem que ter entendimento do nosso ORM. Então, agora eu vou importar ele aqui. Legal? E agora sim, eu tenho esses caras aqui pra me ajudar. Ele não achou meu find1 em algum momento aqui, só tô tentando entender o porquê que ele não achou meu find1 no meu user repository vou colocar o findbyid, mas cara, o find1 era pra rolar de boas find eu vou deixar dessa forma, galera que eu tenho assim, de forma geral bastante certeza que o find one eu normalmente eu trabalho bastante com esse cara, vamos rodar os testes agora, eu acho que chegou uma hora que a gente pode até botar esses caras pra rodar, vamos lá, vou dar um run aqui, vamos ver o que que ele passa, o que que ele não passa realmente ele não tá achando o meu find one aqui no meu cara, então eu vou dar um find by id mesmo, somente pra ver o que que esse cara tá rolando, tá mas galera, antes de eu fazer isso, eu vou pausar esse vídeo pra gente continuar no próximo pra ele não ficar gigante, fechou?

**[11:40]** vamos nessa

---

← [Iniciando com repositórios com banco de dados](../m05-testando-repositorio/f410-m05-a01-iniciando-com-repositorios-com-banco-de-dados.md) · [Fazendo teste passar](../m05-testando-repositorio/f410-m05-a03-fazendo-teste-passar.md) →
