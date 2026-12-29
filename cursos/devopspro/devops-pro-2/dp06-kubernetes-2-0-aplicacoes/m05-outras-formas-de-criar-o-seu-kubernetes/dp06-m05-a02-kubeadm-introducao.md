---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Outras formas de criar o seu Kubernetes"
aula: 2
titulo: "Kubeadm - Introdução"
duracao: "10:48"
status: transcrita
conteudo_id: 660
video_id: "785ca498-d956-4739-9f79-1df2feb0ba7b"
temas: []
---

# Kubeadm - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Outras formas de criar o seu Kubernetes](dp06-m05-outras-formas-de-criar-o-seu-kubernetes.md)

← [Introdução](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a01-introducao.md) · [Kubeadm - Criação das Máquinas na Digital Ocean](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a03-kubeadm-criacao-das-maquinas-na-digital-ocean.md) →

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

**[00:00]** Bom, vamos lá. Então vamos começar aqui com a primeira forma de criação que nós vamos falar nesse capítulo, que vai ser o modelo on-premise. No modelo on-premise, eu estou fazendo a criação do meu Cluster Kubernetes do absoluto zero. Eu estou pegando ali minhas máquinas, máquinas virtuais, máquinas físicas, não importa. Você pode, inclusive, se você já conhece o LXD, que é a forma de construir containers na sua máquina, simulando máquinas virtuais, você pode utilizar o LXD para isso também. Mas a ideia dessa forma de construção é pegar um modelo on-premise para data centers, para ambientes em que você não vai utilizar o ambiente de cloud.

**[00:47]** E nós vamos utilizar aqui o KubeADM, que é a principal ferramenta para isso, porque ela foi criada ali pela mesma equipe que cria ali, cuida do Kubernetes, certo? Então, vamos lá. Só para a gente revisar um pouquinho a forma on-premise de criação de um cluster. Quando a gente fala da criação on-premise, deixa eu até abrir aqui a imagem separado. Todos esses elementos da arquitetura do Kubernetes, que a gente já falou. O control plane, fazer a instalação de cada elemento ali, de cada máquina do Cluster Kubernetes, inserir aí o control plane, inserir os worker nodes, cuidar aqui de cada elemento do Cluster Kubernetes, vai ser responsabilidade sua.

**[01:36]** Então, você vai ser responsável por escalar os nós, escalar os control planes, garantir ali que vai ter a conectividade entre todos eles, fazer a aplicação de patch de segurança não só no Cluster Kubernetes, mas também no Linux. E quando a gente fala nisso, você vai ter que fazer todo esse processo, garantindo a alta disponibilidade do Cluster, garantir que as aplicações não vão cair. estabilidade do Cluster, garantir que as aplicações não vão cair. Então eu recomendo que você utilize esse modelo só se você tiver uma equipe e você já tenha um conhecimento em Kubernetes, tanto você quanto a galera da sua equipe, porque vai demandar mais esforço, vai demandar mais trabalho, além é claro de garantir as aplicações rodando no cluster, certo?

**[02:26]** Então, como eu disse, a gente vai utilizar aqui o KubeADM, que é essa principal ferramenta hoje para criar clusters Kubernetes nesse modelo on-premise. Você pode trabalhar com outras ferramentas como RKE, KubeSpray, não tem problema, mas a gente não vai falar sobre eles aqui no nosso curso de Kubernetes, certo? Aqui o foco é montar um modelo mais simples. Então, o que a gente vai fazer aqui? Nós vamos criar um modelo parecido com esse aqui. Nós vamos criar aqui um control plane e dois worker nodes. É importante o seguinte, esse modelo, vou reforçar aqui para você ele não é para produção porque como eu já disse antes para você rodar no ambiente de produção onde você tenha alta disponibilidade onde você tem a resiliência do cluster não da aplicação você precisa ter mais de um control plane todo esse conteúdo a gente vai falar lá em Kubernetes Administração.

**[03:26]** O foco aqui é que você tenha uma ideia da criação desse modelo e entenda esses elementos aqui na prática comigo, certo? No caso aqui, eu vou utilizar três máquinas. Uma vai ser o control plane e duas vão ser aqui os worker nodes. Como eu disse, você pode rodar em qualquer ambiente. Você pode criar o seu ambiente de forma virtualizada, seus servidores físicos, as suas máquinas aí na sua casa, seu laboratório, não tem problema nenhum. No caso aqui, eu vou utilizar a Digital Ocean, que é um grande serviço de nuvem. Eu não posso dizer que é um dos principais, porque ele não está ali na trindade, não é AWS, Azure, nem Google, mas ele é, sim, um serviço de nuvem menor, mas muito utilizado no mercado, principalmente por desenvolvedores de software.

**[04:20]** O link dele vai estar aqui, mas deixa eu abrir aqui em aba anônima para você ver. Essa é a página aqui do produto, do serviço. E normalmente eles têm aqui um link para você fazer o seu primeiro cadastro e ter ali de 100 a 200 dólares para utilizar na DigitalOcean. Eu vou colocar o link aqui embaixo eu não sei se ele vai estar ativo no momento em que você estiver assistindo aqui esse vídeo mas caso ele esteja ativo você pode entrar lá fazer o seu cadastro colocar o seu cartão de crédito e você vai utilizar numa boa qualquer coisa se não estiver ativo dá esse feedback pra gente lá na comunidade que eu prometo que eu vou procurar outros links caso existam, beleza?

