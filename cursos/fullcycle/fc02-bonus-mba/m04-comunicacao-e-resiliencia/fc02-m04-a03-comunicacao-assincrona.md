---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Bônus MBA"
modulo: "Comunicação e resiliência"
aula: 3
titulo: "Comunicação assíncrona"
duracao: "05:29"
status: transcrita
conteudo_id: 15394
video_id: "94bb1ee7-f8cf-4769-b00c-2fb09238d40e"
temas: []
---

# Comunicação assíncrona

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Bônus MBA](../fc02-bonus-mba.md) › [Comunicação e resiliência](fc02-m04-comunicacao-e-resiliencia.md)

← [Comunicação síncrona VS Comunicação assíncrona](../m04-comunicacao-e-resiliencia/fc02-m04-a02-comunicacao-sincrona-vs-comunicacao-assincrona.md) · [REST, gRPC e GraphQL](../m04-comunicacao-e-resiliencia/fc02-m04-a04-rest-grpc-e-graphql.md) →

## Resumo da plataforma

### Garantia de enfileiramento e preservação da intenção
Comunicação assíncrona ganha força quando o objetivo principal não é concluir tudo no mesmo instante, mas garantir que a operação não seja perdida. A garantia central aqui não é “resultado imediato”, e sim “a mensagem foi aceita e registrada para processamento”. Isso preserva a intenção da operação mesmo quando uma dependência está temporariamente indisponível. Retomando o cenário da compra online, a venda pode continuar existindo como intenção válida mesmo se o sistema de cartão estiver fora do ar naquele momento.

### O que a fila realmente garante
Enfileirar não significa que o processamento já aconteceu; significa que existe um mecanismo para manter a solicitação pendente até que ela possa ser tratada. Essa distinção é importante porque evita confundir confirmação de recebimento com confirmação de sucesso. Quando a loja registra a tentativa de compra e processa depois, ela protege a transação contra perda imediata. Só depois vem a resposta de negócio, como aprovação do pagamento ou solicitação de troca do cartão.

### Demora como custo do assincronismo
A principal contrapartida do assincronismo é o atraso entre registrar a intenção e conhecer o resultado final. Esse atraso pode ser aceitável ou não, e a resposta depende do impacto no negócio, não de preferência técnica. No exemplo de uma operação como a da Amazon, faz sentido mostrar que o pedido foi recebido e confirmar o pagamento depois. Em outros contextos, esperar degrada a experiência ou impede a continuidade da ação.

### Quando o resultado precisa sair na hora
Há cenários em que a decisão precisa acontecer imediatamente porque o usuário depende dela para agir naquele instante. Nesses casos, o sincronismo continua necessário como mecanismo de arbitragem imediata. Se o pagamento precisa ser validado na hora para que a pessoa corrija o cartão sem sair do fluxo, adiar a resposta transfere custo para a experiência e pode reduzir conversão. A escolha, portanto, não é entre “tecnologia moderna” e “tecnologia antiga”, mas entre tipos diferentes de necessidade operacional.

### Limites do assíncrono em recursos únicos
O assincronismo encontra um limite importante quando múltiplos consumidores disputam um recurso que só pode ser alocado uma vez. Nessa situação, preservar apenas a intenção não basta, porque o sistema precisa decidir agora quem ficou com o recurso. Se a confirmação vier tarde demais, o usuário pode perder a opção desejada e também as alternativas que existiam no momento da tentativa. O problema deixa de ser apenas entrega de mensagem e passa a ser arbitragem concorrente sobre unicidade.

### Unicidade de recurso e concorrência
Retomando o cenário do ingresso, um assento específico não pode ser vendido duas vezes. O sistema precisa verificar disponibilidade e reservar ou negar aquele lugar no mesmo fluxo em que a solicitação acontece. Esse comportamento exige sincronismo não por hábito, mas porque existe uma restrição real de unicidade de recurso. Quando a decisão é adiada, a concorrência continua acontecendo e a resposta perde valor de negócio.

### Sincronismo como arbitragem imediata
Sincronismo, nesse contexto, funciona como a forma de encerrar a disputa no momento da requisição. Ele permite responder imediatamente se o recurso foi concedido, evitando ambiguidade sobre o estado da operação. Isso é diferente de usar sincronismo para tudo: aqui ele aparece como ferramenta específica para cenários em que a decisão não pode esperar. O critério é a necessidade de resolver a competição por um recurso único no ato.

### Arquitetura híbrida
Sistemas reais raramente são inteiramente síncronos ou inteiramente assíncronos. A composição mais comum é híbrida: partes do fluxo exigem arbitragem imediata, enquanto outras podem ser desacopladas e processadas depois. No domínio de ingressos, por exemplo, a reserva do assento tende a ser síncrona, mas notificações, confirmações secundárias e etapas não críticas podem seguir de forma assíncrona. Essa combinação existe porque requisitos diferentes convivem dentro do mesmo sistema.

### Critério de decisão arquitetural
A decisão entre sincronismo e assincronismo precisa partir das consequências de negócio de esperar, perder ou arbitrar tarde demais. Quando o mais importante é não perder a operação, a fila preserva a intenção. Quando o mais importante é decidir imediatamente sobre um recurso escasso ou único, o sincronismo se torna obrigatório. O desenho correto surge ao separar claramente o que precisa de resposta agora do que só precisa de garantia de processamento.

