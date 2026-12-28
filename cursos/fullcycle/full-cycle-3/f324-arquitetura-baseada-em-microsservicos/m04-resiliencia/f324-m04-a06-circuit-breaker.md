---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Resiliência"
aula: 6
titulo: "Circuit breaker"
duracao: "06:14"
status: transcrita
conteudo_id: 9076
video_id: "6df8c9a2-a512-40d3-b66c-cce94ed4af1b"
temas: []
---

# Circuit breaker

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Resiliência](f324-m04-resiliencia.md)

← [Rate limiting](../m04-resiliencia/f324-m04-a05-rate-limiting.md) · [API Gateway](../m04-resiliencia/f324-m04-a07-api-gateway.md) →

## Transcrição

**[00:00]** Bom, meu povo, chegou a hora do Circuit Breaker, um dos mecanismos e estratégias extremamente importantes para você também chegar naquele ponto, proteger e ser protegido. O que é o tal do Circuit Breaker? Vamos lá! O Circuit Breaker protege o sistema, fazendo com que as requisições feitas para ele sejam negadas. O que acontece, galera? Todas as vezes que você vai mandar uma requisição para algum sistema, você pode começar a verificar se aquele sistema está conseguindo responder para você.

**[00:49]** Esse é o grande ponto, e esse é o ponto mais sensível que você tem que se ligar. Então o que acontece? Para isso, você pode trabalhar com algo que a gente chama de Circuit Breaker. A grande sacada do Circuit Breaker é o seguinte, você tem algo que a gente chama de circuito fechado, ou seja, as requisições chegam normalmente. Imagina que você aqui é um cabo de energia, e daí o circuito está fechado e vai chegar aqui até uma lâmpada, por exemplo. Então as requisições chegam normalmente. A gente tem uma outra situação, que é o circuito aberto.

**[01:36]** Vamos imaginar que a gente mandou um monte de requisição e a gente começou a perceber que aquele sistema não responde, ou ele está retornando o erro 500. Então o que a gente faz? Ao invés de continuar mandando a requisição, a gente abre o circuito. E quando a gente abre esse circuito, as requisições param, porque a gente abriu esse circuito. Então a gente começa a proteger o outro sistema e a se proteger também para a gente não ficar gastando tempo com isso. Porém o que acontece? A gente tem também um outro status do Circuit Breaker, que a gente chama de meio aberto, ou half open.

**[02:26]** O que acontece? Ele permite uma quantidade limitada de requisições para verificação se o sistema tem condições de voltar ao ar integralmente. Então o que significa? Uma vez que a gente abriu o sistema e a gente parou de mandar de requisição para ele, depois de um certo tempo, o que a gente vai fazer? A gente vai mandar somente algumas requisições, somente para ver se aquele cara voltou. Se ele não voltou, opa, estou esperando aqui, o circuito está aberto. Agora o que acontece? Estou meio aberto novamente, mandei algumas requisições, estou vendo que o sistema está no ar, opa, fecho o circuito e começo a mandar as requisições normalmente, porque eu sei que o sistema voltou.

**[03:21]** Galera, isso aí é um recurso extremamente importante e de fácil implementação. Porém, contudo, todavia, entretanto, existe uma certa polêmica nos dias de hoje em relação a muitas dessas histórias de Rate Limiting Circuit Breaker e etc. Que é o seguinte, quando você vai trabalhar com Circuit Breaker, normalmente quem faz a implementação disso é o Dev, é o desenvolvedor, é a desenvolvedora. E o que acontece no meio de toda essa história, o desenvolvedor e a desenvolvedora, quando eles fazem a implementação, eles gastam tempo, eles têm que ir atrás de bibliotecas e tudo mais, e normalmente eles fazem o que?

**[04:16]** Eles escolhem quantas requisições eles vão mandar para o meio aberto, eles escolhem quando abrir ou fechar o circuito para continuar a mandar ou não a requisição. Agora, se você pensar bem, o desenvolvedor só tem acesso, muitas vezes, àquele microserviço. Ele não tem uma visão geral de todos os microserviços. Agora o grande ponto aqui é o seguinte, será que é responsabilidade dele fazer todas essas parametrizações? Será que é de responsabilidade dele ficar implementando esses tipos de coisa? Então é por conta disso que hoje em dia a gente tem recursos como o Service Mesh, a gente vai falar disso, que conseguem implementar Rate Limiting Circuit Breaker, onde o desenvolvedor ele não tem que pensar em nada disso, pensar apenas em desenvolver, pensar na solução em si, do que ficar pensando nesses pontos de resiliência, porque a Service Mesh ela vai resolver alguns desses problemas.

**[05:25]** Então isso aí que a gente tem que levar em consideração, obviamente nem todas as empresas nos dias de hoje conseguem fazer implementação de Service Mesh ou coisas desse tipo, mas é de se pensar realmente, de quem é essa responsabilidade, de como que isso funciona, de quanto tempo você vai perder para desenvolver, será que se a parametrização que o desenvolvedor está fazendo está correta ou não? De uma forma ou de outra, você tem que entender o que é o Circuit Breaker e você vai ter que saber implementar e etc, obviamente tudo o que a gente está falando aqui a gente vai ter alguns exemplos e coisas desse tipo para a gente prestar bem atenção como tudo isso aqui funciona. Beleza? Um grande abraço para você, tudo de bom e até o nosso próximo vídeo.

---

← [Rate limiting](../m04-resiliencia/f324-m04-a05-rate-limiting.md) · [API Gateway](../m04-resiliencia/f324-m04-a07-api-gateway.md) →
