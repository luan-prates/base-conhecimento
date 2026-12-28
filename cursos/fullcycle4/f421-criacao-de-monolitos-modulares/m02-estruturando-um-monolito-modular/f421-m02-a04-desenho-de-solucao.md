---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Criação de monolitos modulares"
modulo: "Estruturando um monolito modular"
aula: 4
titulo: "Desenho de solução"
duracao: "04:55"
status: transcrita
conteudo_id: 16832
video_id: "de2eba18-2ea2-4323-99e5-bd6178a7a610"
temas: []
---

# Desenho de solução

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Criação de monolitos modulares](../f421-criacao-de-monolitos-modulares.md) › [Estruturando um monolito modular](f421-m02-estruturando-um-monolito-modular.md)

← [Implementando arquitetura modular](../m02-estruturando-um-monolito-modular/f421-m02-a03-implementando-arquitetura-modular.md) · [Conceitos de comunicação](../m02-estruturando-um-monolito-modular/f421-m02-a05-conceitos-de-comunicacao.md) →

## Transcrição

**[00:00]** Olá, estamos aqui novamente. A uns vídeos anteriores eu falei sobre camadas de serviço. Mostrei uma arquitetura de uma aplicação, um fluxo de e-commerce simples. Mostrei no código, mas eu não... Eu dei algumas pistas de como fazer comunicações mais sofisticadas, mas eu não mostrei. A ideia deste conteúdo agora é mostrar como isso poderia ser feito. de forma escalável, de forma que você consiga garantir a escalabilidade da sua aplicação monolítica sem impactar o desenho da sua aplicação, ou seja, maximizar o potencial dessa aplicação monolítica através de comunicações síncronas, assíncronas, de forma sofisticada, trazendo escalabilidade, trazendo redundância, alta disponibilidade, etc. Eu tenho aqui o fluxo da aplicação de e-commerce. Eu mostrei esse fluxo de forma bem rápida, de forma alto nível. Eu incluí algumas etapas aqui, eu vou entrar já nelas, e eu demonstrei essas etapas através do Insomnia, onde nós fizemos algumas requisições para a API e vimos o comportamento da aplicação. Então, só recapitulando.

**[01:13]** Nós temos o Customer que inicia uma solicitação ao catálogo para listar os produtos e o respectivo preço. A sequência, logo a seguir, ele seleciona qual produto e a quantidade de cada produto e vai incluindo no carrinho. aquele produto, ou aqueles produtos e suas respectivas quantidades, confirma a solicitação. Ao confirmar aquela solicitação, é solicitado que o cliente faça o pagamento, onde ele informa as informações de cartão, de crédito, por exemplo. Assim que ele informa, aquela solicitação desce aqui para o módulo de pagamentos. Aquele pagamento, então, Ele entra como status pendente. Demonstrei uma forma de fazer essa comunicação de forma assíncrona, mas a ideia é a gente entrar com mais detalhe aqui, ou seja, quais outras formas que a gente pode usar, como expandir esse conceito de comunicação assíncrona. O módulo de pagamento, por sua vez, entra em contato com um provedor externo de processamento de pagamento. Aqui não foi demonstrado, obviamente, porque sai um pouco fora do escopo, A ideia é trazer um comportamento natural de uma aplicação em que ela não consegue resolver sozinha, ela precisa se comunicar com um agente externo, logo, precisa ter uma solução assíncrona em que eu consiga bloquear, travar, esperar que o processamento seja feito sem retomar aquele processamento. Assim que eu recebo, então, através do serviço externo, o faturamento, a informação de que aquele pagamento foi efetuado de fato,

**[02:55]** É o processo. E aqui eu valido se o pagamento foi feito com sucesso. Se não foi, é o melhor dizendo. Se teve falha, ele cancela aquela solicitação e aí eu preciso notificar o customer, o cliente que está fazendo a compra, de alguma forma. Esse foi com sucesso, e aqui eu já fiz um ajuste no desenho de solução. Esse foi com sucesso. Ele embarca aquela mercadoria para envio para o cliente. Obviamente, esse processo de embarque da mercadoria é muito mais complexo e envolve várias etapas, como empacotamento, a postagem desse conteúdo que o cliente adquiriu, desses bens que o cliente adquiriu, para o agente que vai, de fato, fazer o transporte dessa mercadoria. Tem o tracking dessa mercadoria por parte do cliente. Aqui, apenas para simplificar mesmo.

**[03:55]** E ao mesmo tempo, o que mudou dessa jornada? Ao mesmo tempo que esse embarque é feito, eu preciso ter uma atualização do meu inventário, do estoque. E aqui eu deixei em aberto que esse processo pode ser ativo a partir do momento que é feito o transporte, enfim, eu preciso diminuir o meu estoque em relação àquela quantidade de produtos que foram adquiridos. e aí atualizar esse estoque com o demand, ou, de forma escredulada, ou seja, periodicamente, eu passo uma inspeção no meu estoque, valido se ele está abaixo do mínimo apropriado, e aí mando uma notificação para o time responsável reabastecer o estoque.

**[04:41]** Novamente, pode ser de uma forma reativa, mediante a compra, ou pode ser de forma periódica. Vamos falar dessas opções aqui, dessas técnicas, neste conteúdo.

---

← [Implementando arquitetura modular](../m02-estruturando-um-monolito-modular/f421-m02-a03-implementando-arquitetura-modular.md) · [Conceitos de comunicação](../m02-estruturando-um-monolito-modular/f421-m02-a05-conceitos-de-comunicacao.md) →
