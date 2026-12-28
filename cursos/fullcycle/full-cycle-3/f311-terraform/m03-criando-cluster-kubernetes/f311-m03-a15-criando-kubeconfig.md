---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Terraform"
modulo: "Criando cluster Kubernetes"
aula: 15
titulo: "Criando Kubeconfig"
duracao: "07:53"
status: transcrita
conteudo_id: 7314
video_id: "59f05d83-f4d8-4e9f-b08e-c4a45fdbae76"
temas: []
---

# Criando Kubeconfig

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Terraform](../f311-terraform.md) › [Criando cluster Kubernetes](f311-m03-criando-cluster-kubernetes.md)

← [Criando mais um node group](../m03-criando-cluster-kubernetes/f311-m03-a14-criando-mais-um-node-group.md) · [Criando deployment e destruindo cluster](../m03-criando-cluster-kubernetes/f311-m03-a16-criando-deployment-e-destruindo-cluster.md) →

## Transcrição

**[00:00]** Bom, pessoal, no nosso vídeo anterior, a gente botou as nossas máquinas para rodar. A gente criou mais um Node Group, botamos para rodar com uma especificação diferente ali que dá para você economizar uma graninha e tudo mais. Agora, o que a gente vai fazer? Nós vamos fazer o seguinte, nós temos que conseguir acessar o nosso cluster Kubernetes. E como que a gente vai fazer isso? A gente precisa daquele arquivinho nosso kubeconfig, ponto kube barra config, que é onde o Kubernetes vai buscar o kubectl para que a gente consiga acessar o cluster, legal? Então a gente vai resolver essa parada aqui, eu vou mostrar alguns detalhes que são específicos da Amazon também para você conseguir acessar, maravilha? Então vamos lá. Pessoal, primeira coisa que eu quero te falar é o seguinte, eu não sei se você lembra, mas quando a gente configurou os providers, eu falei que a gente ia utilizar o local provider e até agora a gente não usou na realidade, e por que a gente não usou?

**[00:59]** Porque tudo que a gente fez até agora veio da AWS, porém, contudo, entretanto, todavia, você vai perceber que agora chegou a hora. Eu vou criar um arquivo aqui chamado de outputs.tf, que aqui é onde a gente vai deixar os nossos outputs, porém, o nosso output, inclusive, também que a gente vai poder fazer, é utilizando aquele provider local para que ele gere aquele nosso arquivo do kubeconfig, porém, o que acontece? Novamente, galera, são coisas que você copia e cola aqui, porque eu mesmo copiei e colei. Por que eu estou dizendo isso? Porque a gente vai copiar e colar esse cara aqui, olha só que legal.

**[01:45]** Esse cara aqui, se você já mexeu com o Kubernetes, e eu acredito que já, já fez o nosso módulo de Kubernetes, o que acontece? No Kubernetes você tem um arquivo desse tipo aqui para que você consiga acessar o seu cluster, que é o seu arquivo de configuração, e esse cara aqui, basicamente, acaba sendo um template do nosso arquivo de configuração aqui do Kubernetes. Então, você vai ver aqui que ele tem a API version, cluster, cluster, aqui você vai ver que ele tem o endpoint do nosso cluster, aí você vai ver que ele tem o certificado, aí tem o nome, aí o nome do usuário, eu peguei o cluster name, coloquei aqui o cluster name também, e agora, aqui tem algo muito, mas muito importante mesmo, que eu quero que você guarde isso.

**[02:38]** Tá vendo aqui ó, AWS IAM Authenticator, guarde bem isso aqui, tá? Então, o que eu vou fazer? Eu vou salvar essa parada aqui, e agora, o que eu vou fazer? Eu vou fazer o seguinte, eu vou criar um resource aqui dentro, e esse resource, ele é daquele tipo local file, lembra que a gente mexeu com local file? Eu vou chamar esse cara aqui de kubeconfig, e esse kubeconfig por quê? Eu vou criar um nome, aqui um filename, chamado de kubeconfig, aqui pra mim, e eu vou criar o content dele, e o content dele, adivinha o que vai ser? Vai ser local.kubeconfig, que é esse cara aqui, local.kubeconfig, que eu acabei de criar, legal?

