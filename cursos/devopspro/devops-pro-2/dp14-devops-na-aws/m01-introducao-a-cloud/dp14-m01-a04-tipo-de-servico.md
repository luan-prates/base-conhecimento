---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Introdução a Cloud"
aula: 4
titulo: "Tipo de serviço"
duracao: "08:54"
status: transcrita
conteudo_id: 366
video_id: "fe54905e-0364-4325-8e0a-d34be2fe596e"
temas: []
---

# Tipo de serviço

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Introdução a Cloud](dp14-m01-introducao-a-cloud.md)

← [Vantagens no uso de computação na nuvem](../m01-introducao-a-cloud/dp14-m01-a03-vantagens-no-uso-de-computacao-na-nuvem.md) · [Principais erros quando começa com Cloud](../m01-introducao-a-cloud/dp14-m01-a05-principais-erros-quando-comeca-com-cloud.md) →

## Transcrição

**[00:00]** Show de bola! Então agora vamos entender um pouquinho sobre os tipos de serviços que eu posso utilizar na nuvem. Aqui nesse desenho eu tenho o modelo on-premise. O modelo on-premise é o modelo tradicional de data center. E eu coloquei aqui todos os elementos que eu tenho que gerenciar no modelo on-premise. Rede, armazenamento,idores virtualização sistema operacional midway runtime dados aplicação tudo isso é gerenciado por você quando a gente fala no ambiente tradicional foi o que eu falei antes você tem que se preocupar com ar condicionado com energia com a limpeza tudo isso está englobado ali né faz parte quando você trabalha em data center.

**[00:46]** E eu coloquei aqui do lado, em verdinho, tudo que você vai gerenciar nesses modelos de serviço. Eu coloquei aqui um laranja, enfim, rosa, não sei, o que é gerenciado pelo Cloud Provider. Então agora vamos falar sobre os serviços de nuvem, os tipos de serviço que você pode adotar quando a gente fala em nuvem e qual vai ser o seu nível de responsabilidade, qual vai ser o nível de responsabilidade do cloud provider. O primeiro deles é o modelo de infraestrutura como serviço. O modelo de infraestrutura como serviço é o modelo mais próximo que a gente tem do modelo tradicional é quando você pega uma máquina virtual e coloca lá no seu ambiente de nuvem você vai pegar ali a VM e vai colocar no seu cloud provider na AWS no Azure no Oracle no Google enfim esse modelo é o que vai te trazer maiores responsabilidades de gerenciamento.

**[01:46]** Por quê? Vamos lá. O que você vai ter que gerenciar? Sistema operacional, mirror, runtime, dados e aplicação. O que o Cloud Provider vai gerenciar? Virtualização, servidores, armazenamento e rede. Ou seja, tudo referente a hardware, hardware o cloud provider vai gerenciar então cara o ar condicionado a limpeza energia tudo isso é armazenamento né espaço para alocar e todos esses recursos servidores os raps o armazenamento tudo isso passa a ser responsabilidade do Cloud Provider. O que você vai ter que se preocupar aqui em gerenciar o sistema operacional? Você vai ter que gerenciar o Linux, o Windows, você vai ter que garantir a atualização desse cara, atualizar antivírus, garantir que o sistema operacional está funcionando de maneira adequada.

**[02:43]** Você vai ter que gerenciar isso, você vai ter que cuidar do sistema operacional, ele está funcionando de maneira adequada. Você vai ter que gerenciar isso. Você vai ter que cuidar do sistema operacional e tudo que está acima dele. Se você tem ali camada de middleware que você adota, você vai ter que utilizar. Se você tem um runtime, se você tem uma aplicação que utiliza PHP, você vai ter que garantir que o PHP está instalado naquela máquina. Se você trabalha com .NET, você vai ter que trabalhar garantindo que aquele .NET está instalado. .NET foi no Oracle, Java, Node, enfim, você vai ter que cuidar do setup daquele ambiente. Garantir a instalação de tudo que é necessário para executar a aplicação. E também garantir que os dados da aplicação estão sendo armazenados corretamente, que eles estão sendo feitos ali.

