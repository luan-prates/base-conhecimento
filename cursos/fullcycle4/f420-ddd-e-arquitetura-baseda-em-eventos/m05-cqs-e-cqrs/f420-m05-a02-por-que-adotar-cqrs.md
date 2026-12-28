---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "DDD e Arquitetura baseda em eventos"
modulo: "CQS e CQRS"
aula: 2
titulo: "Por que adotar CQRS"
duracao: "06:31"
status: transcrita
conteudo_id: 17846
video_id: "73fe010c-8dab-4411-a8e6-605f2c745ee0"
temas: []
---

# Por que adotar CQRS

[Full Cycle 4.0](../../00-full-cycle-4.md) › [DDD e Arquitetura baseda em eventos](../f420-ddd-e-arquitetura-baseda-em-eventos.md) › [CQS e CQRS](f420-m05-cqs-e-cqrs.md)

← [Definição de CQS e CQRS](../m05-cqs-e-cqrs/f420-m05-a01-definicao-de-cqs-e-cqrs.md) · [Handlers](../m05-cqs-e-cqrs/f420-m05-a03-handlers.md) →

## Transcrição

**[00:00]** Bom pessoal, não é porque o CQRS é uma abordagem bem interessante que nós devemos adotá-la em todos os cenários. É claro que ao utilizar CQRS você está adicionando uma carga de complexidade maior na sua aplicação. Então você deve analisar se de fato faz sentido ou não adotar CQRS no seu projeto. Bom, o primeiro motivo pelo qual você pode justificar a adoção do CQRS é uma separação muito clara de responsabilidade entre operação de leitura e operações... Em seguida, nós temos um dos pontos mais importantes, na minha opinião, que é mais liberdade e facilidade para evoluir ambos os modelos de acordo com as mudanças do negócio. Isso aqui pode parecer um motivo simples, que não vai justificar tanto a adoção do CQRS, porém, na minha opinião, justifica sim.

**[00:49]** Porque se você já trabalhou com domínios complexos... E com sistemas complexos, que às vezes têm uma UI complexa, que demanda diversas queries, diversos joins no momento de retornar as informações, você com certeza já percebeu que é muito complicado trabalhar com os repositórios, com os agregados e depois mapear para esses DTOs, quando nós temos uma query complexa que junta informações de vários agregados. E com isso, geralmente nós fazemos algumas gambiarras ali no nosso domínio, adicionamos vários métodos nos repositórios que às vezes não fazem tanto sentido, perdemos performance ao tentar nos ater de fato ao que o DDD diz, então o CQRS nos dá essa liberdade.

**[01:37]** Agora nós podemos prover para a nossa camada de apresentação as informações da forma como... essa camada de apresentação precisa, sem nos preocupar em quebrar as regras do DDD, sem precisar alterar os nossos repositórios e os nossos agregados, porque agora o modelo de escrita está separado do modelo de leitura. Escalabilidade, agora nós podemos otimizar a leitura sem alterar nada no modelo de escrita e vice-versa, apesar de que é mais comum nós precisarmos otimizar a leitura, a leitura geralmente é mais frequente no sistema do que a escrita, E nós podemos fazer isso, inclusive, separando o banco de dados. Nós podemos ter ali queries mais otimizadas, podemos ter um modelo desnormalizado, um esquema desnormalizado, que vai nos permitir atender aos requerimentos de consulta da UI de forma muito mais simples, de forma muito mais performática.

**[02:34]** E, bom, mais facilidade em integrar com uma task-based UI ao invés de com um CRUD. Esse daqui é um ponto interessante, tá? É muito comum nós acessarmos sistemas, principalmente aplicações mais antigas, que têm uma UI que é basicamente um CRUD. Ela foi criada em torno das entidades do nosso domínio. Então nós temos ali, por exemplo, se nós formos imaginar um sistema de gerenciamento de ordens de compra de uma empresa, onde nós temos gerenciamento de fornecedores, clientes e assim por diante. Bom, nós podemos ter uma UI Onde nós vamos ter ali uma tela que lista todos os pedidos, Vamos ter um botão ali de criar um novo pedido, Uma nova ordem de compra, Nós clicamos ali e nós vamos preencher algumas Informações e de repente nós temos lá, Informar o cliente. Mas nós identificamos que o cliente não foi cadastrado ainda, O fornecedor não foi cadastrado, Então nós precisamos cancelar aquela criação de pedido, Acessar uma tela que lista os fornecedores, criar um novo fornecedor.

**[03:38]** Copiar o ID daquele fornecedor e voltar então para o nosso pedido, Para a nossa ordem de compras. Lá na frente nós precisamos preencher os itens da ordem de Compra e nós verificamos que não tem o produto. Aí nós precisamos cancelar novamente, Cadastrar aquele produto e voltar para a tela de criação de ordem de compra. Então nós temos todas essas telas aí que foram Pensadas de acordo com o modelo de domínio. E isso é muito ruim para a experiência do usuário, Porque a intenção dele é simplesmente criar uma ordem de compra. É essa a intenção dele. Quando nós temos uma UI que é task-based, Ela é feita otimizada para ajudar o usuário nessas tarefas De acordo com a sua intenção de negócio.

**[04:25]** Então, numa UI mais moderna, que utiliza esse princípio, Nós vamos ter ali um fluxo inteiro para a criação do... Da ordem, para a criação da ordem de compra, e um único fluxo, De uma forma muito mais simples, Sem que o usuário tenha que ficar navegando por diversos menus, Por diversas telas. Então, às vezes ele vai ter ali uma tela inicial, Onde o usuário vai colocar descrição, departamento, categoria, Algumas coisas do tipo, e clica em próxima etapa. Nesse momento, a UI já dispara um comando, um comando para a nossa aplicação, Que é criar ali um rascunho de ordem de compra. Em seguida, o usuário vai ter que informar, por exemplo, qual que é o fornecedor. E aí vai ter uma listagem de fornecedores. Então, A nossa UI emite uma query para listar os fornecedores com todas as informações.

**[05:17]** Às vezes, essa query precisa fazer vários joins, Precisa buscar informações de outros agregados, Não tem importância. A nossa aplicação está preparada para isso, Para fazer isso de uma forma eficiente. Nós listamos os fornecedores. Se precisar de criar um novo... Na própria tela, você consegue criar aquele novo fornecedor, Às vezes ele abre um pop-up para você e você cria, Beleza? Ele já captura o ID daquele fornecedor e já Passa para a próxima etapa e assim por diante. Então, Nós conseguimos criar uma UI que pensa na intenção do usuário, Na intenção de negócio do usuário e nós Facilitamos isso através de uma aplicação preparada para... Ter comandos e queries de acordo com cada etapa Que o usuário vai precisar executar naquela atividade.

**[06:04]** Naquela task. Então, Nós temos uma aplicação que é preparada de ponta a ponta, Pensando na experiência do usuário. Então, o CQRS vai nos ajudar. Com esse modelo, porque agora nós pensamos em comandos, Em queries, e não pensamos mais em CRUDs, Em atualizar pedido, atualizar fornecedor, criar fornecedor, não. Agora nós pensamos na intenção de negócio do usuário.

---

← [Definição de CQS e CQRS](../m05-cqs-e-cqrs/f420-m05-a01-definicao-de-cqs-e-cqrs.md) · [Handlers](../m05-cqs-e-cqrs/f420-m05-a03-handlers.md) →
