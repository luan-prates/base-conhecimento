---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Outras formas de criar o seu Kubernetes"
aula: 4
titulo: "Kubeadm - Instalação do Container Runtime"
duracao: "08:08"
status: transcrita
conteudo_id: 663
video_id: "87dd0770-831c-4800-87e0-603f4c9e1a58"
temas: []
---

# Kubeadm - Instalação do Container Runtime

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Outras formas de criar o seu Kubernetes](dp06-m05-outras-formas-de-criar-o-seu-kubernetes.md)

← [Kubeadm - Criação das Máquinas na Digital Ocean](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a03-kubeadm-criacao-das-maquinas-na-digital-ocean.md) · [Kubeadm - Instalação do kubeadm, kubelet and kubectl](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a05-kubeadm-instalacao-do-kubeadm-kubelet-and-kubectl.md) →

## Conteúdo

```text
    Páginas do KubeAdm:
    https://kubernetes.io/docs/setup/production-environment/tools/kubeadm/install-kubeadm/

    https://kubernetes.io/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/

    Link para cadastro na Digital Ocean com créditos:
    http://m.do.co/c/38c0942c6570

    Link do manual de instalação:
    [https://highfalutin-vulture-304.notion.site/Instala-o-com-Kubeadm-8ce4f709872342ff848a4df77e53618d?pvs=74](https://www.notion.so/8ce4f709872342ff848a4df77e53618d?pvs=21)
```

## Transcrição

**[00:00]** Bom, show de bola. Então agora que eu tenho as três máquinas conectadas, vou começar a instalação. O primeiro passo é instalar o Container Runtime. É a ferramenta que vai criar e executar containers em cada máquina aqui do meu cluster Kubernetes. Eu posso utilizar diversas soluções no mercado, como eu já disse antes. As duas principais são o ContainerD e o Cryo. No caso, eu vou utilizar aqui o container de ok o ponto muito importante aqui um recurso que vai ajudar bastante aqui na hora de fazer essa instalação já que eu tenho que fazer a instalação disso nas três máquinas é habilitar aqui ó o multi exec então eu venho aqui ó na barra aqui de opções e eu tenho multi exec então ele vai colocar aqui para executar o mesmo comando em todas as máquinas que tiverem aqui com a aba ativa e você habilitou aqui o multi exec deixa eu até fazer um zoom aqui ó se eu vir aqui ó cria ele vai fazer em todas como eu disse tem diversas soluções hoje para Linux para mac que fazem isso também é só você adotar uma e fazer a fabrício não conseguiu então porque não quero caso eu tenho que executar todo esse passo a passo que a gente vai fazer aqui nesse vídeo em cada uma das máquinas mas utiliza uma ferramenta como essa que vai te ajudar bastante bom então vamos lá a gente vai fazer aqui a instalação.

**[01:25]** O primeiro passo é habilitar alguns módulos do kernel do Linux. Eu vou ter que habilitar o overlay, que vai fazer ali o gerenciamento das camadas do file system e o br-netfilter, que é um módulo de rede usado para garantir a comunicação de rede do kubernetes dos containers certo então eu vou pegar aqui o comando que vai tá aí no material complementar que o link vai estar aí embaixo e vou colar aqui ó vou colar esse comando onde eu executo aqui uma alteração no arquivo de container de config, eu vou criar esse arquivo para carregar os módulos do kernel, e vou criar esse arquivo container de config, e vou habilitar aqui os módulos, executo, beleza, ele já fez aqui para mim, e agora eu vou fazer aqui as configurações num arquivo em relação ao br-netfilter então eu vou colar aqui que que eu tô fazendo aqui eu tô é habilitando as redes bridge né no caso pelo IP tables e tô habilitando aqui os pacotes tanto do ipv4 quanto do ipv6 certo utilizando esses dois encaminhamento de pacote tanto por ipv4 quanto o ip é versão 6 certo então vou executar aqui certo ok eu não queria aqui certo então feito isso que que eu vou fazer eu vou fazer agora a instalação do container de