**[03:24]** E quando eu rodar essa parada aqui, ele tem que gerar o meu arquivo do kubeconfig, basicamente é essa a pegada. Então, vamos ver se isso aqui vai funcionar? Vamos. Então, vamos lá. Eu vou rodar aqui, o auto-approve, prontinho, rodou, e agora aqui, se você olhar, eu tenho o meu kubeconfig aqui, ó, e o meu kubeconfig é o meu kubeconfig, ó, que tem o endpoint da AWS, o certificado, tá? Então, olha só, guarda bem esse número pro endpoint, tá vendo? Se a gente for aqui no nosso cluster, for nos detalhes do nosso cluster, olha só o endpoint, 96.4.b.a.d, 96.4.b.a.d, tá vendo?

**[04:18]** O certificado autort, ls, ó, tá vendo? Aqui tá o certificado, e aqui, basicamente, estão as configurações aqui do nosso manifesto, legal? Bem, o que que acontece? Se você tentar rodar esse camarada, você não vai conseguir, por quê? Porque a Amazon, ela tem uma camada a mais de segurança aqui. Ela usa uma parada chamada de AWS IAM Authentication, Authenticator, o que que ela faz, basicamente? Você instala esse programa no seu computador, aí toda vez que você rodar um comando kubectl, ela roda esse IAM Authenticator e vê se o usuário que você tá logado, tá, basicamente é o cara que tem permissão pra acessar o cluster, pra não ter perigo, pra não ter ruim em relação a essa parte de segurança, tá? Então o que que nós vamos fazer agora?

**[05:06]** Eu vou te mostrar como é que você baixa esse cara aqui, ó, é a AWS IAM Authentication. Você vai fazer como, você já imaginou o que você ia fazer, você vai colocar isso aqui no Google, vai entrar no primeiro cara aqui, e aqui ele mostra como instalar pra Mac, como instalar pra Linux, como instalar pra Windows, basicamente, essa que é a pegada aqui, tá? Então basicamente é isso, você vai instalar esse cara, se você estiver rodando com Mac, usa o Homebrew, se estiver instalando Windows, dá pra instalar usando o Chocolate, tá? Ou você baixa e faz o processo aí de instalação. O grande ponto é que você tem que chegar capaz de rodar isso aqui no seu terminal pra garantir que isso aqui tá funcionando. Vamos rodar aqui, ó, pra você ver, eu já tenho instalado, tá vendo, ó?

**[05:56]** Então esse cara aqui, né, ele garante que a gente vai conseguir trabalhar. E olha só, init, ó, private key and kubeconfig files for the server, tá? Então agora, o que que eu vou fazer aqui no final das contas? Eu vou fazer o seguinte, eu vou dar um cp kubeconfig, pra onde? Pra barra .kube barra config, tá? Ou seja, eu vou substituir meu config atual do meu arquivo local pra eu tentar ter acesso ao Kubernetes. Então eu vou copiar, legal? Lembrando que você tem que ter o kubectl também aí no seu computador, né? E agora que eu substituí, eu vou dar um kubectl get nodes aqui pra mim, e olha só que maneiro, galera!

**[06:46]** Eu tô agora vendo as minhas quatro máquinas que estão de pé aqui pra mim. Resumindo a história, galera, a gente tá com o Kubernetes rodando e eu tô conseguindo acessar kubectl, get services, vou dar um get all aqui pra gente, ó. A gente não tem nenhum pod rodando, mas aqui a gente já poderia botar qualquer pod pra rodar, a gente poderia rodar um arquivo de manifesto e tudo mais, que a gente já conseguiria trabalhar aqui com o Kubernetes pra funcionar. Galera, botamos um cluster no ar totalmente aí rodando com o Terraform, tá?

**[07:33]** Sem dúvidas isso aqui já é um grande passo pra quem nunca tinha metido com o Terraform antes, tá? Então é realmente bem interessante tudo isso. Show de bola, galera? No próximo vídeo a gente vai falar de mais um detalhe e o nosso curso continua. Maravilha? Um grande abraço e até a próxima!

---

← [Criando mais um node group](../m03-criando-cluster-kubernetes/f311-m03-a14-criando-mais-um-node-group.md) · [Criando deployment e destruindo cluster](../m03-criando-cluster-kubernetes/f311-m03-a16-criando-deployment-e-destruindo-cluster.md) →
