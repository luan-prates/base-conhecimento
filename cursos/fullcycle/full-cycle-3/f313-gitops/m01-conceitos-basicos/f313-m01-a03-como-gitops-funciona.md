---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "GitOps"
modulo: "Conceitos básicos"
aula: 3
titulo: "Como GitOps funciona"
duracao: "09:33"
status: transcrita
conteudo_id: 9190
video_id: "0ebce2b2-4a39-4ba7-a387-fcbcd296b1ec"
temas: []
---

# Como GitOps funciona

[Full Cycle 3.0](../../00-full-cycle-3.md) › [GitOps](../f313-gitops.md) › [Conceitos básicos](f313-m01-conceitos-basicos.md)

← [Relembrando fluxo tradicional](../m01-conceitos-basicos/f313-m01-a02-relembrando-fluxo-tradicional.md) · [O que vamos fazer](../m02-na-pratica/f313-m02-a01-o-que-vamos-fazer.md) →

## Transcrição

**[00:00]** Bom, pessoal, no vídeo anterior a gente falou do fluxo de entrega de uma aplicação. Eu faço o processo meu de CD, e baseado nisso eu faço a aplicação do meu manifesto aqui do Kubernetes para a gente trocar a versão. Mas a gente sabe que há um isolamento completo dessa parte com essa parte, e a gente fala isso por quê? Tudo o que está rodando no Kubernetes, não necessariamente você vai ter a certeza absoluta que é o que vai estar no seu repositório Git, legal? Agora o GitOps, o que ele é no final das contas? Ele acabou virando uma prática, partindo do princípio que nós estamos trabalhando sempre com sistemas declarativos.

**[00:50]** Hoje em dia a gente consegue subir cluster utilizando o Terraform, a gente utiliza aqueles emails declarativos para trabalhar com Kubernetes, e partindo do princípio que agora a gente tem tudo de forma declarativa, a gente pode tirar proveito de tudo isso para a gente conseguir trabalhar. Então a ideia do GitOps é o seguinte, vamos imaginar o seguinte, eu vou pegar meu repositório Git, e vamos dizer que nesse momento aqui, o meu repositório Git é o centro das atenções. E o porquê que ele é o centro das atenções? Porque eu quero garantir que o que está rodando aqui é o que vai estar em produção.

**[01:39]** Olha só que interessante, então o que está rodando aqui é o que vai estar rodando em produção. Então o grande ponto aqui, no meio de toda essa história é, como que eu consigo saber, como que eu consigo gerar essa relação que a gente acabou de falar aqui? Como que eu consigo saber, como que eu consigo integrar o que está no meu repositório Git com o meu cluster? Então a grande sacada aqui nesse nosso caso é que a gente tem um agente. Então a parada funciona da seguinte forma, eu tenho a minha aplicação, a minha aplicação aqui vai fazer um push para o meu repositório Git, eu vou fazer o meu processo de CI e CD.

**[02:30]** Normalmente, deixa eu fazer o seguinte inclusive, queria deixar no meio, mas vamos aproveitar essas imagenzinhas aqui para a gente. Está tudo igual, parece que a parada está tudo igual, mas na realidade não, por quê? Eu vou até mudar de cor aqui o meu repositório Git, por quê? Porque aqui nesse nosso caso, eu vou deixar o meu cluster aqui, vai ficar bem bonitão. O que vai acontecer? O código que a gente subir aqui no repositório Git, a gente vai fazer o CI, o CD, todo o nosso processo, o que vai acontecer? Quando esse processo acontecer, a gente simplesmente vai rodar o quê?

**[03:22]** Um commit, ou seja, o meu processo de CD, ele não fala mais com o meu cluster, aqui o meu processo de CD tem acesso ao meu cluster para aplicar uma mensagem. Já aqui, a coisa funciona diferente, eu simplesmente dou um commit falando a nova versão de forma declarativa. Então o que vai acontecer? Quando o meu processo de CD dá um commit, esse meu commit aqui, o que ele vai fazer?

