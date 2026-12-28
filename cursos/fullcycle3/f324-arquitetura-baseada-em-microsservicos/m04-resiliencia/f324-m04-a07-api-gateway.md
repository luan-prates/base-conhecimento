---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Resiliência"
aula: 7
titulo: "API Gateway"
duracao: "08:34"
status: transcrita
conteudo_id: 9077
video_id: "1b85ada7-fd55-4e22-8a84-c056891d9793"
temas: []
---

# API Gateway

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Resiliência](f324-m04-resiliencia.md)

← [Circuit breaker](../m04-resiliencia/f324-m04-a06-circuit-breaker.md) · [Service Mesh](../m04-resiliencia/f324-m04-a08-service-mesh.md) →

## Transcrição

**[00:00]** Bom pessoal, agora chegou a hora de a gente falar algo extremamente importante e que inclusive gera muita curiosidade aí entre muitos devs, que é referente a parte da API Gateway. API Gateway é algo extremamente estratégico e importante para a gente pensar em resiliência. E eu digo isso porque ela tem recursos suficientes para tirar responsabilidade dos desenvolvedores, garantir a resiliência, tornar o processo todo mais fluido. Então vamos pensar o seguinte, o que é uma API Gateway? Ela garante que as requisições, aqui nesse caso, inapropriadas, cheguem até o sistema.

**[00:49]** Então vamos dizer o seguinte, você tem a porta da sua casa e você tem a porta do seu condomínio. Se alguém tentar querer ir para a sua casa, antes dela chegar batendo a porta da sua casa, ela vai bater na porta do condomínio e se é uma pessoa que você não quer que chegue, você vai fazer o que? Você nega essa requisição e acabou. Então dá para perceber que de cara, API Gateway, ela consegue trabalhar já de cara com autenticações e coisas do tipo. Já pensou em uma aplicação, sei lá, num sistema, quando eu digo sistema, num conjunto de micro serviços, todos terem que ficar autenticando, fazendo verificação de login e senha o tempo todo, de acordo com a requisição que está chegando?

**[01:45]** Então é muito complicado isso. Então hoje em dia, você trabalha com API Gateway, que faz essa validação na porta e depois disso, se está liberado, a gente parte do princípio que tudo que está rolando dentro da rede é seguro, é autenticado, porque foi autenticado pela API Gateway. Obviamente que isso, vamos dizer assim, é uma escolha da empresa. Obviamente pode ter empresas que elas podem fazer o que? Fazer uma segunda validação ou alguma outra coisa para garantir que realmente não teve nenhum problema aí no meio dessa história. Mas de forma geral, obviamente, se a gente passou, se uma requisição passou pela API Gateway, os sistemas internos, eles podem partir do princípio que aquela requisição é verdadeira, não é maliciosa e ela está autenticada.

**[02:49]** Outra coisa muito interessante é que a própria API Gateway, ela vai ter recursos como Rate Limiting, Health Check e tudo isso para te ajudar. Então muitas vezes, ao invés de nós desenvolvedores termos que ficar implementando na mão um Rate Limiting, Health Checking e um monte de coisa, a própria API Gateway, ela vai fazer isso pela gente e isso nos ajuda demais, demais, demais. E só uma observação aqui, quando eu estou falando em Health Checking, obviamente que você vai ter que implementar o código que faz a verificação de todas, de banco de dados da sua aplicação.

**[03:39]** Normalmente a gente cria um barra Health na nossa aplicação, mas ativamente a API Gateway vai ficar pingando essa URL e se estiver tudo ok, ela sabe, ela vai garantir que as requisições cheguem. Se não estiver ok, a própria API Gateway pode já retornar um erro 500 para garantir que ninguém vai bater no seu sistema, porque ela já sabe que o seu sistema está fora. Então se ela sabe que o seu sistema está fora, não tem o porquê de ela deixar a requisição chegar. Voltando ainda um ponto sobre a parte de API Gateway, a API Gateway também, ela nos ajuda a organizar os nossos micro-serviços em contextos.

**[04:38]** Wesley, o que é isso? Pessoal, o grande ponto é o seguinte, depois eu até peço para vocês pesquisarem aí na internet sobre Estrela da Morte, Netflix ou qualquer coisa desse tipo. Estrela da Morte e Netflix, digitem isso aí no Google na parte de imagens. O que é isso, galera? Quando a gente está falando de uma arquitetura baseada em micro-serviços, a gente tem um micro-serviço se comunicando com outro, que chama o outro, que chama o outro, que chama o outro, que chama o outro, que fica um negócio muito louco. A gente chama isso de coreografia de micro-serviços.

**[05:24]** E quando a gente tem esse cenário que cada vez mais ele vai virando caótico, a gente tem um tipo de uma estrela, um desenho de uma estrela, que a gente chama de Estrela da Morte, porque é um ambiente de micro-serviços extremamente caótico. E daí você deve estar se perguntando, Wesley, o que API Gateway tem a ver com isso? O lance é o seguinte, as pessoas começaram a perceber que para evitar toda essa confusão de comunicação, eu posso mapear o acesso aos meus micro-serviços através de múltiplas API Gateways.

**[06:09]** Então vamos imaginar que eu tenho uma loja virtual, e essa loja virtual eu tenho todos os sistemas que mexem com o Checkout. Vamos imaginar que para eu realizar o Checkout, pagamento e tudo mais, eu tenho 10 micro-serviços. Então ao invés de as requisições forem batendo nesses 10 micro-serviços, e esses 10 chamando outros em outros pontos, o que eu faço? Eu coloco uma API Gateway na frente desses 10 micro-serviços. E quem quiser falar com esses micro-serviços, bate na minha API Gateway. Aí eu tenho uma API Gateway de logística, de transporte.

**[06:58]** Eu coloco um outro API Gateway. Então se você vai perceber, você vai diminuir a quantidade de chamadas diretas para micro-serviços, porque essas chamadas vão bater em API Gateways. As API Gateways garantem a segurança não apenas em relação a autenticação, mas sim em relação a Rate Limiting, etc. E você reduz essa famosa estrela da morte, porque todo mundo agora vai se falar através de API Gateways. Fica muito mais simples, muito organizado. Cada time pode conseguir expor as suas URLs, caso elas precisem.

**[07:45]** E se esses micro-serviços precisam se falar, eles se falam por trás da API Gateway. Então você tem um ambiente muito mais organizado, você tem um ambiente muito mais preparado e confuso, inclusive, mais fácil de documentar no dia a dia. É muito interessante, porque você vai criando cada vez mais micro-serviços e mais micro-serviços. Quando você vai ver, está tudo muito caótico. Separar isso por contextos, colocar API Gateways na frente, talvez, para você aí, seja uma ótima ideia. Beleza? Próximo vídeo que a gente vai falar, a gente vai falar sobre a tal da Service Mesh.

**[08:32]** Então vamos nessa.

---

← [Circuit breaker](../m04-resiliencia/f324-m04-a06-circuit-breaker.md) · [Service Mesh](../m04-resiliencia/f324-m04-a08-service-mesh.md) →
