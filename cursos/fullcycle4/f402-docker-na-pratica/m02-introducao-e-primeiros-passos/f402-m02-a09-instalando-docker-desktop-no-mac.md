---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Introdução e primeiros passos"
aula: 9
titulo: "Instalando Docker Desktop no Mac"
duracao: "06:31"
status: transcrita
conteudo_id: 14762
video_id: "5efb232d-deeb-4c8a-b933-4441d6e99372"
temas: []
---

# Instalando Docker Desktop no Mac

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Introdução e primeiros passos](f402-m02-introducao-e-primeiros-passos.md)

← [Instalando Docker no Windows com Luiz Carlos](../m02-introducao-e-primeiros-passos/f402-m02-a08-instalando-docker-no-windows-com-luiz-carlos.md) · [Tutorial Docker e WSL2](../m02-introducao-e-primeiros-passos/f402-m02-a10-tutorial-docker-e-wsl2.md) →

## Transcrição revisada pela plataforma

Chegou a hora de a gente fazer a instalação do Docker Desktop no Mac. Se você é usuário de Mac, saiba que o Docker Desktop é uma ferramenta ótima, é o que eu utilizo no meu dia a dia para trabalhar.

Aqui está o site da Docker: docker.com, e, obviamente, dependendo do momento que você está assistindo a este vídeo, a home pode ter mudado, o site pode ter mudado, mas provavelmente o Docker Desktop está. Normalmente, é onde você busca o Docker Desktop aqui no site da Docker. Nesse momento, está na home também, que é o produto principal deles. Mas você, normalmente, tem uma parte de produtos ou algo do tipo, onde você vai ver tudo que a Docker tem.

Você vai perceber que tem o Docker Desktop. Os principais pontos do Docker Desktop são que ele pode ser baixado tanto para os três sistemas operacionais, inclusive o Linux. Muita gente acaba falando: será que eu uso o Docker Desktop no Linux? Tem toda essa questão. Mas o grande ponto é que, falando de Mac, ele tem a opção tanto para chip Intel, ou seja, são os Macs, vamos dizer, um pouco mais antigos, e também para o Apple Silicon, que é a plataforma ARM64, que tem aqueles chips série M1, M2 e etc. Então, dependendo do Mac que você tem, você tem que baixar o instalador baseado nessa plataforma.

O meu é o Apple Silicon. Então, eu já baixei esse arquivo na minha parte de downloads, e eu abrindo esse arquivo, eu dou aqui… Quando eu abro, acredito que você já instalou alguma coisa na sua vida utilizando o Mac. O Mac, de forma geral, é bem simples. Você pega o produto do Docker, arrasta, e ele vai gerar esse item aqui na sua pasta de Applications. Então, ele está copiando o Docker para a minha pasta de Applications.

Agora, cheguei aqui na minha pasta Applications, que tem os meus programas e tudo mais. Eu posso ver o Docker, clico duas vezes no Docker e ele vai verificar o meu pacote, a minha instalação e tudo mais. Ele vai falar: "Olha, o Docker foi baixado da internet, você tem certeza que quer abrir?" Eu falo: "Sim, eu tenho toda a certeza do mundo que quero abrir o Docker."

Aqui, então, ele vai trazer o instalador. Dependendo da versão do Docker Desktop, talvez a tela seja um pouco diferente, mas inicialmente ele pede para você aceitar a licença do Subscription Service. É uma ferramenta privada, não é open source, mas tem uma licença de utilização pessoal ou empresarial, dependendo da quantidade de funcionários da empresa.

Nesse momento, ele fala que, se a sua empresa tem mais de 250 funcionários ou mais de 10 milhões de receita anual, você obrigatoriamente precisa pagar. Mas, localmente, no seu computador, na sua casa, você não precisa pagar, mesmo porque não está rodando o ambiente da empresa.

Então, vou aceitar essa licença. E agora ele recomenda que você trabalhe com a instalação básica, padrão, para rodar o Docker. Eu nem vou para essa parte de configurações avançadas. Basicamente, vou usar essa configuração aqui, e ela vai falar que precisa de senha para fazer a instalação. Vou dar um Finish, ele vai pedir a minha senha aqui no Mac, e vai começar a instalação do Docker.