**[04:08]** Ele vai fazer um commit aqui, mais ou menos, pode ser nesse repositório, pode ser em outro repositório, falando, olha, a versão que está em produção é a XPTO, legal? E aí o que vai acontecer? Perceba que a gente não mexeu com cluster ainda, a gente vai ter um programinha aqui que vai ser um agente, e esse agente aqui, ele vai ficar de tempos em tempos, olhando e perguntando, qual é a sua versão? Qual é a sua versão? Que nem um papagaio aqui. E aí o que vai acontecer? E ele vai saber a versão atual, esse agente. Aí o que esse agente vai fazer? Quando ele souber a versão atual do repositório Git, esse agente vai aplicar no cluster essa mudança.

**[05:03]** Então, nesse momento, a partir desse momento, a fonte única da verdade do que está no cluster é o que está no meu Git, entendeu? Então o meu agente fica olhando para o meu Git e fala, olha, está na versão 1. Daí o agente fala, a versão é 1, e aplica a versão 1 aqui. Aí o agente fica de tempos em tempos olhando e fala, agora a versão 2. Daí o agente vai falar, ops, aqui está a versão 1, mas aqui está a versão 2. E daí o agente fala, opa, vamos aplicar essa mudança? Vamos. E aplica e fica tudo bonitinho aqui com o meu cluster.

**[05:49]** Entende? Então, nessa versão aqui, tudo que acontece no meu repositório, não necessariamente se reflete no meu cluster. Pode acontecer um monte de coisa que pode fazer com que o que tem no meu cluster seja diferente nas versões do meu sistema. Já aqui é muito diferente. Por quê? Porque eu tenho o meu fluxo comum que não mexe em nada com o meu cluster. O meu fluxo de push, de CI, de CD, nada disso tem acesso ao meu cluster. Meu cluster fica protegido. E aí eu tenho um agente que fica acessando esse meu repositório, verifica a versão, verifica a versão daqui e fala, essas versões estão iguais?

**[06:38]** Então tá chuchu beleza. Agora, se essas versões estiverem diferentes, o agente vai recomendar o quê para ele sincronizar essas versões. E é aí que o bicho pega, porque daí a gente só aplica esse manifesto com a versão nova e tudo vai estar funcionando. Então galera, você trabalhar com o GitOps, no final das contas, é você conseguir de forma declarativa garantir que você vai ter uma fonte única da verdade, que nesse caso é o seu repositório Git. Então você consegue ter a certeza de que o que está rodando no seu repositório Git é o que vai estar em produção.

**[07:31]** Se alterar o repositório Git, a gente vai conseguir perceber essa mudança e a gente vai fazer essa alteração. Isso facilita muito a vida e também garante um nível de segurança um pouco maior, porque a sua ferramenta de CD aqui não vai precisar mais ter acesso ao seu cluster. Você vai ter apenas um agente que vai fazer esse meio de campo. E obviamente a gente vai falar quem é esse agente, quais são as opções e nós vamos ver isso na prática, como que nós conseguimos trabalhar com o GitOps, instalando o agente, trabalhando com o Kubernetes e fazendo exatamente esse nosso ciclo que a gente estava querendo fazer aqui.

**[08:19]** Ou seja, utilizando essa técnica, a gente sempre vai perceber que o que está no nosso repositório é o que está no nosso cluster Kubernetes. Então essa que é a ideia. Eu não quero que você entenda e fale assim, nossa, mas eu acredito que quando você vê isso na prática, as coisas vão começar a fazer mais sentido. E o mais legal de tudo isso é que você vai começar a falar, poxa vida, se eu tiver como administrar esse agente, eu consigo colocar isso na mão dos desenvolvedores. E aí os desenvolvedores, eles vão ter mais possibilidades de fazer o deploy da aplicação, o rollback da aplicação e saber tudo o que está acontecendo com ela.

**[09:13]** Então essa que é a nossa ideia, tudo trabalhando de forma declarativa, utilizando esse nosso conceito aqui de GitOps. Beleza? Nos próximos vídeos a gente vai começar essa saga e entender todo esse processo. Vamos nessa.

---

← [Relembrando fluxo tradicional](../m01-conceitos-basicos/f313-m01-a02-relembrando-fluxo-tradicional.md) · [O que vamos fazer](../m02-na-pratica/f313-m02-a01-o-que-vamos-fazer.md) →