**[05:09]** Caso tenha aí, certo? Um ponto importante, você tem que ter um cartão de crédito internacional porque ele faz a validação ali se você é realmente uma pessoa e tal. Se você não tiver um cartão de crédito internacional não utiliza é cartão de crédito você pode ter um cartão pré-pago colocar ali pode colocar sei lá vai um dólar só para ele fazer verificação ali se você é você que vai cobrar um dólar e depois vai te devolver mas a princípio se tiver e os créditos em dólares de crédito por, pô, dá pra muita coisa. Se não tiver, cara, coloca ali um crédito razoável, bota, sei lá, vai, 10 dólares, você vai ver que dá pra fazer muita coisa. E você consegue ir fazendo esse controle de consumo e é importante o seguinte, quando a gente fala num ambiente de nuvem, você vai ser cobrado pelo que você consome. Então, cuidado pra você não deixar nenhum elemento ali rodando depois que você estuda.

**[06:08]** Eu vou mostrar aqui como fazer, como fazer aqui a criação. A gente vai fazer aqui o uso também da DigitalOcean no nosso ambiente de Kubernetes como serviço, mas a gente já vai dar aqui os primeiros passos aqui. Ah, Fabrício, eu não quero utilizar a DigitalOcean. Você pode utilizar Azure, você pode utilizar AWS, você pode utilizar Google, você pode utilizar seu ambiente local sem problema nenhum. O importante é que você tenha três máquinas, certo? Onde cada máquina tem ali pelo menos duas vcpus e dois gigas de RAM. No caso aqui, eu vou utilizar o Ubuntu 22.04. Recomendo que você utilize ele também, porque pode ter alguma diferença em relação ao pacote ou ao URL que você vai utilizar para fazer a instalação do seu ambiente.

**[07:02]** No caso aqui, eu não vou me preocupar com firewall, então eu vou deixar aqui todas as portas abertas. Para falar mais sobre firewall, comunicação de portas, Kubernetes administração, nós vamos ter isso em mais detalhes.04, dois VCPUs, dois gigas de RAM e essas máquinas precisam se comunicar entre si, certo? No decorrer aqui da nossa aula, dos comandos, dos espaços de execução e de criação do nosso ambiente, vão ter vários comandos que você vai ter que digitar eu vou ter que digitar aqui também é todos esses comandos voltar no material complementar de instalação que vai estar aí embaixo é um link que vai disparar para um motion onde eu sempre atualizo na conforme a versão ali do kubernetes vai atualizando eu vou atualizando esse material também então putz deu algum problema aqui algum comando e tal foi diferente confere essa documentação que ela vai estar sempre atualizada mas a idéia que esse setup que sempre seja atualizado caso tenha alguma alteração qualquer coisa feedback lá na comunidade comenta lá no fórum, fala comigo que a gente resolve.

**[08:26]** Beleza? Então, fechado. Ah, ponto muito importante. O que eu vou fazer aqui? Eu aqui no caso, eu vou trabalhar com essa ferramenta aqui, chamado MOBA Externe. É uma ferramenta que é utilizada para você fazer acesso via SSH em máquinas remotas. Ele funciona em ambiente Windows, certo? Então, eu no caso aqui, eu utilizo o Windows com WSL, mas por acaso, eu não vou utilizar aqui o WSL, porque essa ferramenta me ajuda bastante aqui na hora de gerenciar ambiente remoto, eu consigo criar aqui vários se você tiver utilizando o ambiente Windows você pode utilizar também só tem entrar aqui no site deles vou colocar aí o link também certo e deixa eu entrar aqui ó MOBA externo né ele vai estar aí embaixo também a Fabrício eu quero utilizar o put pode utilizar o put. Ah, Fabrício, eu quero utilizar o Put. Pode utilizar o Put tranquilamente.

**[09:27]** Ah, Fabrício, eu quero utilizar o terminal do Linux. Pode utilizar também. A ideia é a mesma. Ah, quero utilizar o Mac. Também não tem problema nenhum. O que eu recomendo para você é utilizar uma ferramenta de terminal que consiga executar o mesmo comando em vários terminais diferentes porque aqui eu vou ter que executar o mesmo comando várias vezes nas três máquinas então isso ajuda bastante no caso do Linux eu gosto do Tilex certo eu acho que até tem ele aqui já instalado é deixa eu ver aqui eu acho que é assim aqui ó eu tenho tigre que me ajuda nisso também eu consigo criar aqui ó e trabalhar com vários terminais e eu consigo conectar uma boa mas é que no caso eu realmente gosto bastante aqui do do moda então é ele que eu vou utilizar, mas, novamente você pode utilizar o que for melhor pra você, beleza?

**[10:30]** Então, ok monta aí o seu ambiente instala o MOBA se você for instalar, faz a sua conta na DigitalOcean que agora a gente vai pular pro próximo vídeo, criar as máquinas, fazer toda a conexão e montar o nosso cluster Kubernetes, fechado? Vamos lá!

---

← [Introdução](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a01-introducao.md) · [Kubeadm - Criação das Máquinas na Digital Ocean](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a03-kubeadm-criacao-das-maquinas-na-digital-ocean.md) →
