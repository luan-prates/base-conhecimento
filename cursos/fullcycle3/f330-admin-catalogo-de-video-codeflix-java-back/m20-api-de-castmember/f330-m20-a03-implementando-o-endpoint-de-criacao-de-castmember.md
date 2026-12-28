---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de castmember"
aula: 3
titulo: "Implementando o endpoint de criação de castmember e corrigindo as sealed classes"
duracao: "07:26"
status: transcrita
conteudo_id: 9245
video_id: "fb14e509-ca5c-4352-9a45-50e35ee98868"
temas: []
---

# Implementando o endpoint de criação de castmember e corrigindo as sealed classes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de castmember](f330-m20-api-de-castmember.md)

← [Testes integrados do endpoint de criação de castmember](../m20-api-de-castmember/f330-m20-a02-testes-integrados-do-endpoint-de-criacao-de.md) · [Testes integrados do endpoint de get de castmember por id](../m20-api-de-castmember/f330-m20-a04-testes-integrados-do-endpoint-de-get-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula, e na aula de hoje a gente vai implementar de fato o nosso método de createCastMember, então vamos finalizá-lo aqui, a gente fez um TDD onde a gente estava quebrado porque não tinha ainda algumas coisas, então agora a gente vai trabalhar nele. Então, vamos vir até o CastMember aqui em cima, vamos seguir o mesmo padrão de models aqui, então a gente vai criar um package chamado models, e a gente vai criar essa nova record class, que é createCastMemberRequest, aqui a gente tem dois parâmetros, o nome e o CastMemberType, que é o próprio type aqui.

**[00:49]** No nosso controller, a gente vai falar que agora ele recebe esse createCastMemberRequest, vamos corrigir lá na interface também, e é isso, e aí a gente retorna o que retornou do nosso caso de uso. Vamos injetar aqui o nosso caso de uso, então createCastMemberUseCase, vamos usar a própria IDE para adicionar um construtor com esse parâmetro, e aqui a gente usa o object requiresNoneNull para garantir que a injeção foi feita com sucesso. Bom, vamos lá, o que a gente tem que fazer no nosso controller, vamos fazer basicamente um destructuring do que veio na request para gerar um novo comando, passar para o caso de uso, e então retornar.

**[01:47]** Então vamos lá, createCastMemberCommand.if, input.name, input.type, finalvar a command. Legal. Agora, dis.createCastMemberUseCase com um comando, e esse cara, finalvar output, ele vai gerar um retorno aqui, que a gente vai passar aqui para o nosso responsiente, .created new uri barra castmembers mais output.id, que aqui é um create, e o body output aqui.

**[02:42]** Bonito e bacana. Bom, simples assim, vamos agora importar esse cara, beleza, ele parou de quebrar, vamos rodar o nosso teste, vou rodar aqui com debug, para a gente ver que está indo aqui bonitinho, e garantir que, opa, failed to load application context, vamos ver aqui o que está acontecendo. Ah, perfeito, galera, o que está acontecendo? Lembra nas aulas anteriores, quando a gente criou os casos de uso aqui do CastMember, eu ensinei para vocês o lance do SealedClass, então, o SealedClass, ele, como eu expliquei para vocês, ele controla quem vai poder estender essa classe, e a gente só está permitindo aqui o default createCastMemberUseCase, então, a gente não consegue, na verdade, o moquito, ele não vai conseguir gerar uma instância moque desse cara, porque a gente só está permitindo o default createCastMemberUseCase, então, aqui tem uma jogada, a gente não vai conseguir mocar o nosso querido createCastMemberUseCase, justamente porque ele não pode ser estendido

**[04:24]** para quem quiser, porque a gente colocou o SealedClass. O que a gente pode fazer aqui? Primeiro, a gente poderia remover o SealedClass daqui, ou então, a gente poderia, no default createCastMemberUseCase, que é o que a gente quer simular, a gente poderia, ao invés de utilizar o final, a gente poderia usar o nonSealed, é claro, é tudo uma questão de semântica, o nonSealed vai fazer com que o default createCastMemberUseCase possa ser estendido por qualquer pessoa. E aí, acaba meio que quebrando o controle que a gente quis impor aqui no createCastMemberUseCase, ele acaba que não faz tanto sentido assim, mas, do ponto de vista educacional, esse cara vai fazer sentido, então, a gente vai mocar aqui, o moquebin vai ser para o default createCastMemberUseCase, porque ele é nonSealed, então, o moquito vai conseguir gerar uma instância moque desse cara, e aqui no createCastMemberUseCase, ele vai continuar ainda bloqueado, só permitindo esse cara.

**[05:30]** Beleza? Então, apenas do ponto de vista aqui do nosso teste, a gente vai conseguir testar esse nosso caso de uso, mocando direto a implementação, e não mais mocando a interface, como a gente tinha fazendo. Deixa eu só ver o que ele reclamou aqui, ah tá, tem que fazer isso para todos, então, já vamos corrigir aqui, o default também, nonSealed, e aí, default, deleteCastMember, default, e aí, já vamos fazer ele nonSealed, default aqui, nonSealed, e default aqui, nonSealed.

**[06:28]** Beleza. Então, agora vai, vou dar aqui como debug. Excelente. Então, agora já tá, o teste já tá executando com sucesso, já estamos vendo aqui que a gente já recebeu os dados, agora a gente, é o dado correto, todos os testes passaram com sucesso, e é isso, né, então a gente já testou o nosso, o nosso primeiro metodozinho aqui, que é o metodozinho de criar um Cast Member.

**[07:21]** Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes integrados do endpoint de criação de castmember](../m20-api-de-castmember/f330-m20-a02-testes-integrados-do-endpoint-de-criacao-de.md) · [Testes integrados do endpoint de get de castmember por id](../m20-api-de-castmember/f330-m20-a04-testes-integrados-do-endpoint-de-get-de.md) →
