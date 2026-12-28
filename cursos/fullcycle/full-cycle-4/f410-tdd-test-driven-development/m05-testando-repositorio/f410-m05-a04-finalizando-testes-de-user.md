---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Testando repositório"
aula: 4
titulo: "Finalizando testes de User"
duracao: "09:31"
status: transcrita
conteudo_id: 15079
video_id: "4c95de50-966d-4f58-a0af-37a1dc3a63b6"
temas: []
---

# Finalizando testes de User

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Testando repositório](f410-m05-testando-repositorio.md)

← [Fazendo teste passar](../m05-testando-repositorio/f410-m05-a03-fazendo-teste-passar.md) · [Implementando PropertyRepository](../m05-testando-repositorio/f410-m05-a05-implementando-propertyrepository.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora que a gente já tem, né, na realidade, os nossos testes, né, o nosso teste aqui funcionando, a gente tem um próximo cara aqui, né, que porque a gente precisa buscar pelo ID quando a gente quer encontrar um usuário, né, então, basicamente, é essa pegada, então, vamos escrever esse teste, agora vai ser bem simples aqui, né? Bom, primeira coisa que eu quero, eu quero buscar um cara e esse cara, ele tem que existir aqui para mim. Então, eu vou fazer o seguinte, eu vou duplicar esse cara e eu vou colocar aqui, deve retornar um usuário quando um ID válido for fornecido.

**[00:53]** Então eu busquei meu usuário, salvei esse meu usuário, aí aqui eu tenho o saved user, ele vai buscar. Agora que é o grande eu tenho o saved user, ele vai buscar agora que é o grande ponto esse saved user, ao invés de eu dar um find one usando o meu repositório aqui, eu quero fazer isso usando o meu user repository porque foi aonde que eu implementei ali de verdade então eu posso colocar user repository find by id onde eu tenho o meu one. Aqui não pode ser nulo e aqui agora eu tenho que no final das contas ter o meu get id, porque ele tem que me retornar agora aqui no final das contas a minha entidade em si, né?

**[01:47]** Onde eu tenho meu get name aqui para mim. Então esse aqui é o ponto importante. Quando eu salvo aqui, eu pego os dados que o type url me trouxe para mim. Aqui eu já estou pegando os dados da minha entidade que ele vai me retornar, tá? Então se eu rodar esse cara aqui, pegando os dados da minha entidade que ele vai me retornar tá, então se eu rodar esse cara aqui provavelmente ele tem que falhar, né porque a gente não tem esse nosso find by id implementado, então vamos botar esse cara aqui pra ser implementado pra gente meio que finalizar essa nossa parte aqui então vamos nessa, basicamente aqui eu vou matar uma com duas só, porque porque eu vou fazer o const by din, então vamos lá aqui const user entity é igual a await const user entity é igual a await this.repository find one onde eu passo o id aqui pra ele aqui tem que ser async e agora aqui eu vou dar um return user entity na realidade eu vou dar um return user entity na realidade eu vou dar um return eu vou dar um return é, eu preciso galera, eu não sei se vocês perceberam mas eu vou dar uma melhorada nesse negócio aqui eu não sei se você percebeu, mas aqui eu estou tendo que pegar uma entidade e

**[03:27]** converter para o formato do repositório e vice-versa. Eu vou criar uma pastinha aqui de mappers, de mapeamento, que eu acho que fica mais fácil dessa forma. Então eu vou fazer o seguinte, você vai entender o que eu estou querendo dizer aqui com os nossos mappers. Eu vou fazer assim, vou criar aqui mappers e dentro desse mappers aqui eu vou criar um user underline mapper daí aproveito que a gente já meio que refatora isso. Por que eu estou criando esse cara aqui, galera? Eu vou fazer o seguinte, vou dar um export class user mapper e o que eu quero fazer aqui? Eu quero fazer o seguinte, vou dar um export class user mapper. E o que eu quero fazer aqui? Eu quero pegar o dado onde eu recebo uma entidade do type urm e que eu retorne essa entidade no formato de domínio, ou seja, baseado na minha entidade de domínio.

**[04:23]** E vou fazer a mesma coisa com a persistência onde eu recebo a minha entidade de domínio e retorno ela no formato de entidade que o type ORM precisa então aqui eu estou meio que transferindo e adequando os dados para eu não ficar diz.id, diz.isso, diz.aquilo para facilitar a minha vida então eu vou fazer o seguinte eu vou criar um método estático mesmo, vou chamar esse cara aqui, tipo domain, onde eu vou receber uma entity, que vai ser uma user entity aqui para mim, e ele vai me retornar aqui um user normal aqui para mim. E aí, nesse caso, o que eu vou fazer? Eu vou dar um return new user, onde eu vou falar entity.id e entity.name eu tenho que adicionar um import e agora aqui eu vou fazer a mesma coisa, static to persistence, onde eu vou receber o meu domínio de user e eu vou retornar ele no formato de entidade, aqui para mim também.

**[05:29]** Então, vamos lá, const user entity, entity.id é igual a domain.getId, e domain, aqui, getName, e eu retorno a minha entidade. Agora fica muito mais fácil, galera, para não ter que ficar fazendo esse mapeamento. Aqui, no caso do user, só tem dois campos, né? Mas nos outros casos, a gente tem bastante campo. Então a gente já começa meio que seguir esse padrão daqui pra frente. Então aqui, olha só que interessante que como é que a coisa, ela começa a ficar mais simples, a gente trabalhando dessa forma. Por exemplo, aqui no meu save, que está dessa forma, o que eu posso fazer? Eu posso fazer assim, const userEntity await diz ponto, quer dizer, userEntity é igual a userMapper.toPersistence.

**[06:29]** Ou seja, quando eu quiser persistir os dados, eu mapeio do meu usuário normal do domínio para a minha entidade do type ORM. E quando eu quero buscar alguma coisa, como nesse caso do findById, o que eu faço? Eu faço esse mesmo esquema. Eu tenho o user entity, onde eu vou receber os dados. Esses dados que eu estou recebendo é o dado da entidade do type ORM. Mas eu tenho que retornar essa informação com o meu usuário de domínio aqui. Então, esse aí que é um ponto importante aqui para a gente. Então, nesse caso, o que eu vou fazer?

**[07:15]** Eu vou dar um return user entity, que pode ser em branco, ou eu vou retornar um user mapper ponto to domain passando o meu user entity aqui para mim. Então, olha só como é que ficou muito mais fácil. Aqui, quando eu estou buscando, eu quero retornar a minha entidade de verdade, lá do domínio. Aqui, quando eu quero salvar, eu pego a minha entidade de domínio e transformo ela na entidade do type ORM. Então, esse cara aqui apenas ajuda a gente mapear para a gente não ter que ficar fazendo isso na mão toda hora ali para a gente, tá? E com isso, essa parada tem que passar. Aí, passou.

**[08:01]** Maravilha. Estou feliz aqui comigo. Se eu quiser, eu posso até adicionar um outro teste só para garantir que essa parada vai funcionar. Por que eu estou dizendo? Aqui, por padrão, eu dei um passo até um pouco além. Eu falei que ele pode retornar nulo também. Então, se ele pode retornar nulo, o que eu posso fazer? Eu posso criar um outro teste onde deve retornar nulo, o que eu posso fazer? Eu posso criar um outro teste onde deve retornar a nu ao buscar um usuário inexistente. Então eu vou buscar um usuário aqui no meu caso, user...

**[08:49]** Espera aí. Vou chamar esse cara aqui de user. Agora, user repository, find by ID 999 e agora o meu expect é que o user seja nulo aqui pra mim. Vou rodar esse cara e passou aqui pra gente. Então os nossos testes aqui pra parte de usuário, eles já estão funcionando, agora o que a gente precisa é replicar tudo isso tanto pra property e também pra booking. Então eles já estão funcionando, agora o que a gente precisa é replicar tudo isso, tanto para property e também para booking. Então vamos nessa, vamos fazer essa parte rapidão.

---

← [Fazendo teste passar](../m05-testando-repositorio/f410-m05-a03-fazendo-teste-passar.md) · [Implementando PropertyRepository](../m05-testando-repositorio/f410-m05-a05-implementando-propertyrepository.md) →
