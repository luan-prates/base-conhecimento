---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Observabilidade"
modulo: "Elastic Stack"
aula: 16
titulo: "Fazendo deploy na Elastic Cloud"
duracao: "04:53"
status: transcrita
conteudo_id: 7166
video_id: "52334995-5377-481e-87a3-cbcd0b89a548"
temas: []
---

# Fazendo deploy na Elastic Cloud

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Observabilidade](../f309-observabilidade.md) › [Elastic Stack](f309-m02-elastic-stack.md)

← [Configurando Filebeat](../m02-elastic-stack/f309-m02-a15-configurando-filebeat.md) · [Configurando Filebeat na Elastic Cloud](../m02-elastic-stack/f309-m02-a17-configurando-filebeat-na-elastic-cloud.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Neste vídeo a gente vai aprender como a gente pode fazer um deployment da Elastic Stack utilizando os próprios serviços da Elastic. Eu não tenho dúvidas que essa é uma das formas mais recomendadas que eu posso te dar caso você queira subir esse cluster. Por que eu estou dizendo isso? Você pode até gerenciar, mas raramente você vai gerenciar o seu cluster tão bem quanto o Elastic. Tudo tem o seu preço, inclusive. Mas aquela grande parada, você pode ter, por exemplo, o seu Kubernetes on-premise ou gerenciado. Você pode ter o Elastic on-premise ou gerenciado. E aí vai depender de você, mas eu quero mostrar pra você como que você pode fazer isso. E o mais bacana, como que você pode fazer isso de graça. Como assim de graça? Você pode testar gratuitamente por um período. Então dá pra você brincar bastante, dá pra você fazer as suas experiências. Aí pra depois, caso você queira botar em produção realmente, etc.

**[01:03]** Você já sabe como funciona. Maravilha? Vamos acessar o site da Elastic. Se você clicar aqui em try free, você vai perceber que você vai criar uma conta. Você não precisa nem botar cartão de crédito, meu povo. Olha só que maneiro. Você não precisa nem colocar cartão de crédito. E isso aí nos ajuda pra caramba. Eu já tenho uma conta da Elastic, então eu não vou precisar... espera um pouquinho... Eu tenho as minhas credenciais aqui, inclusive, pra mim. Eu estou com um deployment rodando aqui. E olha só que maneiro. Eu tenho um deployment rodando na versão 7.3.1. Eu fiz upgrade, mas o mais bacana de tudo, pessoal, é o seguinte. Como que funciona essa parada da Elastic? Funciona da seguinte forma. Como você, normalmente, quando está trabalhando com o cloud, você está utilizando ou a AWS, ou o Azure, ou o GCP, o Google, ele vai fazer o seguinte. Ele cria os servidores na Amazon, ele cria os servidores no Google ou no Azure, ok? Ele gerencia essas máquinas pra você, ele instala toda a stack pra você e ele te dá a conta fechada que você vai pagar ali por hora, por ter esses serviços rodando. Basicamente é essa a história.

**[02:45]** Então, o que você vai fazer? Você vai criar um novo deployment e você vai escolher, basicamente, o porquê você quer esse deployment. Eu vou colocar aqui falando porque eu quero um ambiente pra observabilidade e ele vai falar o seguinte. Você vai querer instalar onde? No Google Cloud, ele passa até as regiões aqui que você pode trabalhar e aqui eu posso escolher. Eu quero trabalhar na Amazon, quero trabalhar no Google Cloud, na Azure. Por exemplo, eu vou escolher Amazon no US East 1. Ele mostra todos os lugares, você pode rodar até em São Paulo. Eu escolho a versão da stack que eu quero trabalhar, eu vou pegar a 7.3.1, que é a última nesse momento, e agora eu vou dar um Create Deployment aqui pra mim. Uma outra coisa é que perceba que ele vai facilitar sempre a sua vida pra você trabalhar na criação desse deployment.

**[03:43]** Então, eu vou clicar aqui, Create Deployment. Show! E agora ele vai criar aqui pra mim um usuário e uma senha. Então, eu vou copiar aqui essa senha pra eu não ter chance de perder. Eu vou até criar um arquivo novo aqui, Usuário Elastic e a senha, essa senha aqui bonitona. Continuar sem fazer o download e agora ele vai começar a criar esse processo aqui pra gente. Então, ele está criando esse servidor, ele está criando tudo isso pra mim, com um perfil mais focado em observabilidade. Isso que eu acho mais bacana, ele consegue tunar essas coisas de uma forma muito mais legal aqui pra gente. Agora, uma coisa que você tem que perceber é que o deployment demora um pouquinho. Então, o que eu vou fazer? Eu vou parar esse vídeo, a gente continua no próximo, assim que esse deployment foi criado.

**[04:49]** Maravilha? Então, a gente se vê aí no nosso próximo vídeo.

---

← [Configurando Filebeat](../m02-elastic-stack/f309-m02-a15-configurando-filebeat.md) · [Configurando Filebeat na Elastic Cloud](../m02-elastic-stack/f309-m02-a17-configurando-filebeat-na-elastic-cloud.md) →
