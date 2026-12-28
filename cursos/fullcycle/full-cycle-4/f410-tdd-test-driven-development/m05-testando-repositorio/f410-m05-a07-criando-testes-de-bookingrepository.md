---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Testando repositório"
aula: 7
titulo: "Criando testes de BookingRepository"
duracao: "12:16"
status: transcrita
conteudo_id: 15082
video_id: "ac746074-77c4-4ee1-897e-343a84f3ba26"
temas: []
---

# Criando testes de BookingRepository

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Testando repositório](f410-m05-testando-repositorio.md)

← [Finalizando implementação de PropertyRepository](../m05-testando-repositorio/f410-m05-a06-finalizando-implementacao-de-propertyrepository.md) · [Preparando Entidade e Mapper](../m05-testando-repositorio/f410-m05-a08-preparando-entidade-e-mapper.md) →

## Transcrição

**[00:00]** e agora pessoal, por último a gente precisa implementar o nosso booking repository, talvez esse seja o cara, entre aspas mais chatinho, porque ele tem relacionamentos com todo mundo, então vamos nessa, deixa eu fechar os meus arquivos aqui só pra gente não ficar se perdendo aqui pra gente então primeira coisa aqui, então a gente não ficar se perdendo aqui para a gente, tá? Então, primeira coisa aqui, né? Então, a gente precisa criar os testes aqui para a gente. Então, vamos nessa. Então, eu vou criar aqui, né? Type ORM BookingRepository.test.ts E para me ajudar, obviamente, eu não quero sair criando tudo do zero, eu vou pegar um repository aqui de property para eu sair copiando e colando aqui para mim, para não gastar esse tempo.

**[01:04]** Beleza? Então, aqui vai assim. E agora, eu vou mudar algumas coisas aqui pra gente. Primeiramente, eu tenho o DataSource. Aqui, em vez de PropertyRepository, eu vou ter o BookingRepository. Legal? E aqui vai ser TypeORM BookingRepository. repository legal, e aqui vai ser type.orm booking repository aqui pra mim eu tenho o repository que vai ser aqui o booking repository vamos manter, na realidade eu não vou precisar desse cara porque eu tenho os outros já ali pra me ajudar nesse caso tá, então esse cara aqui eu já vou importar do meu type rm esse cara eu não tenho criado ainda o before, agora sim ó esses caras agora eu tenho que importar, eu não tenho como não importar porque agora eu vou precisar de property eu vou precisar de property, eu vou precisar de user entity também aqui, esses caras eu vou precisar tá, então eu vou precisar do meu user entity vamos lá, import user entity vamos lá, import user entity ou seja, eu vou precisar do meu user entity mas eu também vou precisar do meu booking entity que eu não criei ainda aqui pra mim legal? agora que eu tenho esses caras, eu dou um initialize

**[02:44]** e o meu booking repository eu tenho o repository eu posso até fazer o seguinte, isso aqui é um atalho, galera, que dá pra fazer também. Eu vou fazer assim, ó. Em vez de eu criar o repository aqui, eu posso fazer assim, ó. Eu posso colocar BookingRepository aqui para mim, onde eu tenho type urm BookingRepository. E aqui, em vez de passar o repositório direto, o que eu posso fazer simplesmente? Eu posso dar um datasource, getRepository, bookRepository aqui para mim.

**[03:33]** Tá? Dá na mesma. A única coisa que eu fiz é com uma linha só, aí eu não preciso declarar esse cara aqui. Eu vou deixar dessas duas formas, meio que tanto faz aqui. Beleza? Feito isso, agora a gente precisa criar o nosso primeiro teste. E aí sim, a gente começa a ter um pouco de, não digo chatice, mas os testes eles começam a ser um pouco maior, né? Porque a gente tem que, por exemplo, criar uma reserva. E aí a gente tem que criar uma propriedade, a gente tem que criar uma entidade, a gente tem que, por exemplo, criar uma reserva. E aí a gente tem que criar uma propriedade, a gente tem que criar uma entidade, a gente tem que criar um usuário. Então a gente tem bastante coisa para fazer aqui. São os testes mais chatos que a gente tem. Não digo mais chatos, mas são dos testes mais importantes também aqui. Que é deve salvar uma reserva com sucesso.

**[04:24]** E aqui eu tenho o async. Então, vamos ver agora aqui como é que a gente vai fazer. Primeira coisa que eu preciso nesse momento, tá? É conseguir pegar repositórios do próprio type ORM para eu conseguir pegar os dados, tá? Então, eu vou colocar assim, const property repository e eu vou chamar ele de data source. Eu não vou pegar o property repositório daquele cara que a gente tinha, porque eu não tenho método de create. Então eu estou pegando o repositório genérico do type ORM. Então eu estou usando o datasource.getrepositorypropertyentity aqui para mim.

**[05:16]** E a mesma coisa eu vou fazer para o usuário aqui para mim que eu vou precisar. E agora que eu tenho esse cara aqui, o que eu vou fazer? Eu preciso de ter o const property, que é uma nova property, tá? Mas pra isso eu tenho que criar uma nova propriedade, na realidade. Então eu vou fazer o seguinte, const property entity é igual a property repository.create, e agora eu vou criar uma nova propriedade aqui para mim. Eu vou colocar id da propriedade é 1, o nome dela é casa na praia, o description vista para o mar, aí eu tenho max guests, aqui para mim é 6, e o base price per night é 200 aqui para mim é 6. E o BasePricePerNight é 200 aqui para mim.

