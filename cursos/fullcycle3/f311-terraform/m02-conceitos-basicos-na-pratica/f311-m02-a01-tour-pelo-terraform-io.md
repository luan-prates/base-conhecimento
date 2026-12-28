---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Terraform"
modulo: "Conceitos básicos na prática"
aula: 1
titulo: "Tour pelo Terraform.io"
duracao: "07:31"
status: transcrita
conteudo_id: 7290
video_id: "ff688c09-85c1-4d2c-ac8e-8d76e7a7b7cb"
temas: []
---

# Tour pelo Terraform.io

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Terraform](../f311-terraform.md) › [Conceitos básicos na prática](f311-m02-conceitos-basicos-na-pratica.md)

← [Gerenciamento de estado](../m01-introducao/f311-m01-a05-gerenciamento-de-estado.md) · [Instalando o Terraform](../m02-conceitos-basicos-na-pratica/f311-m02-a02-instalando-o-terraform.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai começar a navegar um pouco melhor nesse mundo do Terraform e entender como que as coisas funcionam. Então vamos lá, vamos ver como é que as coisas estão aqui na prática. Seguinte, esse aqui é o site do Terraform, terraform.io. Você vai ver aqui, está escrito logo de cara Terraform by HashCorp. E uma das coisas que você vai perceber é que o Terraform tem como se fosse um grito de guerra, vamos dizer assim. E o grito de guerra dele é o seguinte, Write, Plan and Apply. O que isso significa? Significa que você vai escrever todo o seu manifesto de forma declarativa, como a gente já falou. Aí você vai rodar um plano de ação e o Terraform vai falar tudo o que ele quer fazer para conseguir gerar aquilo que você escreveu. E se tiver tudo ok, você pode dar um Apply. Quando você aplica, ele faz toda a mágica que ele tem que fazer. Então essa que é a ideia principal do Terraform.

**[01:04]** Agora tem alguns pontos aqui pra gente que são super importantes para você conseguir entender. Porque o Terraform, de forma geral, apesar dele ter o core dele e ele ter a parte de state, onde ele garante o estado de cada coisa, você vai perceber que o Terraform depende dos providers para que ele consiga fazer as ações. Mas esses providers, de onde eles estão? Como eu acho esses caras? Então você vai perceber aqui que eu tenho um registry do Terraform. Esse registry é extremamente poderoso porque ele traz exatamente isso. Todos os providers e também módulos. A gente vai falar sobre módulos também aqui no nosso módulo. Mas o grande ponto aqui dos providers funciona da seguinte forma. Olha só que interessante.

**[01:52]** Eu vou clicar em Browse Providers e ele vai trazer aqui pra mim quais são os principais providers que ele está trabalhando. E nesse nosso caso aqui, olha só o que ele está utilizando. Deixa eu tentar ajustar meu zoom aqui. De cara ele traz os principais providers. Ele traz a AWS, a Azure, o GCP. Ele traz inclusive o provider para a Kubernetes. Ele traz um provider para Oracle e para o Alibaba. Mas não apenas isso, meu povo. O provider ele não tem que estar ligado apenas uma cloud provider. Por exemplo, o Kubernetes pode ser qualquer instalação do Kubernetes. E o mais interessante é que você vai perceber que todos esses providers são marcados como oficiais ou verificados ou que são gerados pela comunidade.

**[02:44]** Qual que é a diferença desses caras? O oficial são os caras que provavelmente aqui você vai ter a mão da própria HashCorp. Os verificados são providers que a própria HashCorp, de forma geral, ela verificou e falou tá ok esse cara. E a comunidade são outros providers que o pessoal pode fazer. Agora, o que eu faço com esse tal de provider Wesley? Como é que esses caras funcionam? Então, vamos lá. Vamos entrar aqui na própria AWS. Quando você entra aqui no provider da AWS, você vai ver aqui a versão desse cara, a última mudança, a quantidade de instalação. Olha só, 436 milhões de instalações aqui do provider da AWS. E aí, se você clicar aqui, aqui que está o segredo, tá galera? Às vezes a gente acaba se perdendo. Aqui a gente tem qual que é a versão que ele está usando e eu posso navegar pelas versões, porque eu posso especificar qual a versão do provider que eu estou utilizando, mas ao mesmo tempo eu clico na documentação. E é aqui que a mágica começa a acontecer.

**[03:50]** Nessa documentação, você vai começar a perceber que tem todos os detalhes que você consegue utilizar, com todos os recursos que você quer chamar na hora de você provisionar sua infraestrutura. Como assim? Como assim Wesley? Como é que funciona essa história? Vamos lá. Vamos imaginar que a gente está trabalhando com a AWS e eu quero, por algum momento, fazer uma configuração de uma máquina EC2. Então, quando eu clico aqui, você vai ver que eu vou ter diversos resources. O que são esses resources? São recursos que eu posso chamar para ele criar uma nova máquina, para ele mexer um volume, para ele fazer qualquer coisa. Então, por exemplo, se eu chegar aqui e falar que eu quero trabalhar com uma tag em uma instância EC2, eu clico aqui e ele vai mostrar para mim um exemplo de utilização. Ele vai falar o seguinte, olha, você pode utilizar a tag dessa forma, olha só. Então eu vou ter o meu resource com a AWS EC2 tag, que é um exemplo, e eu estou falando o nome da tag e o valor que ele vai taguear aquela máquina aqui para você. Então, o mais legal de tudo é que, se você entende por trás como que aquele cloud provider trabalha, o que você tem que fazer é juntar os pedaços para ele fazer tudo o que você precisa para colocar a sua aplicação no ar.

**[05:18]** Então, esse é o grande ponto, ele traz aqui toda a referência daquilo que ele está fazendo. Então, uma coisa super importante, pessoal, você vai ter que saber o que você quer antes de você sair utilizando o Terraform. Terraform não faz mágica, você tem que falar passo a passo tudo o que você quer que ele faça. E é por isso que é importante, de uma forma ou de outra, todo desenvolvedor entender um pouco melhor como que o cloud provider dele faz, o que ele tem, para que ele consiga executar exatamente aquele plano de ação. De uma forma ou de outra, eu dei um exemplo aqui da AWS, eu poderia estar dando um exemplo aqui do Kubernetes, por exemplo, se eu chegar aqui, eu posso chegar e falar o seguinte, olha meu amigo, como é que funcionam os resources de Kubernetes? Ah, eu quero trabalhar com config map do Kubernetes. Então, eu trabalho dessa forma aqui. Então, perceba que ele tem todas essas informações e eu consigo utilizar. Maravilha? Então, essa é uma visão geral do que você pode precisar no meio do caminho. Você vai viver no mundo da documentação. Ninguém sai decorando tudo isso, ou é um copia e cola de projetos que você já fez, ou é copia e cola da documentação, porque assim, é muita coisa, chega a ser às vezes ligeiramente cansativo, mas você vai perceber que, aos poucos, existem recursos mais interessantes que o Terraform nos dá, que, por exemplo, são recursos de módulos, que um módulo possibilita que a gente execute diversas ações ao mesmo tempo numa tacada só,

**[06:59]** vamos dizer assim. Então, isso aí vai facilitar bastante a nossa vida. De uma forma geral, seja bem-vindo a esse mundo do Terraform. Não tenho dúvidas que você vai curtir bastante e já vai se acostumando a navegar com todas essas paradas aí. Maravilha? No nosso próximo vídeo, a gente vai falar um pouquinho mais sobre a instalação desse camarada aí, como que você pode o fazer, e aí, a partir dali, a gente vai começar a brincar mais com o Terraform. Então, um grande abraço e até o nosso próximo vídeo.

---

← [Gerenciamento de estado](../m01-introducao/f311-m01-a05-gerenciamento-de-estado.md) · [Instalando o Terraform](../m02-conceitos-basicos-na-pratica/f311-m02-a02-instalando-o-terraform.md) →