Nesse momento, é bem interessante. Ele tem uma espécie de onboarding, que pergunta que tipo de desenvolvedor você é e tudo mais. Vou dar um Skip aqui para mim. Já estou com o Docker Desktop instalado no meu computador.

Se você olhar aqui, já estou logado com o Wesley Williams e tenho uma assinatura Pro porque sou Docker Captain. Faço parte de um programa da Docker que difunde o Docker no mundo, de forma geral. É como se fosse um MVP da Microsoft, mas da Docker, para profissionais.

Por isso, para mim, aparece Pro, porque o meu plano é pago. No entanto, o Docker Desktop na versão gratuita é muito bom, tem tudo que você precisa para rodar. Agora, o ponto importante é que, com o Docker Desktop instalado, já tenho tudo pronto para trabalhar. Ele já criou uma máquina virtual e fez tudo o que eu preciso.

Se eu chegar aqui no terminal agora e digitar docker version, ele vai trazer para mim que o Docker já está instalado. Simples assim! Se eu der um docker run hello-world, meu primeiro container será baixado, instalado e rodado. Perceba: já fiz a execução do container e ele apareceu automaticamente no Docker Desktop.

A abordagem é totalmente em tempo real. Posso confirmar que está tudo instalado corretamente e pronto para execução no meu Mac. Basicamente, a instalação se resume a seguir os passos: next, next, next, e estará concluída no seu computador. Vamos começar!

## Transcrição

**[00:00]** Bom, pessoal, então chegou a hora de a gente fazer a instalação do Docker Desktop no Mac, tá? Então, se você é usuário de Mac, saiba que o Docker Desktop é uma ferramenta ótima, é o que eu utilizo no meu dia a dia para trabalhar, tá? Então, é o seguinte, aqui está o site da Docker, né, docker.com, e, obviamente, tá, dependendo do momento que você está assistindo esse vídeo, a home pode ter mudado, o site pode ter mudado, mas provavelmente o Docker Desktop, ele está aí. Normalmente, é onde você busca o Docker Desktop aqui no site da Docker, tá? Nesse momento, está na home também, né? Que é o produto principal deles. Mas você, normalmente, tem uma parte de produtos ou algo do tipo, onde você vai ver tudo que a Docker tem, né? E aí, o que acontece? Você vai perceber que tem o Docker Desktop.

**[00:47]** Quais são os principais pontos aqui do Docker Desktop, tá, pessoal? O Docker Desktop, ele pode ser baixado, tanto, né, para os três sistemas operacionais, inclusive o Linux, né? Muita gente acaba falando, será que eu uso o Docker Desktop no Linux? Tem toda essa pegada. Mas o grande ponto é que, falando de Mac, ele tem a opção tanto para chip Intel, né, ou seja, são os Macs, vamos dizer, um pouco mais antigos, e também para o Apple Silicon, que é a plataforma ARM, né, ARM64, que tem aqueles chips série M1, M2 e etc. Então, o que acontece? Dependendo do Mac que você tem, você tem que baixar o instalador baseado nessa plataforma. O meu é o Apple Silicon, tá? Então, o que eu vou fazer? Eu já baixei esse cara na minha parte de downloads e eu abrindo esse cara, eu dou aqui, né?

**[01:40]** Quando eu abro, eu acredito que você já instalou alguma coisa na sua vida utilizando o Mac, né? O Mac, de forma geral, ele é bem simples. Você pega o Progruto do Docker, arrasta e ele vai gerar esse cara aqui na sua pastinha de applications, né? Então, ele está copiando o Docker aqui para a minha pastinha de applications. Vamos nessa? Agora, cheguei aqui na minha pastinha applications, que tem os meus programas aqui e tudo mais, eu posso ver o docker clico duas vezes aqui no docker e aqui ele vai verificar o meu pacote, a minha instalação e tudo mais e ele vai falar, olha o docker ele foi baixado da internet, você tem certeza que você quer abrir? Eu falo, sim, eu tenho toda a certeza do mundo que eu quero abrir o Docker.