**[06:08]** Eu já vou criar esse cara aqui. E agora eu só vou dar um Save, né? Property Repository Save. Então, salvei a minha propriedade. Agora que eu salvei a minha propriedade aqui... Por que ele está bravo aqui comigo? É isso. Agora que eu salvei, eu vou fazer a mesma coisa com o User. por que ele está bravo aqui comigo? é isso agora que eu salvei eu vou fazer a mesma coisa com o user const user entity é igual ao user repository create usuário 1, vou chamar esse cara de Carlos beleza, e agora eu vou dar um await aqui pra ele certo, então eu tenho o usuário e eu tenho uma propriedade e agora eu tenho que fazer na realidade o nosso processo de booking, né, então esse aqui que é o nosso grande ponto então vamos lá, pra eu fazer o nosso processo de booking, né? Então, esse aqui que é o nosso grande ponto.

**[07:06]** Então, vamos lá. Para eu fazer o meu processo de booking, eu preciso das minhas entidades de verdade. Então, user é igual a new, user aqui para mim, do domínio, onde eu tenho o ID1 e o Carlos. Basicamente, eu estou imitando o que eu estou no meu banco de dados aqui. Eu poderia criar esses caras e usar o repositório dele mesmo, mas o meu objetivo aqui é testar o property repository. Então eu estou querendo isolar um pouco esses caras, tá? Porque se eu tiver um problema com outro repositório, aí eu me enrolei, né? Esse que é o grande ponto. E aqui não é property repository, né? É booking repository. Agora que eu tenho aqui, vamos lá, eu tenho o meu usuário, eu preciso de um data range, né?

**[07:57]** Date range, na realidade, que é igual a new, date range, e aí eu vou colocar novamente aquelas datas lá que eu estava trabalhando. New date. E aqui eu vou colocar o padrão que a gente estava usando, que é 2024. Apesar de a gente não estar nem mais em 2024. Está aí 2024. Está dia 25 aqui para a gente. Beleza? Então eu tenho esse data range. Agora eu tenho aqui o meu const booking. 24 até dia 25 aqui pra gente beleza? então eu tenho esse data range agora eu tenho aqui o meu const booking que é igual a new booking onde eu vou ter um property certo? que eu criei uma property lá em cima, eu criei uma property lá em cima eu criei uma property lá em cima?

**[08:47]** não né? não, o property eu criei com vista pro marketer aqui foi uma property entity na realidade né? aqui eu preciso uma new property de verdade deixa eu criar uma property de verdade aqui const property é igual a new property e nessa minha property sim vista na praia, mesmo esquema aqui, deixa eu importar essa entidade aqui pra mim beleza, aí agora eu tenho booking que eu tenho meu property eu tenho meu user eu tenho meu data range e eu tenho o quatro lugares, o quatro pessoas aqui. Agora, galera, deixa eu trazer um ponto importante aqui para vocês.

**[09:35]** Eu estou fazendo o processo inteiro aqui, por quê? Porque como eu tenho um repositório, o repositório, o padrão repositório, ele sempre vai receber uma entidade. Por isso que eu tenho que construir toda essa minha árvore de entidades até eu chegar no meu booking para eu poder salvar isso no banco. Por quê? Porque repositório recebe entidade como parâmetro para criar. Não recebe diversos parâmetros, ele recebe uma entidade, um agregado na realidade. Então isso aí é um ponto importante. E agora eu vou dar um await booking repository, save booking aqui para mim.

**[10:22]** Legal? E agora sim eu vou buscar esse cara aqui para mim. Legal? E agora, sim, eu vou buscar esse cara aqui para mim. Então, vamos lá. Eu vou colocar const saved Booking aqui para mim. E agora, aqui, eu vou dar um await BookingRepository find by id. Legal? O que você perceber E agora aqui eu vou dar um await BookingRepositoryFindById. Legal? O que você percebeu agora aqui, eu já estou chamando direto o nosso BookingRepository aqui para mim. E esse BookingRepository aqui, ele está dando o nosso FindById aqui para a gente. E agora eu vou dar o nosso expect. Então eu vou dar um expect saved booking, não pode ser null. O get id. Qual mais que eu tenho? Eu tenho a quantidade de guests, por exemplo, né?

**[11:16]** Eu tenho o get property que tem que ser 1. Eu tenho que ter o get a... o guest, né? Que a gente chama, não é user aqui, saved booking, get, guest, ponto get id para ser um também, e maravilha, acho que está de boas aqui, só para a gente garantir que o negócio foi persistido aqui para a gente, tá? Então, é basicamente isso que a gente precisa agora o que vai acontecer, tá? Vai ser o seguinte toda vez que eu trabalhar aqui, eu vou precisar criar agora o meu booking entity tá? Pra eu conseguir utilizar esse camarada.

**[12:09]** Então, teste tá criado aqui, próximo vídeo a gente faz a implementação. Vamos nessa.

---

← [Finalizando implementação de PropertyRepository](../m05-testando-repositorio/f410-m05-a06-finalizando-implementacao-de-propertyrepository.md) · [Preparando Entidade e Mapper](../m05-testando-repositorio/f410-m05-a08-preparando-entidade-e-mapper.md) →
