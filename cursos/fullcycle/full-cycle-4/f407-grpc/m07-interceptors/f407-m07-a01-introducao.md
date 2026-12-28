---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "gRPC"
modulo: "Interceptors"
aula: 1
titulo: "Introdução"
duracao: "05:32"
status: transcrita
conteudo_id: 15820
video_id: "3086c5c7-c51e-4248-aca1-01a43516b972"
temas: []
---

# Introdução

[Full Cycle 4.0](../../00-full-cycle-4.md) › [gRPC](../f407-grpc.md) › [Interceptors](f407-m07-interceptors.md)

← [Politica de Retry](../m06-retries/f407-m06-a03-politica-de-retry.md) · [Interceptors - Server-side](../m07-interceptors/f407-m07-a02-interceptors-server-side.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam muito bem-vindos a mais um módulo aqui do nosso curso, onde nós falaremos sobre os interceptors. Caso você já tenha trabalhado com APIs REST, muito provavelmente você já precisou criar um interceptor. Talvez você não conheça por esse nome, talvez você conheça como sendo um middleware ou um filtro, porém a ideia é exatamente a mesma. Nós utilizamos o interceptor quando nós temos uma determinada lógica que não se aplica exclusivamente a um determinado método. Nós queremos uma lógica que ela seja global, que ela se aplique a todos os métodos da nossa aplicação ou então pelo menos a maioria dos nossos métodos. Nós podemos aqui dar como exemplo quando nós queremos fazer manipulação de meta data. quando nós queremos fazer manipulação de meta data. Eu ainda não expliquei para vocês, mas nós conseguimos enviar informações através dos cabeçalhos das nossas chamadas, uma vez que nós estamos utilizando o protocolo HTTP versão 2.

**[00:54]** Nós temos a opção de enviar cabeçalhos. Na verdade, nós vimos isso quando nós falamos sobre a parte de erros, de manipulação de erros. Nós temos o Reacher Error Model e essas informações de erro, elas vêm ali no cabeçalho ou nos trailers da nossa requisição. Então, quando nós queremos acessar esses headers, fazer qualquer tratativa com esses headers, seja do lado do client ou do lado do server, nós podemos utilizar os interceptors, porque nós não queremos ter essa lógica replicada em cada um dos nossos métodos. Uma vez que nós teremos muita repetição, nós teremos também o risco de quando nós criarmos um novo método, nós esquecermos de adicionar essa lógica, portanto nós fazemos essa tratativa de forma global. Um outro exemplo que nós temos é para a parte de log, se nós quisermos logar todas as nossas requisições, log, se nós quisermos logar todas as nossas requisições, por exemplo, nós podemos colocar um interceptor e quando nós criarmos novos métodos, modificarmos os métodos existentes, excluirmos métodos, nós não precisamos alterar os interceptors.

**[01:56]** Esses interceptors vão continuar funcionando exatamente da mesma forma e a lógica da sua aplicação vai continuar a mesma. Nós temos aqui a parte de cache, também podemos criar cache tanto do lado do server quanto do lado do client, na verdade para todos os interceptors que eu vou mencionar aqui, nós podemos criar do lado do server ou do client. Temos a opção também de criar interceptors de métrica, bastante utilizado, de autenticação e também de autorização. Não são somente esses use cases, tá? Qualquer cenário em que você precisar adicionar uma lógica que se aplica a todos os seus métodos, você pode criar um interceptor para isso, certo? Bom, uma coisa que nós precisamos nos atentar é em relação a ordem que nós definimos esses interceptors, já que nós podemos ter vários interceptors na nossa aplicação.

**[02:43]** Não precisamos nos limitar a um único interceptor. Vamos dar aqui o exemplo de uma aplicação do lado do client, onde nós queremos criar um interceptor para cache. Então, quando nós enviamos ou estabelecemos uma chamada com o server, caso nós já tenhamos aquela informação para aquela chamada no cache, nós não queremos de fato enviar a mensagem para o server, nós queremos simplesmente receber a resposta que está em cache. Então nós podemos ter um interceptor para isso. Caso nós não tenhamos aquela informação em cache, nós vamos passar aqui por interceptor de log, que simplesmente faz o log daquela requisição, daquela mensagem, então envia através da rede. Mas observe que caso a gente não tenha informação em cache, nós não iremos logar a nossa mensagem.

**[03:32]** A mensagem será logada somente quando nós não temos a mensagem em cache. Beleza? Talvez esse seja o comportamento que você queira para a sua aplicação. Agora, se você quiser que todas as mensagens sejam logadas independente se elas estão em cache ou não você pode simplesmente inverter a Lord a ordem dos seus interceptores você primeiro coloca o seu interceptor de log e depois interceptor de cache e assim todas as mensagens serão logadas caso haja mensagem aqui em cache a mensagem será retornada para sua aplicação para o seu render caso não haja a mensagem queixa a mensagem ela será enviada através da rede para o server nós podemos também ter interceptores do lado do server como eu já mencionei nesse caso o nosso fluxo começa aqui com a rede já que nós vamos receber a mensagem da rede primeiro, nós podemos ter aqui um interceptor de authentication ou de authorization, autenticação ou autorização, caso seja autenticado ou autorizado, até está incorreto aqui, deveria ser autenticado, mas considere aqui como sendo autenticado, então nós passamos por um interceptor de métricas e por um interceptor de application, certo?

**[04:47]** Então a ordem aqui também é muito importante. Caso o usuário não esteja autenticado, aquela chamada não esteja autenticada, as métricas não serão colhidas, porque uma vez que a chamada esteja não autenticada, um erro será retornado imediatamente, os próximos interceptors não serão chamados e a mensagem também nunca vai chegar até a aplicação. Então é preciso que isso fique bem claro, essa lógica aqui fique bem clara na hora que nós estivermos definindo os nossos interceptors. Nós desenvolvemos os interceptors, então nós precisamos colocá-los na ordem correta. Eu creio que tudo ficará mais claro quando nós tivermos alguns exemplos e nós começaremos a trabalhar nesses exemplos nas próximas aulas. Vejo você lá!

---

← [Politica de Retry](../m06-retries/f407-m06-a03-politica-de-retry.md) · [Interceptors - Server-side](../m07-interceptors/f407-m07-a02-interceptors-server-side.md) →
