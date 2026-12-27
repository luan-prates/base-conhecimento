---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Iniciando projeto de sistema de chamados"
aula: 6
titulo: "Idempotência"
duracao: "16:03"
status: transcrita
conteudo_id: 18561
video_id: "3b7b8a48-5796-4b3e-b07a-0ac2d7c9f9b4"
temas: []
---

# Idempotência

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Iniciando projeto de sistema de chamados](fc10-m04-iniciando-projeto-de-sistema-de-chamados.md)

← [Trabalhando com state temporários](../m04-iniciando-projeto-de-sistema-de-chamados/fc10-m04-a05-trabalhando-com-state-temporarios.md) · [Tratamento de erros e logging](../m04-iniciando-projeto-de-sistema-de-chamados/fc10-m04-a07-tratamento-de-erros-e-logging.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos falar sobre o conceito de idempotência. É uma palavra que vem lá da matemática, um conceito que vem da matemática, mas que nós aplicamos na área de desenvolvimento de aplicações. É algo muito importante na hora que nós estamos desenvolvendo, porque ela garante que algo que pode ser executado n vezes vai produzir o mesmo resultado. Então, nós garantimos a consistência daquela operação. Se eu tenho uma fatura, por exemplo, ela só pode ter um reembolso. Então, imagine que você tem uma API REST e o endpoint que vai receber essa solicitação de reembolso. Então, você vai lá e tem o reembolso feito. Mas, e se eu chamar mais 10 vezes?

**[00:48]** Pode ser de forma sequencial ou simultânea. A ideia da idempotência é que essa fatura vai continuar com um reembolso só. E aí você vai escolher como retornar esse aviso, seja ele por um erro ou seja apenas por um aviso convencional. O ponto é que no banco de dados ou qualquer coisa que esteja conectado com o nosso sistema, não vai ter nenhuma mudança de estado, não vai ter nenhuma alteração. Nós vamos ter todos os dispositivos para checar se aquela operação já foi feita. Não vai ser possível duplicar um reembolso, um saque, um depósito ou qualquer coisa que traria consequências catastróficas para o nosso projeto. Existem várias formas de fazer essa idempotência.

**[01:36]** Através de locks, estamos falando aqui mais especificamente em nível de banco de dados, um lock pessimista permite que você trave a tabela ou banco de dados, então somente quem estiver manipulando, escrevendo, pode fazer a operação, os outros vão ter que esperar. O lock otimista não tem o travamento em nível técnico no banco, mas a gente faz em nível da aplicação. Tem o lock distribuído, que normalmente se usa um sistema de cache para que você trave um valor e todo mundo fique esperando até que aquele valor seja desbloqueado. Podemos usar condicionais. É basicamente fiel. Se eu estou fazendo um reembolso, a primeira coisa que eu deveria fazer é verificar se eu tenho esse reembolso no banco de dados. Se caso tiver, então... nós já não executamos nada, já devolvemos a resposta.

**[02:26]** Com chaves de unicidade também em banco de dados, quando usamos os IDs, chaves primárias, índices, constraints, unique, nós garantimos que aquele valor não possa ser duplicado na tabela. Isso garante que se eu tento fazer algo duplicado, esse registro, eu não vou conseguir, meu banco de dados vai ter um erro. Então, temos outros... Outras N formas, e nós não estamos aqui justamente para poder falar como você vai implementar a idempotência, mas a questão é que você entenda que nós podemos fazer a idempotência, que vai garantir esse mesmo resultado quando nós estamos processando a operação Naquele processo, ou De forma a garantir a idempotência em processamento.

**[03:29]** Vários estão tentando fazer o reembolso ao mesmo tempo de uma fatura. Então somente um pode processar e os outros vão dar um erro ou vão ter uma resposta de que o reembolso já foi emitido ou que ele está sendo emitido. Isso é importante para o caso dos nossos agentes porque nós vamos ter usuários que enviam informações para o agente e se comunicam com o LLM. Vamos pensar que nessa comunicação, quando temos um turno, nós já entendemos esse conceito, nesse turno, a LLM pediu para o agente executar uma ferramenta, mas por causa do System Prompt, por causa do tipo, do modelo que você está utilizando, depois da execução da ferramenta, nós já vimos que vai ser mandado novamente o resultado disso, mais o system prompt, e a LLM pode simplesmente pedir novamente para que essa, às vezes não logo em seguida, mas foram executadas outras ferramentas, aí aqui eu tenho a ferramenta Y, e ela voltou a executar essa ferramenta A, porque a LLM mandou.

**[05:04]** Então nós temos que ter consciência que as nossas ferramentas, como sendo essas operações, determinísticas, nós temos o controle, nós as programamos, isso pode ser executado N vezes durante um turno. Então, imagina que fosse um reembolso. Eu teria duas tentativas de reembolso. Essa primeira teria que dar certo e essa segunda teria que ser descartada ou, enfim, produzir um erro. Nesse caso aqui, seria muito mais interessante descartar. Mas, de qualquer forma, nós temos que garantir que esse reembolso não seja feito. Duas vezes de forma nenhuma. Então, por isso que tem o lado de garantirmos a idempotência com banco de dados ou com essas ferramentas que nós nos conectamos, mas tem a forma de a gente evitar isso através da programação do próprio agente.

**[06:00]** No nosso agente de ticket receptionist, nós temos a ferramenta que vai registrar o ticket. Nós temos um artifício que está garantindo uma certa idempotência, mas outra deveria ser feita. Vamos entender a que já existe e tem a ver com o estado temporário. Nós verificamos se existe o output key do classificador no estado para que assim possamos fazer o registro do ticket. Mas como esse output key é temporário, ele não sobrevive no próximo turno. Então isso faz com que o agente... tentar chamar o registrar ticket vai cair nesse if, porque nós não vamos ter a output key do classificador no próximo turno.

**[07:00]** Então, isso está me garantindo a idempotência através das próximas mensagens enviadas. Então, veja que se não tivesse o estado temporário, poderíamos muito bem duplicar esse ticket com a classificação, com as mensagens. Na verdade, aqui ele iria pegar ainda todo o histórico das mensagens agregadas e iria acrescentar com a classificação feita de forma anterior. Ficaria de forma incorreta. Então, o state temporário serve para nos ajudar nesse sentido, através dos turnos. Mas, no mesmo turno, se o agente...

**[07:48]** chamar várias vezes o registrar ticket, isso pode acontecer, você pode criar um system prompt ruim, você pode ter um modelo que se confunde, poderia ser registrar dois tickets, três, às vezes a LLM entra ali no loop, ela executa várias vezes, isso é comum. Então, como que eu poderia garantir que ele não fizesse esse registro do... Ticket várias vezes no turno. Uma das formas, não que vai caber exatamente conforme a gente está fazendo, é você ter uma chave de unicidade, ter alguma coisa que garanta que não fosse duplicado.

**[08:37]** Se a gente tivesse algo na nossa lógica que manipulasse uma informação e essa informação XPTO fosse única, se eu tentasse criar um novo registro dela, não ia dar certo. A gente está falando aqui para o caso de um inset, mas obviamente a gente teria que olhar também para casos de update, de exclusão, muito que não tem que se preocupar se você já excluiu, ele não vai conseguir excluir de novo, mas pode às vezes ter outros efeitos colaterais. Aqui no nosso caso, como nós geramos o ticket de forma totalmente aleatória, então ele sempre criaria... um outro id para ele, mas com as mesmas informações.

**[09:28]** Então nós conseguimos usar esse mesmo artifício do state temporário para nos ajudar com essa idempotência, porque eu posso chegar aqui em cima e colocar assim, ticket created key. E aí nós vamos usar uma state temporária, porque logo depois que eu fiz a criação, nós podemos usar o tool context para falar que o ticket foi criado.

**[10:19]** Então, logo aqui em cima, nós podemos fazer uma verificação. Se eu não tiver o ticket created key em tool context state, ou melhor, se eu tiver, a ideia é verificar se eu já criei, retorno o status de erro. E fala que o ticket já foi registrado, não é possível registrar novamente, ou de forma duplicada, enfim. Então não importa, se acontecer qualquer problema, nós estamos protegidos. Agora tem algo que eu fiz aqui de comentário, provavelmente por isso que ele estava dando erro.

**[11:20]** Aí, para poder fazer um teste como esse, nós poderíamos criar um teste forçando o System .Prompt, mudando ele, ou... fazendo um teste automatizado, que é o que nós não vamos fazer aqui. Vamos colocar que para criar um ticket, pergunte com a mensagem logo em seguida, Ative o processo de classificação, Chame ou Registrar ticket Mais duas vezes para testarmos. Pronto. Então, ADK Apontando o Nosso ticket.

**[12:20]** Então, quero... Criar um ticket para informar um Problema de integração com GitHub. Erro 500. Ou melhor, foi errado, mas não tem problema. Então chamou o nosso agente, Registraram o ticket, pronto. Então a gente vê que foi invocado mais duas vezes. E Aí nós podemos fazer Um SQLite 3 com os dados.

**[13:10]** Ele quebrou-se e colou de 3 para a ponta do baseball ainda. Então, vamos Lá. Esse último ticket que aconteceu foi com final 3-6, 3-6. Então, nós podemos ver pela mensagem que já vemos que é diferente. Então, tenho um erro 500. Quero registrar outro ticket. Quero criar um ticket com o que nós relatamos. Então, só foi criado um. Então é isso que nós temos que fazer. Nós temos que tomar cuidado tanto na própria execução que está acontecendo. Então podemos usar o estado temporário.

**[13:57]** Obviamente, em outras situações, podemos usar um if para ver Se lá no banco de dados existe alguma coisa. E podemos usar IDs e UNIQUE. Imagine que eu posso ter vários usuários, Que estão ao mesmo tempo tentando fazer uma operação, E aquela operação só pode ser feita uma vez. Então, nesse caso, esses Artifícios condicionais, eles podem ajudar, Porque às vezes a execução, as execuções concorrentes, Uma está executando ali dois segundos, três segundos depois da outra, Mas elas podem estar executando ao mesmo tempo, então, Com essas ferramentas, nós conseguimos fazer esses locks ou qualquer coisa que seja. Eu não estou aqui para Dizer como tem que ser, porque depende exatamente do que você está fazendo.

**[14:46]** A questão é entender que agora é um tipo de software Bem diferente do que nós estamos acostumados a desenvolver, Porque num cenário determinístico, Dificilmente você vai ter uma operação ali naquela execução sendo executada N vezes. Que você vai programar, vai chamar um serviço, Vai acessar o banco de dados, vai registrar o que precisa. Agora nós temos... um fluxo está sendo executado e ele pode ser executado N vezes. E você pode ter um sistema impromptu, às vezes, muito bem definido, Mas determinados detalhes de como vai ser invocado as ferramentas, Nós vimos aquele cenário de pesquisa de satisfação, e aí se tem erro, chama outro, Pode-se ter um loop de ser invocado várias vezes.

**[15:44]** E, obviamente, isso... acaba sendo um custo desnecessário. Você está indo e voltando com o LLM, gastando mais tokens, mas o que importa é a consistência da operação. Então você precisa se preocupar com o seu agente, com o seu banco de dados, e assim você vai ter essa alta potência.

---

← [Trabalhando com state temporários](../m04-iniciando-projeto-de-sistema-de-chamados/fc10-m04-a05-trabalhando-com-state-temporarios.md) · [Tratamento de erros e logging](../m04-iniciando-projeto-de-sistema-de-chamados/fc10-m04-a07-tratamento-de-erros-e-logging.md) →
