---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura do projeto prático - Codeflix"
modulo: "Visão geral"
aula: 8
titulo: "Resiliência e self healing"
duracao: "04:59"
status: transcrita
conteudo_id: 7612
video_id: "0691503e-1f0f-49b6-b754-4174bd0a18ab"
temas: []
---

# Resiliência e self healing

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura do projeto prático - Codeflix](../f329-arquitetura-do-projeto-pratico-codeflix.md) › [Visão geral](f329-m01-visao-geral.md)

← [Mensageria](../m01-visao-geral/f329-m01-a07-mensageria.md) · [Autenticação](../m01-visao-geral/f329-m01-a09-autenticacao.md) →

## Transcrição

**[00:00]** Um assunto que realmente é muito importante nos dias de hoje é quando a gente está falando sobre resiliência, é a forma de a gente conseguir fazer com que os nossos sistemas eles consigam se adaptar quando algo errado está acontecendo. Um outro ponto importante também é quando a gente fala de um recurso chamado de self-healing, que é quando a gente dá o tempo necessário para um determinado microserviço ele se autocurar, ele voltar para o ar sozinho simplesmente pelo fato de deixarem ele ali um pouco quietinho para ele conseguir se recuperar ali de uma grande carga de tráfico ou qualquer coisa desse tipo. Nesse nosso caso aqui eu quero falar um pouquinho como que a gente vai tratar disso aqui do projeto.

**[00:45]** Eu acho que vale a pena. A gente não vai fazer o sistema mais resiliente do mundo, mas ele vai ter pontos de resiliência muito interessantes que eu gostaria que você entendesse. Então vamos lá. Seguinte pessoal, para garantir resiliência, caso um ou mais microserviços fiquem fora do ar, as filas vão ser essenciais. Por que eu estou dizendo isso? Vamos imaginar se eu cadastro um novo vídeo, ou se eu acabei de fazer o upload de um vídeo, mas o meu microserviço, por exemplo, de encoder, ele está fora do ar, aquele meu worker deu o pau. Eu vou perder essa comunicação? Não, a fila vai me ajudar. Quando o meu microserviço voltar para o ar, eu vou poder continuar fazendo o processamento da forma conforme eu preciso.

**[01:35]** Então isso aí é algo que a gente não pode esquecer nunca. Se tem alguma coisa que sempre vai melhorar a sua possibilidade de resiliência no seu dia a dia, é a possibilidade de você trabalhar de forma síncrona, sempre, quando possível, opte por trabalhar de forma assíncrona. Legal? Agora, olha só que interessante também, por outro lado, a gente pode ter algumas situações que a gente tem que se ligar. Vamos pensar o seguinte, vamos imaginar que uma mensagem veio num padrão errado, ou seja, eu estou esperando uma mensagem nesse formato e ela veio num outro formato. O que eu posso fazer? Eu posso simplesmente rejeitar essa mensagem, e essa mensagem eu posso jogar ela para uma dead letter queue.

**[02:22]** O que isso significa? Uma fila onde só tem mensagens que não deram certo para ser processadas. E depois a gente consegue bater mensagem por mensagem e entender o motivo pelo qual essa mensagem foi rejeitada. Mas de uma forma ou de outra, a gente acaba não perdendo a nossa informação. Legal? Outra coisa interessante aqui também é o seguinte, para a gente manter sempre a possibilidade de self-healing, o que acontece? O Kubernetes, juntamente com isso, um sistema de service mesh, ele tem recursos tanto de circuit breaker, para parte de liveness, readiness e etc, que vai sempre fazer o seguinte, se o meu serviço, por exemplo, tiver um crash, automaticamente ele vai ser reiniciado ou ele vai ser recriado automaticamente.

**[03:12]** Ou seja, eu não tenho que ficar me preocupando de entrar lá no container, ficar tentando rebutar, porque ele vai fazer o tempo todo isso. Eu vou ter um processo de health check o tempo inteiro naquele meu tipo de serviço para caso alguma zebra aconteça, ele consiga reiniciar ou recriar todo o processo. Agora caso um container não aguente determinado tráfego, eu posso ter uma opção, adicionar ali no meu controle de rede, um circuit breaker. O que ele faz ali naquele momento? Eu paro de mandar requisição para ele, enquanto ele vai se curando, ou seja, ele vai processando devagarzinho as requisições pendentes, até que quando ele tiver 100%, a gente deixa as requisições baterem nele mais ali.

**[03:59]** Então a gente pode sim tomar esse tipo de decisão no nosso projeto. Pessoal, um ponto que eu queria que você prestasse bem atenção, é que perceba que a gente não está necessariamente focando em linguagem de programação, percebeu? A gente está falando tudo que envolve o projeto de forma geral, e em momento nenhum a gente está preocupado ainda com a implementação. A gente quer entender como que a gente está preparando o nosso ambiente, preparando o nosso ecossistema para ele funcionar de uma forma cada vez melhor. Maravilha? Mas era isso aqui, rapidamente eu queria falar sobre resiliência e self-healing, especificamente o nosso projeto. As filas vão ajudar, a parte do próprio Kubernetes vai ajudar pra caramba, parte circuit breaker pode ajudar pra caramba.

**[04:49]** Então esses tipos de resiliência com self-healing vão assim ser algo realmente importante para a gente. Maravilha? Então é isso aí.

---

← [Mensageria](../m01-visao-geral/f329-m01-a07-mensageria.md) · [Autenticação](../m01-visao-geral/f329-m01-a09-autenticacao.md) →