**[03:35]** Todo o processo de backup também desses dados da aplicação. Provavelmente vai ter que trabalhar ali com a gestão também do banco de dados, de mensageria, tudo isso vai ser responsabilidade sua. Desses elementos até o sistema operacional. Da virtualização para baixo, o Cloud Provider vai trabalhar ali e vai garantir para você. Por isso que eu falei que esse modelo de serviço é o mais próximo do que a gente tem hoje, porque o que o Cloud Provider gerencia é importante, ajuda muito, mas ainda é pouca coisa. Já quando a gente fala em plataforma como serviço, o plataforma as a service, a gente já tem aqui uma abstração muito maior da camada de infraestrutura.

**[04:30]** Você tem um gerenciamento muito maior do cloud provider. Por quê? Porque o cloud provider vai trabalhar aqui com uma abstração, com um gerenciamento de rede, de armazenamento, de servidores, de virtualização, sistema operacional, middleware, runtime. E você vai se preocupar em que? Em colocar a aplicação no ar e garantir que os dados da aplicação estão sendo armazenados corretamente, garantir a política de backup, garantia política de backup, de restauração, esses dois elementos. Esse cara, você passa a nem saber onde ele está sendo executado. Um exemplo de caso, um exemplo ótimo, mas um exemplo de caso é o EKS, o serviço de Kubernetes da AWS, onde você tem ali um cluster Kubernetes criado para você e você não tem acesso direto aos nós do cluster Kubernetes, as máquinas que formam o cluster Kubernetes. Você tem acesso ao Kubernetes através do kubectl ou da API do Kubernetes. Diferente do modelo de infraestrutura como serviço, onde você teria que fazer todo o setup do sistema operacional, instalar o cluster Kubernetes, fazer ali a ligação entre todos os nós do cluster, um modelo muito mais próximo do on-premise.

**[05:57]** Você só não iria se preocupar com o hardware desse ambiente. Então, quando a gente trabalha com plataforma como serviço, eu tenho uma abstração muito maior. Eu tenho ali o EKS, como eu disse, o SCS, que é o Elastic Container Service, eu tenho o Azure Container Apps, o Azure App Service, eu tenho o AKS, eu tenho o GKE, eu tenho o Cloud Run, eu tenho o GKE, eu tenho o Cloud Run Eu tenho diversos serviços que atuam justamente como plataforma Eu só me preocupo em executar a minha aplicação naquele ambiente E, cara, qual é o sistema operacional que está rodando? Não sei Tem que aplicar atualização, antivírus Também não preciso me preocupar porque eu estou trabalhando com uma plataforma, não estou trabalhando diretamente com a infraestrutura.

**[06:51]** E o último modelo, que é aquele onde eu tenho ali o menor nível de gerenciamento, é o software como serviço. Quando eu trabalho com um software fornecido pelo meu cloud provider, pelo meu serviço, pelo meu fornecedor ali, e eu simplesmente consumo. Eu não tenho que me preocupar com hardware, com rede, com armazenamento. Eu não tenho que me preocupar com servidor, com virtualização, com instalação do software, com aplicação, com backup, nada disso. Eu tenho que simplesmente autenticar e utilizar. Um exemplo desse cara é o Office 365. Eu não tenho que me preocupar em instalar o Office, nada disso. Eu vou lá e acesso o Office. Um outro exemplo, Google Drive. Cara, eu não tenho que me preocupar em qual disco que eu estou armazenando, em qual unidade, em fazer backup. Backup é bom fazer, tá? Backup você pega ali, né, bota num HDzinho físico aqui, é interessante.

**[07:54]** Mas, enfim, backup na nuvem, lá no Google, você não tem que se preocupar. Quem vai fazer isso é o Google. Então, você tá consumindo ali um software como o serviço. Você só tem que se preocupar, é claro, com a sua autenticação, dar acesso para qualquer um, cuidar ali do compartilhamento dos recursos que você inseriu naquele software. Então, esses modelos aqui são os modelos de serviço para computação em nuvem. Você vê que é muito mais do que simplesmente pegar o servidor e colocar lá no Cloud Provider e sair utilizando. Você tem diversas possibilidades quando a gente fala em relação à computação em nuvem e a serviços de nuvem. Agora vamos entender um pouquinho quais são os principais erros que acontecem quando você adota esse tipo de serviço, quando você começa a dar os seus primeiros passos na nuvem para que você não caia neles.

---

← [Vantagens no uso de computação na nuvem](../m01-introducao-a-cloud/dp14-m01-a03-vantagens-no-uso-de-computacao-na-nuvem.md) · [Principais erros quando começa com Cloud](../m01-introducao-a-cloud/dp14-m01-a05-principais-erros-quando-comeca-com-cloud.md) →