**[02:27]** E aqui, então, ele vai trazer o instalador. Também dependendo da versão do Docker Desktop, talvez a tela seja um pouco diferente daqui, mas inicialmente ele pede para você aceitar a licença, né, do Subscription Service. É uma ferramenta paga, mas ele tem uma licença de utilização. E é uma ferramenta paga, que eu digo paga não, é uma ferramenta privada, não é open source, mas ela tem licença de utilização pessoal ou também empresarial, dependendo da quantidade de funcionários da empresa. Aqui, nesse momento, fala. Se a sua empresa tem mais de 250 funcionários, ou mais de 10 milhões de receita, revenue, faturamento anual, você obrigatoriamente empresa não entra nessa pegada, não precisa pagar. E, localmente, no seu computador, na sua casa e coisas desse tipo, você não precisa pagar mesmo porque você não tá rodando o seu ambiente da empresa, tá?

**[03:32]** Então, vamos lá. Eu vou dar um aceitar, essa licença. E agora, o que que acontece? Ele recomenda que você trabalhe, né, com a instalação básica, padrão, para rodar o Docker. Eu nem vou para essa parte de configurações avançadas, basicamente eu vou usar essa configuração aqui, e ela vai falar aqui que ela precisa de password para fazer a instalação. Então eu vou dar um finish aqui para mim, ele vai pedir a minha senha aqui no meu Mac, e ele vai começar a fazer a instalação do Docker. Nesse momento, é bem interessante, ele tem uma espécie de um onboarding aqui, que você vai falar, né, que tipo de desenvolvedor que você é e tudo mais. Eu vou dar um skip aqui para mim. Né?

**[04:18]** E maravilha, eu já estou com o Docker Desktop instalado no meu computador. Se você olhar aqui para mim, tá? Eu já estou logado, tá? Com o Wesley Williams e eu tenho uma assinatura Pro, porque eu tenho assinatura, mas eu também sou Docker Captain. Então, eu faço parte de um programa da Docker, né? Que acaba difundindo o Docker ali no mundo, de forma geral. Então, eu sou um Docker Captain, né? É como se fosse um MVP da Microsoft, mas da Docker, né? É um programa da Docker ali, para profissionais. E daí, eu também tenho alguns acessos e coisas desse tipo, tá? Então, por isso que aqui para mim aparece Pro, porque o meu plano aqui é gratuito. É gratuito, não. O meu plano é um plano, vamos dizer, pago.

**[05:06]** Eu é gratuito não, meu plano é um plano vamos dizer, pago, eu tenho alguns recursos aqui no Docker Desktop que são pagos caso você vai usar o pessoal mas nada aqui nesse caso que mude a essência da coisa, tá, porque o Docker Desktop na versão gratuita, ela é muito boa, tem assim, tudo que você precisa pra rodar né, agora o ponto importante aqui é que eu tendo o Docker Desktop instalado no meu computador, eu já tenho os meus tudo pronto para eu sair trabalhando. Ele já criou uma máquina virtual, ele já fez tudo o que eu preciso. Então, se eu chegar aqui no meu terminal agora e eu digitar, deixa eu até, eu posso criar um Docker aqui, version, ele vai trazer aqui para mim que o Docker já está instalado.

**[05:53]** Então, simples assim, se eu dar um Docker, run, hello world, eu já tenho que ter o meu primeiro container sendo baixado, instalado e rodando. Perceba, eu já fiz a minha primeira execução do container e ele já apareceu automaticamente aqui para mim no meu Docker Desktop. Então, a pegada aqui é realmente bem em tempo real. Então, eu posso garantir aqui para mim que está tudo instalado bonitinho e pronto para ser executado no meu Mac. Basicamente, é isso a instalação, pessoal. É next, next, next. Basicamente, isso aí vai estar instalado aí no seu computador. Então, vamos nessa.

---

← [Instalando Docker no Windows com Luiz Carlos](../m02-introducao-e-primeiros-passos/f402-m02-a08-instalando-docker-no-windows-com-luiz-carlos.md) · [Tutorial Docker e WSL2](../m02-introducao-e-primeiros-passos/f402-m02-a10-tutorial-docker-e-wsl2.md) →
