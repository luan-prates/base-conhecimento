---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Terraform"
modulo: "Criando cluster Kubernetes"
aula: 14
titulo: "Criando mais um node group"
duracao: "09:00"
status: transcrita
conteudo_id: 7313
video_id: "40208a61-b28e-480e-bc50-9da0bd492871"
temas: []
---

# Criando mais um node group

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Terraform](../f311-terraform.md) › [Criando cluster Kubernetes](f311-m03-criando-cluster-kubernetes.md)

← [Criando Workers para o Cluster](../m03-criando-cluster-kubernetes/f311-m03-a13-criando-workers-para-o-cluster.md) · [Criando Kubeconfig](../m03-criando-cluster-kubernetes/f311-m03-a15-criando-kubeconfig.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No nosso vídeo anterior a gente estava criando o nosso worker, ia demorar um tempinho, então a gente encerrou por ali, mas agora a gente vai continuar aqui a nossa saga, legal? Então vamos lá! Seguinte, como você pode ver, não demorou muito, demorou dois minutos e 40 segundos para criar as nossas máquinas. Então vamos dar uma olhada aqui nessas máquinas que ele criou, vamos lá! Então vamos aqui no nosso EKS, vamos dar um atualizar, e agora aqui você consegue ver que a gente tem aqui o Node 1, desired size aqui pra gente, legal? Se eu entrar nesse meu Node 1, eu vou ver as minhas máquinas que ele criou aqui, Node. Ele criou duas máquinas que estão rodando aqui com o padrão T3 Medium. Wesley, mas onde que está essa parada? Você não falou nada, você não especificou o tipo de máquina, então esse padrão, esse tipo é o padrão do que a gente colocou, inclusive o tamanho do disco aqui também é padrão.

**[01:11]** Normalmente com o Kubernetes a gente não roda com disco grande, porque a gente tem a taxa volumes ali na máquina, mas de qualquer forma é isso que a gente acabou trabalhando, e a gente colocou no máximo acho que três máquinas. Vamos voltar aqui pra gente ver, aqui é o máximo quatro máquinas, mínimo duas, desejado duas, então ele está com duas máquinas, mas se a gente começar a colocar volume aí ele vai começar a escalar automaticamente aí pra gente. Então isso aí é um ponto importante pra você sempre se ligar. Agora Wesley, como é que funciona essa história de máquinas, o tipo das máquinas? Então se a gente for na documentação aqui, agora o bichinho não me manda pra documentação, né?

**[01:56]** Bom, vamos aqui pra documentação desse camarada então. Vamos aqui, vou terraform, deixa eu tentar buscar, será que ele busca por grupo aqui? Vamos ver se ele vai buscar. Aqui, EKS Node Group. No EKS Node Group você vai ver que é praticamente a mesma coisa que a gente acabou de fazer. Tá vendo a documentação aqui? Agora o que acontece? Quando a gente tem essa documentação aqui, você vai perceber que nós podemos mudar o tipo das variáveis, e a gente pode escolher inclusive qual zona de disponibilidade cada grupo vai estar aqui também. Mas a gente tem algo bem interessante, que são os dados opcionais que tem aqui. Instance Types, tá vendo?

**[02:52]** E aqui eu escolho os tipos de instâncias da Amazon. Então isso aqui é a grande sacada. Então, por exemplo, se eu chego aqui e falo que o meu Instance Type Instance Type eu tenho aqui, aqui eu vou poder trabalhar com os tipos. Aqui tá o padrão T3 Medium, né? Que ele tá rodando. Inclusive, fique ligado quais são os tipos que vão permitir pra você não gastar. Provavelmente com o T3 Medium não faz parte do Free Tier. Então toma cuidado pra você não tomar surpresa no cartão de crédito no final do mês. Deixa eu ver aqui, deixa eu ver uma coisinha.

**[03:40]** Instance Types Amazon Free Tier Free Tier Esse do Spricing aqui. Vamos ver se esse cara aqui. Um Demand, cadê? Poxa, Amazon, assim você faz a gente se enrolar, hein Amazon? Aqui Free Tier, Learning More. Aqui, ó. Aqui ele mostra tudo que você tem de Free Tier aqui pra Amazon, tá? E aqui ele mostra quais máquinas que fazem parte do Free Tier. Opa, eu cliquei e não deveria ter clicado, né? Aqui, ó. Nesse momento, Fit 1 Micro ou T3 Micro, tá? Dependendo da região.

**[04:31]** Então pra você não gastar e poder utilizar aqui durante 12 meses até 750 horas, você pode tentar subir esses caras aqui com T3 Micro ou T2 Micro, tá? Vamos fazer um teste aqui, vamos ver se dá pra subir com esses camaradas. Então eu vou fazer o seguinte, eu vou duplicar esse cara aqui. Esse cara aqui. Vou colocar Node 2. Node 2. E eu vou colocar T3 Micro aqui pra gente. É o micro que ele tá colocando, né? Aqui pra gente e etc. Vou salvar e vamos ver se ele vai botar pra criar ou se não é possível criar micro máquinas no Kubernetes.

**[05:24]** Aqui, Atribute. Instance Types, eu acho que é uma lista, né? Vamos ver se é uma lista mesmo. Vamos lá. Aí, vamos ver se ele vai conseguir criar a T3 Micro pra gente aqui, ó. Aí ele criando, você já sabe que pra você não gastar grana, sobe somente no formato T3 Micro pra garantir que você não vai gastar uma graninha aí, ó. Ele tá criando, tá?

**[06:10]** Então, aí que tá. Então ele tá criando aqui o nosso Node Group 2, mas é bom a gente ver porque vai ficar legal pra gente conseguir entender como é que ele tá criando. Vai ficar legal pra gente conseguir entender como é que ele vai criar. Então vamos chegar aqui na AWS, cadê o nosso EKS? Tá aqui. Então aqui a gente tem os nodes e a gente vai começar a ver ele provavelmente criar outras máquinas de outros nodes que ele vai começar a fazer. Curso aqui, ó. Node Group 2, tá vendo? Ele tem dois Node Groups. O Node Group 1 com duas máquinas, tamanho desejado. Aqui tá Active e aqui tá Creating, né? Deixa eu entrar aqui, clicar nos nodes. Ele deve tá criando as máquinas nesse tamanho, mas aqui já tá mostrando aqui pra ele que as máquinas são dos T3 Micro.

**[07:00]** Então perceba que eu posso criar diversos Node Groups. Nos Node Groups eu escolho a regra de escala, de auto-scaling, e eu escolho os tipos de máquina. E aí você que vai conseguir trabalhar. Lembrando que você também pode escolher a zona de disponibilidade que você quer que essas máquinas rodem aí também. Lembrando que você pode escolher apenas as zonas de disponibilidade baseadas também nas zonas de disponibilidade que você setou na sua subnet, tá? Senão vai dar ruim. Show de bola? Então vamos ver quanto tempo ele vai demorar pra criar esse camarada aqui. São três máquinas. Olha aqui, ó. As máquinas já foram criadas, elas não estão prontas ainda, ou seja, pra entrar no cluster Kubernetes, elas ainda não estão prontas, mas elas estão criadas.

**[07:53]** Então ela deve tá rebutando, subindo e fazendo o join lá no nosso cluster principal. Então daqui a pouquinho, ó, uma aqui já tá pronta, e a outra aqui daqui a pouquinho já tá pronta aqui pra gente também. Vamos lá. Criando. Aí, tá pronto aqui pra gente, vamos ver se aqui ele já finalizou. Ele deve tá finalizando os detalhes aqui até pegar a confirmação aqui pra gente. Vamos ver se vai demorar dois minutos e quarenta segundos também, que foi o que demorou. Ah, demorou dois e vinte e nove. Dez segundos a menos. Então agora, galera, a gente tá com quatro máquinas rodando na AWS dentro do nosso cluster, dividido em dois node groups aqui que a gente tá trabalhando.

**[08:43]** Show de bola? E agora, o que a gente tem mais pra fazer? Tem mais coisa pra fazer, ok? Eu quero acessar o meu cluster aí, tá? Vamos ver se a gente consegue fazer o nosso cluster botar pra rodar. Então no próximo vídeo a gente vai ver isso. Abraços!

---

← [Criando Workers para o Cluster](../m03-criando-cluster-kubernetes/f311-m03-a13-criando-workers-para-o-cluster.md) · [Criando Kubeconfig](../m03-criando-cluster-kubernetes/f311-m03-a15-criando-kubeconfig.md) →
