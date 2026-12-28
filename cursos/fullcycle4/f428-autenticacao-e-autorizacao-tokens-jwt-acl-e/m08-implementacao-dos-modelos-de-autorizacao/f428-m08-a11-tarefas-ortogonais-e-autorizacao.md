---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Implementação dos modelos de autorização"
aula: 11
titulo: "Tarefas ortogonais e autorização"
duracao: "06:22"
status: transcrita
conteudo_id: 15796
video_id: "6de6235c-ca11-4e6d-a3a0-d3850e50b76c"
temas: []
---

# Tarefas ortogonais e autorização

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Implementação dos modelos de autorização](f428-m08-implementacao-dos-modelos-de-autorizacao.md)

← [Iniciando mapeamento com ABAC](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a10-iniciando-mapeamento-com-abac.md) · [Criando método para filtrar pelas regras de autorização](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a12-criando-metodo-para-filtrar-pelas-regras-de.md) →

## Transcrição

**[00:00]** Agora com a nossa configuração inicial utilizando o ABAQ, nós podemos até considerar também que a role é um atributo do usuário. Nós temos agora uma possibilidade de fazer uma análise complexa para poder autorizar os usuários. Os professores só podem pegar curso que ele está relacionado e também fazer o update de curso que ele está relacionado. Mas como que vai se dar essa verificação? Com um middleware genérico, como esse que a gente tem aqui, não vai satisfazer o nosso problema, porque na hora que eu fizer um ability can, eu passo por exemplo aqui o get e o resource não é course mais como uma string, ele tem que ser o objeto do curso.

**[00:47]** Então, eu vou ter que consultar o objeto do curso. Então, esse middle teria que saber como fazer essa consulta. A gente até poderia programar para que ele fizesse isso, mas o ponto é que a gente já começa a perceber aqui um detalhe que... começa a perceber aqui um detalhe que vou ter que passar não só um curso convencional para cá, mas eu vou ter que passar um curso que a entidade carregou o teacher ou o usuário. vai fazer lá um select, com um join para teacher, outro join para user, para depois fazer um where.

**[01:35]** Então, essa aqui é a consulta para o professor. Vai que daqui a pouco a gente tenha tutores e aí tutores é um outro tipo de usuário, eu vou ter que fazer um outro tipo de consulta. Então, o que eu quero chamar a atenção justamente que eu poderia mudar a abordagem desse Midor, mas aí eu estaria fazendo a consulta desse curso, mas vamos pegar o caso que eu quero pegar um curso ou fazer a atualização. Aqui na camada de serviços, tanto para poder pegar um curso ou para poder fazer a atualização, nós já fazemos uma consulta. Então, se eu faço essa consulta lá no Midor, aqui eu estou fazendo outra, então no Às vezes essas duas consultas não vão trazer problema para o sistema, mas às vezes ela pode onerar dependendo do número de usuários, enfim, da utilização.

**[02:35]** Mas também a gente pode cair em uma outra situação. Agora que a nossa autorização está ficando mais ampla, mais específica, mais específica, se eu coloco a autorização diretamente aqui nesse Midor, se daqui a pouco essa camada de serviço for utilizada em outro lugar, se eu esquecer de colocar esse Midor da forma que ele está, está desprotegido. Então, o que eu quero atentar é justamente que nós podemos falar sobre tarefas ortogonais que são tarefas que não fazem parte do core business da nossa aplicação, então nós podemos falar que tarefa de fazer logs a própria autenticação e a autorização a princípio, elas fazem parte dessas preocupações adicionais.

**[03:38]** Mas quando eu já começo a tecnologizar informações específicas das entidades, a ter que analisar informações específicas das entidades, isso aqui vai deixando de ser uma tarefa ortogonal e vai ficando cada vez mais próximo da regra de negócio. Então, essa análise é muito importante. Eu não vejo problema em continuar utilizando um Midor, ou até, se não estiver utilizando um Midor, utilizar um decorator pra poder fazer essa consulta a gente poderia passar aqui alguma coisa tipo o course, no caso teria que ter o acesso não aqui né porque esse aqui é de criação se eu eu pudesse usar um middleware da vida, então eu colocaria um permission aqui, eu tenho que passar a ação, que a gente faça a consulta. Então, o ID já faz parte da rota, não está acessível no middle.

**[04:47]** Então, a gente já vê que precisa de fazer alguma coisa. Eu não sou contra de colocar isso aqui, mas quando eu começo a ver que a aplicação precisa começar a analisar a camada de negócio para poder autorizar, então eu prefiro jogar isso para dentro da camada de serviços porque esse serviço, independente se ele vai ser utilizado em outras rotas, com o consumidor via command line, ele está protegido, porque a camada de serviço vai ser reutilizada, então não importa se é web, se é qualquer caminho que eu estou acessando. Então, essa discussão aqui é relevante. Você vai encontrar muitos frameworks que mesmo com esse A-back ele vai fazer essa separação. Mas aí justamente não tem nada de errado. Essa aqui é a opinião que eu vejo, indo mais de encontro que a gente proteja o application sempre. E na minha visão acaba ficando mais fácil de trabalhar.

**[05:47]** Então vai ser justamente assim que a gente vai fazer, mas até um... Eu já passei algumas tarefas aqui durante o curso, né? Seria interessante você fazer as duas abordagens, porque não é só importante você saber como implementar, mas é entender a teoria por volta disso, decisões diferentes, porque com certeza ao longo da sua carreira você vai precisar de tomar decisões variadas. E quando você abre a sua cabeça que pode ser implementado de várias formas, isso te permite tomar escolhas melhores.

---

← [Iniciando mapeamento com ABAC](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a10-iniciando-mapeamento-com-abac.md) · [Criando método para filtrar pelas regras de autorização](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a12-criando-metodo-para-filtrar-pelas-regras-de.md) →
