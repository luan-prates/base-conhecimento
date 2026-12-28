---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Testando repositório"
aula: 9
titulo: "Implementando BookingRepository"
duracao: "06:45"
status: transcrita
conteudo_id: 15084
video_id: "bbc7e489-ca83-41b3-a88f-853908a04734"
temas: []
---

# Implementando BookingRepository

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Testando repositório](f410-m05-testando-repositorio.md)

← [Preparando Entidade e Mapper](../m05-testando-repositorio/f410-m05-a08-preparando-entidade-e-mapper.md) · [Finalizando testes de BookingRepository](../m05-testando-repositorio/f410-m05-a10-finalizando-testes-de-bookingrepository.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora que a gente já tem a nossa entidade e o nosso mapper, se a gente voltar para o nosso teste, a gente já consegue importar essa nossa book entity aqui para a gente e vai faltar a implementação do repositório. Então, vamos lá para implementar finalmente o repositório aqui do type url. Certo? Então Então é o booking repository aqui pra gente, então vamos lá type urm booking repository .ts beleza? e aqui a gente vai colocar então class export class type urm book in repository implement e nesse caso galera a gente tem um book in repository específico né porque ele não tem apenas os Nesse caso, galera, a gente tem um Booking Repository específico, né?

**[01:11]** Porque ele não tem apenas os métodos que a gente queria de... Ah, ele tem de Save e Find by ID. Ele tem. Na realidade, esse cara tem. Beleza. Então, vamos lá. A gente tem Save e o Find by ID. Então, nesse caso aqui, o que eu vou fazer? Mesmo esquema, private, readOnly, repository, e aqui vai ser um tipo repository, booking, entity, aqui para mim. E aqui eu tenho um construtor que vai receber esse repositório e vai fazer esse cara. E agora, aqui basicamente, da forma como eu estou trabalhando, eu já preciso implementar o save aqui desse cara.

**[02:07]** E também o findById. Então eu já vou ter que implementar esses dois caras aqui. A gente já faz tudo de uma vez. Novamente, a gente está dando um passinho mais largo, porque a gente vai ter que fazer duas implementações. Poderia fazer um de cada vez? Poderia. Eu poderia fazer primeiro o save, depois eu buscava esse cara pelo repositório. Eu poderia fazer primeiro o save, depois eu buscava esse cara pelo repositório, tá? Eu poderia fazer de diversas formas. Como a gente já tá seguindo essa pegada do TDD e tem coisas que, na minha opinião, nesse caso, já são bem óbvias, eu vou fazer a implementação dos dois já ao mesmo tempo. Mas, novamente, galera, é importante você ter sempre essa ciência tá porque basicamente não muda muito do que a gente já tinha feito são duas linhas né que é book em entity que é igual a book in my book map map o persistência book tá e nesse save aqui ele tem que ser async e aqui tem que ter o save desse cara agora aqui, que é await repository save booking entity. Basicamente é isso que eu preciso e o find também não tem nenhum segredo, né? Então eu vou pegar um const booking entity que é this repository find one e nesse find one que a gente vai mudar um pouco, né? A gente vai ter o where BookingEntity, que é thisRepositoryFindOne, e nesse FindOne, que a gente vai mudar um pouco, né?

**[03:28]** A gente vai ter o where, até pular de linha, where id igual ao id, e agora eu tenho que trazer as relações desse cara. Ele vai fazer a relação com property e com guest, porque ele tem que trazer os properties e o guest ali também, então eu vou colocar aqui relations dois pontos property e guest aqui pra mim e agora eu dou um return booking entity ou booking mapper ponto to domain booking entity aqui pra mim ou booking mapper .toDomain booking entity aqui pra mim vou ter que importar esse cara aqui pra mim booking entity, porque que ele não conseguiu booking entity esse cara tá aqui e agora temos um problema porque ele não tá aceitando o nosso booking entity aqui ele tá falando que esse cara tá faltando ele não é um tipo de parâmetro que ele tá aceitando aqui pra gente porque tá faltando, né? Ele não é um tipo de parâmetro que ele tá aceitando aqui pra gente, porque tá faltando alguma propriedade.

**[04:49]** Tá? Então é isso que tá acontecendo. O nosso mapping não tá aceitando esse nosso booking entity por falta de alguma propriedade aqui pra gente. Mas tá estranho isso. Hum, pera um pouquinho. A sync aqui pra gente. isso hum, pera um pouquinho async aqui pra gente isso aqui já tava de qualquer forma e aqui é await esse cara aqui, aí ó beleza, então ele fez essa parada agora a gente vai aqui pros nossos guests e vamos ver que a gente vai aqui pros nossos guests e vamos ver que a gente tem que importar o nosso type.orm agora, type.orm booking repository então vamos lá vamos ver se ele não acha não tá achando então type.orm booking repository, e agora o nosso teste em tese tá completo vamos rodar pra ver se ele funciona para a gente não contar vantagem antes do tempo então vou dar um run aqui e aqui ele deu um problema aqui, data de término deve ser posterior a data de início então a gente já está sendo pego em problemas que ele acabou batendo no domínio na nossa construção como eu sei que o nosso domínio está ok, porque a gente tem testes dele, provavelmente na hora de montar a estrutura aqui do nosso Date Range ou alguma coisa desse tipo, deu ruim.

**[06:15]** E vamos dar uma revisada nesse cara aqui. Ah, já sei. Aqui estava 12, aqui está 01. Então, você viu, né, galera? É muito louco a gente ter validação e etc. Porque a gente nem conseguiu rodar o teste por conta da árvore de testes ter sido colocada daquela forma. Então, um teste aqui passou. Funcionou o que a gente estava querendo. Próximo vídeo, nós vamos continuar os testes aqui de booking. Vamos nessa.

---

← [Preparando Entidade e Mapper](../m05-testando-repositorio/f410-m05-a08-preparando-entidade-e-mapper.md) · [Finalizando testes de BookingRepository](../m05-testando-repositorio/f410-m05-a10-finalizando-testes-de-bookingrepository.md) →