**[03:09]** exatamente vou pegar e os pacotes fazer instalação e tudo mais certo a primeiro também tem que executar aqui o comando para carregar na as configurações que eu acabei de fazer beleza e já fez aqui e agora a gente vai fazer a instalação do containerd um ponto muito importante aqui é o seguinte a partir da versão 1.26 do kubernetes o CRI o container runtime interface ele mudou para a versão final antes era a versão Alpha, o protocolo de comunicação com o container runtime. Então, é importante do 1.26 para cima do Kubernetes, você utilizar o container de 1.6 em diante, certo?

**[03:56]** Você não utilizar o 1.5. Se for anterior, não tem problema, certo? Então, vamos fazer isso. E para fazer a instalação do 1.6 para cima, eu preciso adicionar aqui o repositório de pacotes do Docker. Pô, Fabrício, mas eu vou adicionar o repositório de pacotes do Docker para instalar o container de... Vai, lembra que o Docker, ele por dentro, ele também tem um container de... Se de você não sabe disso vê lá na nossa aula de docker onde eu falo sobre o container de a fundo então o que que eu vou fazer eu vou pegar aqui os comandos né que basicamente é adicionar aqui pacote adicionar a chave atualizar repositório adicionar repositório por aí vai novamente tá aí no material complementar executo aqui ele vai fazer aqui todo todo o processo de adicionar certificado atualizar pacote adicionar o repositório e fazer a instalação esse processo aqui demora um pouquinho mas vamos esperar ele terminar aqui terminar aqui a beleza vamos ver deixa eu dar um enter aqui a deixa eu ver aqui no caso qualquer que restart aqui tanto faz beleza ele vai fazer aqui o processo Deixe ele terminar aqui de instalar.

**[05:26]** Vamos lá. Beleza. Ele está terminando de fazer a instalação. Aqui eu tenho que restart tá esse serviço beleza foi então agora eu tenho o contêiner de rodando seu ver aqui é e executar o systemctl status container-g. Olha lá, eu tenho o container-g rodando, certo?

**[06:13]** Então, aqui a gente conseguiu instalar o container-g. Mas, eu tenho que fazer algumas alterações aqui e definir algumas configurações do container de e aí para isso eu vou executar o próximo comando que vai carregar as configurações padrões na do container de e vai definir aqui no arquivo etc container de config ponto t o ml executo ele vai mostrar aqui as configurações então toda configuração básica do container de já é feita aqui mas eu tenho que fazer o seguinte também eu tenho que fazer algumas alterações na verdade é uma alteração só eu tenho que alterar aqui é o sistema o se estende para ele trabalhar com o cgroup driver né que é justamente o driver para gerenciar os recursos dos meus containers.

**[07:06]** E para isso, eu tenho aqui um comando seed que troca esse parâmetro para mim. Eu vou trocar aqui o systemdc group de falso para verdadeiro. Eu vou habilitar o systemdc group, novamente, para ele conseguir gerenciar os recursos do container caso você não faça isso ele vai dar erro lá na instalação do kubernetes então se você tiver erro lá na frente pode ser isso aqui então é muito importante você executar tá aí no nosso material complementar certo e aí depois disso eu vou vir aqui e vou restartar aqui o container de. Certo? Ele já restartou. Agora eu verifico aqui de novo com o systemctl status container de.

**[07:58]** Aqui, ó. Se o container de estiver rodando, beleza. Vamos passar para o próximo passo que é a instalação do kubedm, do kubelet e do kubectl.

---

← [Kubeadm - Criação das Máquinas na Digital Ocean](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a03-kubeadm-criacao-das-maquinas-na-digital-ocean.md) · [Kubeadm - Instalação do kubeadm, kubelet and kubectl](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a05-kubeadm-instalacao-do-kubeadm-kubelet-and-kubectl.md) →
