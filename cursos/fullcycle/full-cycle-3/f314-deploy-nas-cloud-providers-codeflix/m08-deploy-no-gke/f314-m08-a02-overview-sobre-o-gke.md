---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Deploy nas Cloud Providers - Codeflix"
modulo: "Deploy no GKE"
aula: 2
titulo: "Overview sobre o GKE"
duracao: "07:15"
status: transcrita
conteudo_id: 15002
video_id: "83203d1e-5f96-4c6a-b5af-3b3f105f2a60"
temas: []
---

# Overview sobre o GKE

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Deploy nas Cloud Providers - Codeflix](../f314-deploy-nas-cloud-providers-codeflix.md) › [Deploy no GKE](f314-m08-deploy-no-gke.md)

← [Introdução](../m08-deploy-no-gke/f314-m08-a01-introducao.md) · [Criando o primeiro Cluster](../m08-deploy-no-gke/f314-m08-a03-criando-o-primeiro-cluster.md) →

## Transcrição

**[00:00]** Bom pessoal, antes de nós criarmos o nosso primeiro cluster no GKE, eu gostaria de falar um pouco sobre precificação, sobre custos, porque é muito importante antes de nós começarmos a utilizar um determinado serviço em um Cloud Provider, nós entendermos pelo que nós seremos cobrados. Eu estou aqui com a página inicial, com a página principal da documentação do GKE, e nós podemos navegar um pouquinho mais abaixo, onde nós teremos as informações de preço, de custos. Nós temos primeiro algo que nos deixa bastante animados, uma free tier, para nós que estamos aprendendo, é bem interessante termos uma free tier aqui, e nós temos no GKE, mas para nós entendermos essa free tier, vamos falar um pouquinho aqui sobre as edições antes, tá bom? Nós temos a Standard Edition e a Enterprise Edition, que nada mais é do que a estandar de lixão com algumas funcionalidades a mais por essas funcionalidades são mais aplicadas a empresas de grande porte tá fazem mais sentido empresas aí de grande porte então nós não iremos entrar muito em detalhes aqui nessa enterprise edition nós iremos simplesmente falar que existe um custo por vcpu por hora. Então você paga esse valor aqui para cada vcpu por hora que você está utilizando.

**[01:09]** Enquanto na standard edition, nós temos aqui 10 centavos de dólar por cluster por hora. Então cada cluster que você tem, você terá esse valor aqui sendo cobrado por hora de utilização, beleza? Porém nós estamos falando aqui somente do control plane, somente daquela parte que o cloud provider gerencia assim como nós temos ali no é já na WS tá bom somente control plane 10 centavos de dólar por hora que você utiliza não estamos falando dos workload fato que nós estamos rodando dos podes que nós estamos rodando ali da nossa aplicação. Bom, nessa parte do control plane é que entra a free tier, tá bom? Nós temos aqui por mês 74 dólares e 40 centavos de crédito para nós utilizarmos. Isso daqui é o suficiente para nós termos um cluster rodando 24 horas aí durante todo o nosso mês sem nós precisarmos pagar por essa taxa de gerenciamento, tá bom?

**[02:03]** Esses 10 centavos aqui é uma taxa de gerenciamento do control plane, mas se aplica somente quando nós temos um cluster que está em uma única zona de disponibilidade. Então, quando você não precisa de resiliência, não precisa que os seus nós estejam distribuídos através de várias zonas de disponibilidade em uma única região, você pode rodar ali seu cluster em uma única zona, então você tem essa free tier, tá bom? É o suficiente para nós termos um cluster. Agora nós temos a parte do data plane, a parte de compute, tá? Primeiro nós temos standard mode e autopilot mode. O standard mode é quando nós temos os nossos nós como sendo VMs. Nós provisionamos essas VMs e essas VMs compõem os nós do nosso cluster. E nós precisamos gerenciar essas VMs, tá bom? Nós somos cobrados de acordo com a tabela de precificação das VMs, das máquinas que nós estamos utilizando, de acordo com o tamanho dessas máquinas e assim por diante.

