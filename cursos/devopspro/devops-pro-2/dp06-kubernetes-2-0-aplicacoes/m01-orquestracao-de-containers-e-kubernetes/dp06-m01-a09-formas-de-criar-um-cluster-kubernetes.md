---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Orquestração de Containers e Kubernetes"
aula: 9
titulo: "Formas de criar um Cluster Kubernetes"
duracao: "10:50"
status: transcrita
conteudo_id: 631
video_id: "f8e6b99d-7b01-4315-8f90-5fffa58bab81"
temas: []
---

# Formas de criar um Cluster Kubernetes

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Orquestração de Containers e Kubernetes](dp06-m01-orquestracao-de-containers-e-kubernetes.md)

← [O que é e como funciona o Kubernetes HA?](../m01-orquestracao-de-containers-e-kubernetes/dp06-m01-a08-o-que-e-e-como-funciona-o-kubernetes-ha.md) · [Introdução](../m02-montando-o-seu-primeiro-ambiente/dp06-m02-a01-introducao.md) →

## Transcrição

**[00:00]** Show de bola! Então agora você sabe como é que é a arquitetura do Kubernetes, como é que funcionam as interfaces de comunicação, que você não pode trabalhar em produção com o Cluster Kubernetes sem alta disponibilidade. Mas como é que você pode criar um Cluster Kubernetes? Como é que você pode dar os primeiros passos com o Kubernetes, criando o Cluster para começar a exercitar, criar os seus laboratórios e executar as suas aplicações. Eu tenho três formas diferentes de criar um cluster Kubernetes. Eu tenho três tipos de Kubernetes que eu posso criar. O primeiro é o on-premise. É a forma, sei lá, não vou dizer mais comum, mas é que a gente pensa logo de cara, que é criar um Cluster Kubernetes do zero.

**[00:48]** Pegar nossas máquinas virtuais, pegar as nossas máquinas físicas, instalar o Linux e fazer ali todo o setup e preparar o nosso ambiente. Essa é a maneira mais complexa, a que dá mais trabalho para você criar e você tem a vantagem de que você tem total controle sobre o seu ambiente mas você também tem a desvantagem de que você tem total controle sobre esse ambiente que significa isso significa que tudo isso aqui que você tá vendo na arquitetura do kubernetes você vai ser responsável por criar e por gerenciar então atualização do cluster atualização do linux inserir máquina remover máquina para manutenção renovar certificado de comunicação tudo isso é responsabilidade sua então essa é a maneira como eu disse mais trabalhosa de se trabalhar com o Kubernetes.

**[01:48]** Tem muitos cenários que faz total sentido você utilizar, principalmente quando você tem ali o seu próprio data center. Mais um ponto muito importante que eu recomendo para você é não trabalhe com essa arquitetura, ou melhor, com essa forma de criação do cluster Kubernetes quando você está dando ali os primeiros passos, quando você conhece muito pouco ainda do Kubernetes, ou quando você tem uma equipe muito pequena. Porque gerenciar o Cluster dá trabalho, e se for só você fazer isso, brother, você não vai ter vida. Então, não é só eu que digo isso, diversas literaturas também aconselham não começar pelo on-premise, mas se você tiver essa necessidade, você pode utilizar tranquilamente.

**[02:34]** Eu tenho diversas formas de criar um cluster Kubernetes na maneira on-premise. Eu posso utilizar o kubeadm, que é a mais utilizada e que a gente vai ver no módulo de Kubernetes administração. Eu tenho também o RKE, que é uma ferramenta da Rancher. Eu tenho o KubeSpray, eu tenho o K3S, eu tenho o MicroK8S. Tem diversas soluções on-premise hoje no mercado que você pode utilizar. A segunda forma que eu tenho de criar um cluster kubernetes é utilizando ele como um serviço é utilizando o nosso cloud provider na aws, Azure, Google, Oracle, DigitalOcean não importa todos esses cloud providers eles têm lá o serviço de gerenciamento de Kubernetes e você solicitar a criação de um cluster Kubernetes.

**[03:26]** E aí, esse cluster Kubernetes funciona como um PaaS, como uma plataforma como serviço. Você não vai ter acesso direto às máquinas e aos recursos do Kubernetes. Você vai acessar o Kubernetes via kubectl. o kubernetes via kubectl então manutenção do cluster é troca de diversão é atualização em pet de segurança lado lindo ou então é a renovação de certificado tudo isso quem vai fazer pra você é o cloud provider você vai é apenas solicitar sejam feitas as operações e quem vai gerenciar isso é o Cloud Provider. Então, isso aqui, esse control plane, worker node, nada disso você vai gerenciar.

**[04:14]** Você vai, no máximo, definir qual vai ser o setup de cada máquina ali do worker node, o perfil de máquina que vai ser utilizado. Mas a criação do control plane, conexão, criação dos worker nodes vai ser o Cloud Provider que vai fazer para você. Essa é a forma que eu mais recomendo que você coloque para rodar um ambiente Kubernetes em produção, principalmente se você está começando, se você tem uma equipe mais enxuta e você não tem a necessidade de rodar isso localmente no seu data center, utilizar o Cloud Provider, utilizar o serviço de Kubernetes do Cloud Provider é uma excelente estratégia. A terceira forma que é que você mais vai utilizar aqui no curso é criar o seu cluster Kubernetes local.

