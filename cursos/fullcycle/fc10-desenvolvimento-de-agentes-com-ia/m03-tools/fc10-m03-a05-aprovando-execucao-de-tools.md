---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Tools"
aula: 5
titulo: "Aprovando Execução de Tools"
duracao: "20:42"
status: transcrita
conteudo_id: 18102
video_id: "eb724624-b58e-4ed1-aaab-3f2ff97f5dff"
temas: []
---

# Aprovando Execução de Tools

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Tools](fc10-m03-tools.md)

← [Rodando Agentes com Adk Web](../m03-tools/fc10-m03-a04-rodando-agentes-com-adk-web.md) · [Introdução ao sistema de chamados com agentes de IA](../m04-iniciando-projeto-de-sistema-de-chamados/fc10-m04-a01-introducao-ao-sistema-de-chamados-com-agentes-de.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos falar sobre Tool Confirmation ou aprovação de execução das tools. Continuando com o nosso agente operador de conta, eu criei mais uma tool de cancelar assinatura e ela está listada aqui. Então, agora esse agente tem duas tools. Olhando para a tool, estamos seguindo as boas práticas. Um nome sugestivo, parâmetros. Desnormalizados, na verdade só temos um. O retorno, que inclusive a gente não colocou o retorno aqui em cima. Sempre ele vai retornar um dicionário, mas é relevante deixar isso claro.

**[00:46]** Temos o docstring falando do parâmetro recebido e também do retorno. E aqui um pequeno dicionário com uma assinatura apenas para simbolizar a nossa operação. Então ele vai lá, pesquisa a assinatura e muda ela para cancelada. Obviamente, eu nem vou testar isso aqui, porque isso aqui está bem óbvio. Mas, vão ter situações em que, apesar da tool estar disponível, não significa que o agente vai sair executando ela de qualquer forma. Pode ser que seja perigoso executar essa ação, teria que ter uma confirmação do usuário, como esse cancelar assinatura pode desencadear uma série de problemas que o próprio usuário cancelou por acidente.

**[01:43]** Isso é muito comum. Então, nós podemos colocar uma trava nessa tool para que o usuário faça uma confirmação. E a confirmação não é somente a aprovação de sim ou não. Nós podemos... pedir uma informação específica que seja necessária depois que ele fez essa confirmação. Você confirmou, eu preciso disso aqui para poder efetuar essa operação. Então, isso aqui eu acho fantástico correlacionando com o agente de app de codificação, que você com certeza está trabalhando com qualquer um, Cloud Code ou qualquer um desses. Você já percebeu que quando você não está no modo Bypass Permission, ou esse Auto Mode aqui do Cloud Code, ele pede um Yes para poder fazer uma chamada usando um MCP ou algo assim?

**[02:41]** É justamente esse mesmo conceito. Então nós estamos vendo isso com o ADK, mas isso vale de forma geral para qualquer tipo de agente de IA. Vamos programar essa confirmação. Então, de googleadk.com. tools.functionTool. Vamos importar o functionTool. Toda tool, na verdade, vai acabar sendo esse tipo de functionTool. Inclusive tinha sido invocado o warning, ele está sendo manipulado por trás. Então nós vamos colocar essa functionTool envolvendo o cancelar assinatura exatamente dessa forma. Passamos a tool como primeiro parâmetro e o require_confirmation.

**[03:28]** Se eu quero habilitar ou não. Então, já colocando o true, ele só vai executar essa tool se o usuário confirmar. Primeiro, vamos executar quando é cá run. Vamos pedir, quero cancelar minha assinatura. Ele vai pedir o ID do cliente. Vamos fornecer. Aí ele mostra que carregou esse recurso de tool confirmation. Então... o agente é pausado esperando o input do usuário. Veja, o agente recebeu a solicitação e foi para executar a tool, mas ele não conseguiu. Então, ele teve que parar o processo no meio, esperando para que o usuário dê essa confirmação.

**[04:22]** E essa parada é uma parada para que ele continue de onde ele parou quando o usuário der uma resposta. Então ele mostra aqui esse HITL, isso aqui é um símbolo que é um acrônimo para Human In The Loop, que é o ser humano no meio do processo. Isso aqui não é um processo que vai rodar totalmente autônomo, porque precisa de interferência de um ser humano, ele precisa aprovar. Então guarde isso aqui. Então ele está mostrando uma mensagem em relação a essa tool. Por favor, aprove ou rejeite, atue, cancele e tal.

**[05:07]** Então, vamos responder aqui com o Yes. Com certeza, a assinatura foi cancelada com sucesso. Sinto muito por não ter você conosco. Isso aqui ele acabou, por causa do ser cordial aqui, né? Ser cordial e direto, ele acabou colocando isso. Vamos para o ADK Web, então, que eu só vou rodar o operador conta. Então, agora, ao... fazer o lockout na porta 8000, ele só vai mostrar o operador conta. Então vamos, quero cancelar minha assinatura, ele vai pedir client ID, então veja que agora eu tenho duas tools que elas já são, nós já vimos que isso já foi enviado para a LLM, ele conhece essas duas tools.

**[06:00]** Ao enviar isso aqui, a LLM vai dar a recomendação de executar. cancelar a assinatura. Porém, quando a gente vai executar, tem a trava. Vamos pegar esse evento aqui e fazer o stack trace dele. Então nós tentamos invocar, obviamente não vai ser possível, dado o evento que nós temos, que é esse ADK Request Confirmation, não tem outras informações. Nós vamos ter apenas...

**[06:58]** uma parte na mensagem que vai registrar essa confirmação da tool. Então, foi retornado para o front-end para ele mostrar essa mensagenzinha aqui, tem como personalizar isso. Então, aqui eu dou a aprovação, pronto. Nós vamos ver que ele invocou a tool nesse processo. Então, é como se a gente tivesse aqui uma função intermediária, um middle, um firewall, bloqueando. E aí ele pausa e permite que nós continuemos. Este comportamento que nós vimos é o comportamento mais básico para ter segurança na execução de uma tool.

**[07:47]** Agora vamos avançar um pouco mais. Com esse require confirmation, nós conseguimos passar também uma função. Veja que ele pode receber apenas um booleano ou uma função que a torna um booleano, se vai aprovar ou não. Então nós poderíamos criar uma função, vamos dar um exemplo aqui, uma função de verificar valor assinatura. Então além do client ID, poderíamos receber o valor que é o float. Então, caso nós verifiquemos se o valor for menor que 100, então ele vai retornar falso. Então poderíamos colocar esse verificar assinatura aqui.

**[08:59]** Ele vai retornar um boolean. Agora, por que ele está chiando aqui? Às vezes ele demora um pouquinho para sumir. Na verdade, o problema é exatamente porque a função tem que ser definida antes, não pode ser depois aqui do agente, porque senão ela precisa existir antes. Para esse caso, eu precisaria também... usar esse valor, tudo que eu tenho como parâmetro numa tool, aqui nessa função também eu recebo. Então, dessa forma, eu conseguiria já ter uma aprovação direta se o valor é menor que 100 e pedir uma aprovação do usuário se o valor for maior que 100.

**[09:52]** Eu posso criar, a ideia aqui é criar qualquer lógica. Obviamente, isso não faz sentido com a tool, porque nós só vamos saber o valor da assinatura uma vez que a gente consiga consultá-la. Mas se você já tem o dado de alguma forma, você já consegue ter um condicional para falar se fica dinâmico, porque ele pode pedir a confirmação ou não. Mas a gente vai deixar isso aqui comentado e o comportamento disso aqui duplicado eu vou manter como true. Mas mesmo assim, colocando um condicional, ele vai continuar mostrando essa mensagem padrão, que muitas vezes não vai ser legal.

**[10:49]** Nós precisamos formatar. Tudo bem que às vezes eu posso ter um front-end que ele pega, entende o que o agente está enviando e faz a formatação, mas seria interessante que o agente já organizasse isso para a gente. Então, você pode fazer o comportamento desse tool confirmation. De forma totalmente manual. Então, muda totalmente a forma de trabalhar, porque você vai precisar fazer a sua interseção aqui na tool. Então, vamos deixar isso aqui comentado. Vou colocar o cancelar assinatura. E aí nós vamos receber mais um parâmetro aqui que vai ser o tool context, que é o contexto da tool. Ele vai ser do tipo Tool Context. Nós vamos importar aqui em cima from google .adk .tools .toolContext toolContext.

**[12:00]** Através dessa variável, que ela é sempre passada, a gente usa o que quiser. Nós conseguimos acessar várias informações do agente, muitas coisas podem ser relevantes para a nossa execução. Mas nós temos aqui a tool Imagine que essa tool está sendo executada pela primeira vez. Esse tool confirmation pode existir ou não. No caso da primeira vez, não vai existir. Então, ele vai ser None. Então, se tool context.ponto.toolConfirmation is None, que é assim que faz, não tem igual a igual, a gente não faz dessa forma, com o None.

**[12:53]** Então, eu sei que eu tenho que pedir a confirmação. Então nós vamos chamar toolContext.requestConfirmation, passando o hint que vai ser a mensagem que vai aparecer lá para o usuário. Eu vou até deixar essa mensagem que a IA já me ajudou, bom, que eu não tenho que digitar. E aqui eu retorno o resultado. Lembra do que nós havíamos falado sobre ter um dicionário também sugestivo? Nós já vimos se... não retornar um dicionário, ele vai acabar colocando um result. Eu costumo fazer assim nas minhas aplicações. Eu coloco um status com...

**[13:41]** Aqui eu estou colocando no português para poder ficar mais fácil. Então, colocaria um aguardando, um waiting, confirmation, enfim, aguardando confirmação. Assim, em uma forma mais simples possível. Então aqui ele já vai retornar, ele vai quebrar o comportamento. Mas como eu já fiz o encaixe disso aqui, ele pausa e retorna. Então nós estamos tendo controle totalmente manual. Mas acontece que quando o usuário fizer a aprovação, então eu vou olhar se o toContext.toConfirmation .confirmed, esse aqui que vai ser o yes ou o no, Ou seja, se eu não aprovei, então coloco não cancelado ou qualquer outra coisa no status.

**[14:45]** Ele poderia colocar uma mensagem associada a isso. Então cancelamento do usuário, ou melhor, cancelamento não confirmado. Enfim. Então veja esse bloco. É um bloco simples, mas agora nós temos controle. E não é só a questão de definir. um comportamento para personalizar a mensagem. Mas imaginando que você tem uma tool mais complexa, dependendo do que acontece ali dentro, você pode escolher o momento de ativar essa confirmação ou não, dependendo de uma situação. Algo que o Function Tool não permite, nem com o Require Confirmation.

**[15:30]** Ele sempre é uma trava antes da execução da tool. Então aqui nós temos... Total controle. Onde for necessário, eu consigo encaixar essa lógica. Vamos testar no ADK Web. Então, quero cancelar minha assinatura. Cliente 123. Então, eu invoco o API e aqui está a nossa mensagem personalizada. Então, eu vou marcar, confirmar e submeter. Pronto. A assinatura foi cancelada com sucesso. Nós podemos ver aqui em Tracing. Veja só o que eu vou fazer. Vou colocar o mouse. clicando aqui no Invocation ID, exatamente quando ele vai executar a tool, pedir a confirmação e depois nós vamos dar a confirmação e ele vai executar novamente fazendo o cancelamento.

**[16:27]** Aqui na parte de Spans, que é cada etapa que vai acontecendo, nós podemos voltar um pouquinho. Então aqui eu vejo o Execute Tool do Cancelar Assinatura, em que a resposta vai ser o Aguardando Confirmação. Então aqui é exatamente quando ele não conseguiu continuar o processo. Então ele chama o call LLM e aqui embaixo nós vamos ver que isso também virou contexto. Então nas partes da mensagem vai acabar sendo acrescentado lá que está aguardando confirmação. Aí foi gerado o conteúdo pelo LLM, aí agora vem o invocation ID, aí ele vai invocar...

**[17:24]** o cancelamento, que agora sim está cancelado. Isso aqui parece estranho porque o ADK Request Confirmation está aqui embaixo, mas colocando em eventos, obviamente ele está antes da chamada novamente que é feita na tool. Aqui eu consigo clicar nesse botão limpando e aí nós temos os dados aqui envolvidos. Isso aqui foi a... Mensagem enviada pelo usuário. Obviamente uma mensagem mais estruturada para simbolizar essa confirmação que aconteceu, porque ele envia ali um confirmar igual a true.

**[18:13]** E nós podemos fazer ainda outros comportamentos. Vamos supor que fosse necessário uma senha para poder fazer essa confirmação. Então a gente poderia colocar assim, se... senha, é diferente de senha secreta, então aqui quando eu peço autorização dele, eu posso também pedir mais informações. Então no payload, eu posso acrescentar que além do client ID, que obviamente eu preciso dessa informação, eu preciso da senha, que eu não sei. Essa senha vai ser passada pelo usuário.

**[19:07]** Então agora vamos rodar novamente. Então, quero cancelar minha assinatura. Vai pedir o ID. Aí, tá vendo? Para confirmar o cancelamento, por favor, poderia me fornecer sua senha? Então, senha, como é que foi definido? Senha secreta. Foi quando a escola contraiu. Então, senha secreta. Então, o cancelamento foi...

**[20:01]** Iniciado, então eu tenho aqui como se fosse duas confirmações, nós podemos fornecer quaisquer informações relevantes. Pronto, a assinatura foi cancelada. Então aqui no payload eu posso exigir qualquer informação e aqui eu passo um valor default. Então isso aqui é muito poderoso, porque eu posso encaixar em qualquer lugar, pedir informações, validar essas informações de qualquer forma, e nesse caso aqui seria importante colocar também a docstring relativa a isso

---

← [Rodando Agentes com Adk Web](../m03-tools/fc10-m03-a04-rodando-agentes-com-adk-web.md) · [Introdução ao sistema de chamados com agentes de IA](../m04-iniciando-projeto-de-sistema-de-chamados/fc10-m04-a01-introducao-ao-sistema-de-chamados-com-agentes-de.md) →