**[03:01]** Independente de quantos pods nós estamos rodando. Se nós temos ali um nó, uma máquina virtual ali, sei lá, com 12 GB de memória e com tantas CPUs, mas nós temos um único pod rodando, nós estamos consumindo ali 10%, por exemplo, dos recursos dessa VM, não interessa, tá? Nós somos cobrados pela máquina virtual inteira, pela VM inteira. Já no Autopilot Mode, todos os nós que compõem o nosso Data Plane Somos cobrados pela máquina virtual inteira, pela VM inteira. Já no Autopilot Mode, todos os nós que compõem o nosso Data Plan são gerenciados pelo GKE e nós somos cobrados simplesmente pelos pods que nós rodamos. Então, nós já não temos mais essa visão aí de nós, de VMs. Nós temos uma visão mais focada exclusivamente nos pods. Cada pod será precificado, será cobrado de forma individual, tá bom?

**[03:49]** Então, nós podemos obter mais alguns detalhes aqui, se nós navegarmos, por exemplo, até a free tier, onde ele vai explicar como funciona com mais detalhes essa free tier, mas não é nada diferente daquilo que eu já expliquei. Ele mostra aqui, por exemplo, que caso você utilize 744 horas do seu cluster em um mês, você não será cobrado por nada tá, quando se refere a taxa de gerenciamento do nosso control plane, beleza, nós temos aqui também detalhes, por exemplo ele vai falar aqui do standard edition, como funciona o enterprise com mais detalhes, o enterprise aqui realmente ele dá bastante detalhes, tudo que nós precisamos saber, ele entra um pouco na parte Compute, o Autopilot e o Standard, aqui no Autopilot é interessante notar o valor que ele cobra por pods, então para cada pod que você roda você tem um valor específico cobrado por hora, você pode visualizar aqui também por mês, então nós podemos mudar a região aqui para o S-IST2, vamos verificar aqui se eu consigo encontrar essa região, beleza, o S-IST1, melhor dizendo, e nós temos o valor aqui por mês, tá, 32 dólares, 4,85 centavos, para você rodar um pod utilizando esse item aqui, esse GKE Autopilot VCPoPrice, então nós estamos falando somente de VCPo, você tem um outro valor aqui de memória e você tem um outro valor aqui também de disco isso daqui são para pods de propósito geral, tá? Agora você tem também aqui esse Balanced Scaleout Compute Class Pods, que é uma classe um pouquinho diferente, que também tem aqui a sua própria precificação baseado em outros fatores, beleza?

**[05:32]** Você também pode ter aí alguns pods com alguns requerimentos específicos de hardware, melhor dizendo, onde você paga também por outros parâmetros aqui e outros valores. Então, existem muitas opções dentro do Autopilot. Mas, evidentemente, quando nós falamos do standard, nós temos uma flexibilidade muito maior, porque você pode ali escolher diferentes tipos de máquinas virtuais e diferentes tamanhos, e além disso, você também tem acesso a essas VMs, você pode customizá-las da forma como você precisa, tá bom? Então eu recomendo que você dê uma olhada aqui nessa documentação que é bem interessante inclusive tem aqui uma página que fala sobre como escolher o nosso modo de operação, e ele fala aqui por exemplo quando escolher o standard o standard mode ele fala aqui quando escolher o Standard ao invés do Autopilot e basicamente o que ele fala aqui é quando você precisa ter um controle mais granular nas configurações da sua VM, quando você precisa acessar a sua VM, por exemplo, através de SSH quando você precisa instalar ou modificar algum programa rodando nessas VMs.

**[06:45]** Então, é um nível de customização bem específico e bem granular. Por isso, eles recomendam, é recomendado você utilizar aqui o Autopilot. Beleza? Então, acho que já deu para nós entendermos essa parte de precificação, como nós seremos cobrados e todos os modos aqui que tem disponíveis no GKE certo? a partir da próxima aula aí nós já começamos de fato a colocar a mão na massa e iremos criar o nosso primeiro cluster portanto, vejo você lá

---

← [Introdução](../m08-deploy-no-gke/f314-m08-a01-introducao.md) · [Criando o primeiro Cluster](../m08-deploy-no-gke/f314-m08-a03-criando-o-primeiro-cluster.md) →