## Transcrição

**[00:00]** No vídeo anterior a gente falou um pouco mais sobre comunicação síncrona do que assíncrona. A comunicação assíncrona é uma das comunicações mais inteligentes que a gente pode ter, porque ela faz parte já da nossa vida. Eu vou no supermercado, eu pego uma fila. Eu estou indo num parque para andar naquele brinquedo, eu pego uma fila. Então, a gente, né, o ser humano, de forma geral, por padrão, ele já se acostumou, né, a, em diversas situações, ele não ter o resultado daquilo na hora que ele quer, né? Então, ou eu entro numa fila pra passar num caixa, ou eu mando um e-mail e eu sei que eu mandei o e-mail e não necessariamente aquela pessoa tá olhando a caixa de e-mail naquele momento, tá?

**[00:50]** Mas eu tenho algumas garantias aí nesse caso. Qual é a nossa primeira garantia, tá? A primeira garantia que eu tenho aqui nesse tipo de caso é a seguinte, de que a mensagem, ela foi enviada. Então, eu consigo garantir que a minha solicitação de corrida foi feita. Eu consigo garantir que o e-mail que eu enviei, ele foi enviado em que algum momento a pessoa, né? Hopefully, né? Ela responda isso aqui pra gente. Então, quando a gente tá falando em casos desse tipo, o que que acontece aqui?

**[01:37]** Eu garanto que aquela loja virtual, que mesmo no momento que eu tava fazendo aquela minha compra, se o sistema de cartão de crédito estivesse fora do ar, eu ainda não perderia a venda, porque eu enviaria os dados, quando o sistema estivesse no ar, o que que iria acontecer? Ele iria processar e depois mandar uma push notification, um e-mail pro cara falando ó, a compra realmente foi aprovada, e se não, olha, não foi aprovada, clique aqui e mude sua forma de pagamento. É como a Amazon aqui nos Estados Unidos funciona. Algumas lojas virtuais já trabalham... ...fazendo, eles enfileram e garantem que as transações não vão ser perdidas. Então, a gente consegue garantir que a mensagem, nesse caso, foi enviada.

**[02:27]** Por outro lado, a gente tem algo que é chamado de demora. Isso aqui, dependendo da situação, pode demorar. Por isso que isso tem que ser uma análise de negócio do que é aceitável ou não. Para uma Amazon da vida, é aceitável para eles eu mandar o cartão de crédito e não aparecer compra aprovada na hora. Aparece que minha ordem foi enviada e depois aparece compra aprovada. Caso não for aprovada, a pessoa entra depois e troca o cartão. Talvez para aquela loja que não tenha tanto acesso, ele prefira, eu vou fazer de forma assíncrona, a pessoa recebe a mensagem de cara que foi aprovada, se não for, ele troca o cartão na hora. Aí, isso aí vai depender de decisões de negócio.

**[03:19]** Existem decisões que não tem como, dependendo da situação, ela ser feita apenas de forma assíncrona. Por exemplo, eu estou dando um chute aqui. Na hora que eu vou comprar um ingresso para um show, aquele ingresso naquele lugar é único, não tem como comprar dois. Então, se eu mando tudo isso funcionar de forma assíncrona, eu só vou ter certeza que a pessoa conseguiu aquele lugar ou não depois de um tempo, mas quando esse tempo passou, outras pessoas já possam ter escolhido outros lugares e aquela pessoa que pensou que contratou aquele lugar, ela acaba não pegando o que ela queria e ainda perdendo outras possibilidades. Então, nesse caso, talvez a operação síncrona seja meio que obrigatória, inclusive para resolver problemas ali de concorrência. Então, nem todos os casos para a gente, a comunicação assíncrona, ela vai funcionar. E é essa clareza que a gente precisa ter na hora que a gente vai desenvolver qualquer tipo de sistema. Eu dei o exemplo do ingresso, isso não significa que tem partes do sistema do ingresso que não seja assíncrona.

**[04:31]** A realidade, galera, é que quando a gente desenvolve sistemas, e ainda mais sistemas grandes, raramente nesse sistema vai ter ou só parte síncrona ou só parte assíncrona. Normalmente é uma parte híbrida. Tem partes que eu preciso de ser assíncrono. Tem partes que eu preciso de sincronismo. O grande ponto é que você tem que ter na sua cabeça quais são vantagens e desvantagens, quais são os contextos de cada coisa. Beleza? Então, isso aqui só foi pra, como se diz a gente balancear os conhecimentos aqui de todo mundo que tá chegando, eu acredito que você, né, e muitas outras pessoas já saibam disso, você já é um desenvolvedor sênior pelo menos, então você já deveria saber disso de uma forma geral, mas vale a pena apenas pra gente nivelar e garantir que tá todo mundo falando a mesma língua

---

← [Comunicação síncrona VS Comunicação assíncrona](../m04-comunicacao-e-resiliencia/fc02-m04-a02-comunicacao-sincrona-vs-comunicacao-assincrona.md) · [REST, gRPC e GraphQL](../m04-comunicacao-e-resiliencia/fc02-m04-a04-rest-grpc-e-graphql.md) →