**[05:02]** E para criar o seu cluster Kubernetesubernetes como um serviço como eu já disse os principais cloud providers hoje do mercado tem esse serviço de kubernetes o AKS é do Azure por exemplo o EKS da AWS você tem o OKE da Oracle GKE do Google e por aí vai então você olhando ali no seu cloud provider provavelmente você tem um serviço de Kubernetes gerenciado, é só utilizar ele. A terceira forma de criar um cluster Kubernetes é utilizando um recurso de criação local. Esse cara é o que você mais vai utilizar aqui na formação junto comigo. Boa parte do conteúdo aqui da formação eu utilizo esse setup local e ele funciona de uma forma que você consegue criar o seu ambiente kubernetes para estudar para fazer POC prova de conceito para você testar uma ferramenta para você desenvolver aplicações tudo isso o ambiente local vai trazer para você.

**[06:11]** E você pode trabalhar com diversas ferramentas que te dão a possibilidade de fazer esse setup. E você tem, inclusive, ferramentas que são utilizadas também por ambiente on-premise, como o K3S, o Micro K8S, todos esses caras que te ajudam a montar localmente. Eu recomendo três ferramentas para você utilizar aqui nesse cenário na verdade duas vou te falar que uma delas eu não sou muito fã mas se você quiser utilizar não tem problema nenhum é um gosto pessoal meu essas três ferramentas são o mini cube o k3d e o Kind. O Minikube é a ferramenta mais utilizada por conta de ser a ferramenta criada pela própria equipe do Kubernetes. Com ele você consegue trabalhar baseado em máquinas virtuais, em virtualização e também em containers.

**[07:00]** O que significa isso? Toda essa arquitetura aqui, todos esses componentes do Kubernetes, o Minikube vai criar para você. Então, vai facilitar muito a sua criação aqui, a sua gestão, principalmente quando você utiliza containers Docker. O Minikube trabalha dessa forma forma e também as outras duas ferramentas que eu recomendo, que são o K3D e o Kind, eles também trabalham da mesma forma. Ao invés de você criar ali as suas máquinas virtuais e conectar elas para criar um cluster, essas ferramentas criam containers docker. Então, o requisito para você trabalhar com elas é ter ali a ferramenta, claro, e você ter também o Docker instalado no seu ambiente.

**[07:51]** Mas, se você já está aqui fazendo o nosso treinamento, você já provavelmente tem aí instalado, certo? Por que eu não recomendo muito o Minikube? O Minikube é uma ferramentaenta que na minha opinião ele é bastante pesado. Eu já tive alguns problemas de performance aqui com o minikubi, então por isso que eu não recomendo. O Kind e o K3D são excelentes. A diferença entre os dois é que o Kind ele tem ali o seu setup, a sua criação do cluster Kubernetes baseado no kubedm. Então, o Kind é o mais próximo de um setup baseado em kubedm que você pode criar localmente. Ele tem também toda a sua configuração, otimização ali do setup do cluster via arquivo YAML.

**[08:44]** Então, você consegue criar ali um arquivo yaml com o ambiente que está sendo utilizado, você pode distribuir, você pode utilizar, versionar e é muito fácil de administrar o setup do kind. O K3D ele já tem ali o mesmo princípio, trabalha com containers docker também mas ele utiliza uma outra distribuição de kubernetes para criar ali o ambiente ele utiliza o K3S que é uma solução muito mais otimizada ela é muito mais leve de se trabalhar você consegue criar o seu cluster kubernetes utilizando sei lá lá, vai, 1 GB de RAM e uma vCPU. Se você tiver um setup desse, ele funciona. Que, inclusive, ele é utilizado para ambientes IoT.

**[09:31]** Então, como ele é baseado nessa distribuição, ele é muito leve. Então, você consegue utilizar numa boa. Tem ali as suas desvantagens, tem algumas limitações, principalmente em relação ao CNI, mas de uma forma geral funciona numa boa, certo? E a criação dele é toda via linha de comando, você não tem arquivo de configuração. É mais prático no dia a dia, porque você consegue utilizar a linha de comando, fazer toda a configuração via linha de comando, mas se você quiser distribuir o ambiente, distribuir o setup, já fica mais complexo, certo? Aqui na formação a gente vai utilizar diversas distribuições diferentes, mas eu vou sempre mostrar aqui, sei lá, vai, boa parte eu vou mostrar aqui no ambiente local mesmo para você economizar com serviços de nuvem, com serviços de terceiro.

**[10:27]** Mas é sempre bom você também rodar os seus testes no ambiente de cloud. Então, estuda, se desenvolve aqui utilizando o ambiente local e depois vai fazer o teste final no ambiente de cloud. Certo? Bom, então, entendido aqui essa parte introdutória, agora vamos começar a montar o nosso ambiente e dar os primeiros passos com o Kubernetes.

---

← [O que é e como funciona o Kubernetes HA?](../m01-orquestracao-de-containers-e-kubernetes/dp06-m01-a08-o-que-e-e-como-funciona-o-kubernetes-ha.md) · [Introdução](../m02-montando-o-seu-primeiro-ambiente/dp06-m02-a01-introducao.md) →
