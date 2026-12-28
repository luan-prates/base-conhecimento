---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Api Gateway"
modulo: "Balanceamento de carga"
aula: 6
titulo: "Demonstração"
duracao: "05:24"
status: transcrita
conteudo_id: 16241
video_id: "d2983c9a-2723-4b3b-8b72-3ed8994fe59a"
temas: []
---

# Demonstração

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Api Gateway](../f408-api-gateway.md) › [Balanceamento de carga](f408-m03-balanceamento-de-carga.md)

← [Criação de load balancers](../m03-balanceamento-de-carga/f408-m03-a05-criacao-de-load-balancers.md) · [Tipos de balanceadores](../m03-balanceamento-de-carga/f408-m03-a07-tipos-de-balanceadores.md) →

## Transcrição

**[00:00]** Agora que a gente conheceu um pouco dos algoritmos de balançamento de carga, vamos para a nossa primeira demonstração. A ideia aqui é a gente só observar o comportamento de dois balançadores de carga que a gente vai acabar criando lá na Amazon. Um que vai estar no modo Round-Robin e um outro que vai estar no modo Round-Robin, só que com configuração de pesos. Aqui está um desenho da topologia de infraestrutura, onde a gente vai provisionar inicialmente uma VPC. Dentro dessa VPC teremos quatro subnets, sendo duas públicas e duas privadas, onde a gente vai configurar um Internet Gateway para permitir que os nossos servidores EC2 que vão estar configurados com Apache consigam sair para a internet para poder baixar os pacotes de instalação e a gente conseguir fazer o setup desses dois nós.

**[01:00]** Onde a gente vai ter a configuração de um NAT gateway para permitir que esses servidores que estão em uma rede privada consigam alcançar a saída para a internet e a gente vai ter a configuração de um NAT Gateway para permitir que esses servidores que estão em uma rede privada consigam alcançar a saída para a internet. E a gente vai ter dois Applications Load Balancers. Aqui só está expresso um deles, que são com peso, onde a gente vai configurar um com 20% e um com 80%, mas vão ser dois Applications Load Balancers na prática. mas vão ser dois Application Load Balancers na prática. Aqui eu vou deixar disponível, junto com o conteúdo, esse README e também os módulos referentes ao CloudFormation que a gente vai utilizar para provisionar. Aqui, como vocês podem ver, temos aqui alguns parâmetros de definição, como zonas de disponibilidade, CDR Block para VPC, para subnets, imagens padrões que a gente vai utilizar na Amazon no provisionamento, no caso vai ser umação de VPC, subnets, criação de internet gateway, criação de NAT gateways, tabelas de rotas, configuração de instances de roles, para instance profile, para dar permissões para as máquinas EC2, grupos de acesso, que são security groups, e configurações da própria instância, que aqui a gente já faz um script de user data, para configurar o nó com a instalação de uma parte e criando ali um setup de virtual host.

**[02:50]** E aqui tem o segundo nó também. Indo agora para a parte de provisionamento, então aqui eu já deixei aqui umas instruções de pré-requisitos, que aqui a gente tem a necessidade de ter uma conta Amazon, caso você de fato queira fazer esse provisionamento para teste. As credenciais de acesso com os componentes que a gente está usando aqui para que você de repente consiga definir ali uma policy ou um grupo de acesso que tenha essas permissões. Ter ali o AWS CLI devidamente instalado e aqui para um dos laboratórios que a gente vai fazer mais à frente seria necessário ter uma public host zone com um DNS válido e aí quando a gente chegar lá vocês vão entender o porquê aqui um disclaimer acho que pelo fato de a gente estar provisionando ali na Amazon eu procurei usar recursos que estão na free tier mas dependendo do estado acho que pelo fato de a gente estar provisionando ali na Amazon, eu procurei usar recursos que estão na Free Tier, mas dependendo do estado da sua conta, pode ser que tenha alguma ocorrência mínima de custo, não é nada exorbitante, mas é só para poder avisar que isso pode acontecer. E aqui vamos para o primeiro lab, como eu comentei, então nesse primeiro lab a gente vai provisionar aqui dois balançadores de carga com esses nós EC2, e aqui tem o passo a passo da execução, então eu vou começar a execução aqui fazendo o provisionamento desse primeiro módulo do CloudFormation.

**[04:20]** Então vamos aqui, vou para o terminal, já tô na pasta onde tem já os meus arquivos e o readme e também eu deixei um draw.io com os desenhos das infraestruturas para referência. Então vou colar aqui o comando, vou começar o provisionamento. comando, vou começar o provisionamento beleza, então a stack foi criada já estou logado na minha conta da Amazon, já em Virginia que é onde a maioria dos provisionamentos que a gente vai fazer será nessa região então vou vir aqui em CloudFormation e aqui Então, vou vir aqui em CloudFormation.

**[05:11]** E aqui a stack já está com a sua criação em progresso. Todos os recursos vão estar prefixados com esse nome de stack, ok? Assim que ele finalizar, eu retorno aqui para a gente continuar os nossos testes.

---

← [Criação de load balancers](../m03-balanceamento-de-carga/f408-m03-a05-criacao-de-load-balancers.md) · [Tipos de balanceadores](../m03-balanceamento-de-carga/f408-m03-a07-tipos-de-balanceadores.md) →
