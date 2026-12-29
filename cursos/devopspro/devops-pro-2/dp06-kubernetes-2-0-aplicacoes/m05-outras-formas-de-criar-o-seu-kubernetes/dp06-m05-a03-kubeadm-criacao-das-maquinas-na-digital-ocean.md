---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Outras formas de criar o seu Kubernetes"
aula: 3
titulo: "Kubeadm - Criação das Máquinas na Digital Ocean"
duracao: "09:43"
status: transcrita
conteudo_id: 661
video_id: "f16117f9-2735-4cff-9739-fcce115d6755"
temas: []
---

# Kubeadm - Criação das Máquinas na Digital Ocean

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Outras formas de criar o seu Kubernetes](dp06-m05-outras-formas-de-criar-o-seu-kubernetes.md)

← [Kubeadm - Introdução](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a02-kubeadm-introducao.md) · [Kubeadm - Instalação do Container Runtime](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a04-kubeadm-instalacao-do-container-runtime.md) →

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

**[00:00]** Show de bola! Então agora você já deve ter feito o cadastro na DigitalOcean, já colocou seu cartão de crédito, já tem acesso e já pode montar aqui as suas máquinas virtuais. Se você estiver utilizando outro ambiente de cloud, é só você fazer a mesma coisa que eu vou fazer aqui, a criação das máquinas e utilizar o seu ambiente. Se você estiver em um ambiente on-premises, você provavelmente já montou aí as suas máquinas já fez a conectividade delas de rede certo bom aqui no ambiente da digital hoje a primeira coisa que eu vou fazer é criar o meu par de chave SSH para poder trabalhar aqui e acessar as minhas máquinas certo então como eu tô no ambiente Windows que que eu vou fazer aqui eu vou abrir aqui o terminal do Windows no caso aqui eu não vou utilizar o WSL eu vou utilizar o PowerShell certo e eu vou utilizar o comando SSH keygen tá esse comando ele é utilizado para criar um par de chaves SSH que é utilizado para acessar máquinas remotamente.

**[01:06]** Se você não sabe o que é o SSH QGEM, não sabe utilizar acesso SSH, no nosso curso de Linux tem lá explicando passo a passo, tem um tópico referente a isso, então é só você assistir lá que você vai entender melhor. Certo? Então, aqui no caso eu vou utilizar o SSH QGEM, você pode utilizar esse certo então aqui no caso vou utilizar o ssh keygen você pode utilizar esse comando também no ambiente Linux e Mac aqui da mesma forma e eu vou utilizar aqui o menos ter RSA para botar o tipo de criptografia e o tamanho da chave aqui eu vou botar é 2024 certo eu executando aqui ele vai perguntar onde é que eu quero salvar esse meu par de chave por padrão ele coloca aqui na minha pasta .ssh e cria o arquivo id rsa no caso aqui eu não vou fazer a criação nesse ambiente porque eu já tenho esse par de chave então eu vou botar aqui é uma chave chamada aula e aí ele vai pedir que a minha senha não é pra poder acessar e depois ele vai pedir para confirmar minha senha vou colocar aqui a senha vou botar aqui de novo e aí ele vai criar aqui pra mim se eu der um ls nesse meu diretório aqui o ponto ssh e listar esse cara vai tá lá ó eu tenho meu par de chave aula e o aula Pub minha chave pública e a minha chave privada então depois que eu crio esse par de chave e coloco aqui na minha máquina eu preciso cadastrar minha chave pública lá na digitalocean então eu vou pegar aqui o conteúdo desse cara né

**[02:47]** então eu venho aqui ó aqui é o vício já de utilizar ambiente é Linux né a navegação é diferente mas não tem problema se eu der um tab aqui completa para mim então ponto pub pego aqui ó beleza ele tá aqui com conteúdo na da minha chave eu copio e agora eu venho aqui na digital ocean vou cadastrar essa chave eu vou vir aqui insere-se na configurações security segurança e vou adicionar essa chave aqui no caso eu tenho uma porrada né porque eu tenho aqui meu ambiente windows tem o meu notebook tem às vezes uma chave que eu boto aqui de live tal é eu sempre adiciono e removo aqui chaves do meu da minha conta então aqui eu vou adicionar vou colocar aqui é o conteúdo da chave pública e vou colocar um nome vou botar aqui aula k8s saber que é dado da nossa aula aqui de kubernetes adiciona beleza aí já está aqui e eu já posso vincular essa chave nas máquinas que eu vou criar então para isso eu vou voltar aqui no meu projeto eu vou estar aqui live né deveria ser aula mas tudo bem vamos deixar aqui dessa forma e agora eu vou criar aqui os meus recursos na nuvem no caso aqui três máquinas virtuais que na digitalocean se chamam droplets então vou criar aqui três droplets vou criar aqui create droplets e ele vai me mandar aqui para essa página aqui de criação eu vou escolher aqui a região no caso vou botar aqui nova york qual o data center que eu vou utilizar vou botar aqui Nova York C3 mesmo datacenter 3 e aqui ele pergunta

**[04:28]** qual a imagem que eu quero utilizar eu posso utilizar Fedora Debian CentOS tem aqui outros de marketplace que eu posso utilizar também lá tem uma porrada aqui que eu posso utilizar mas no caso eu vou botar aqui o Ubuntu tem já aqui o 23.10 mas eu vou botar o 22.04 que ele é LTS então esse aqui que eu vou utilizar no caso aqui eu poderia utilizar essa CPU premium esse Intel premium com disco NVME SSD mas cara na boa não precisa a gente pode botar aqui um regular com SSD vai funcionar de boa o importante é ter 2 GB de RAM e 2 vcpus que no caso aqui ó esse de 18 dólares por mês funciona então aqui no caso são 18 vezes 3 mas é um ponto importante você vai pagar 18 dólares no mês se você utilizar um mês completo aqui ó no caso a gente vai utilizar por pouco tempo vai ser 0.0 23 centavos de dólar por hora então cara vai dar para você utilizar aí numa boa tá então aqui vou criar essa máquina vai ser esse perfil aqui de máquina. No caso, eu não quero trabalhar com backup.

**[05:46]** A gente vai definir aqui a chave SSH, que a gente acabou de adicionar. Vai ser aqui, aula K8S. E aqui, para facilitar o processo, eu já posso colocar para criar as três máquinas de uma vez. Eu consigo botar aqui a quantidade de máquinas que eu quero e o nome de cada uma delas. Eu vou fazer o seguinte, eu vou botar aqui cp-01, certo? Para a primeira máquina, que vai ser o control plane. E aqui os outros dois, eu vou botar o worker node, no caso aqui vai ser o 1, e o worker node, aqui no caso vai ser o 2 certo então aqui eu vou deixar dessa forma ok e a gente vai criar aqui o nosso droplet tá a gente vai criar aqui as nossas máquinas eu clico aqui ele vai fazer o processo de criação demora ali um pouquinho mas é relativamente rápido são alguns minutos eu vou cortar aqui o momento em que ele cria bom aqui ó terminou de criar aqui as minhas máquinas eu tenho aqui as três e eu tenho um ip público de todas elas agora o que eu vou ter que fazer aqui vou ter que configurar o MOBA externo para poder acessar essas máquinas remotamente então aqui é muito fácil eu vou vir aqui em sessões vou utilizar aqui SSH e eu vou configurar aqui máquina por máquina vou vir aqui na minha primeira máquina que vai ser o control plane vou colocar aqui o IP da máquina vou botar aqui já direto username que no caso aqui vai ser o root certo vou colocar aqui já o nome que vai ser essa máquina

**[07:29]** vai ser control plane 01 só o nome que vai aparecer aqui no gerenciador e aqui eu venho em configurações avançadas e eu vou definir aqui ó a chave privada eu venho aqui ele vai abrir direto aqui ó no meu diretório no caso vou utilizar o aula certo eu vou fazer aqui o teste fazendo dando um ok certo a porto utilizando outra outra ferramenta não tem problema vou agora colocar aqui a minha senha aparentemente a autêntica ou então tá funcionando é se você tiver utilizando uma outra ferramenta como put ou via terminal mesmo não tem problema o importante é você conectar nas três máquinas aqui no caso para facilitar o processo na configuração aqui das sessões eu vou simplesmente vir aqui ó e vou duplicar vou duplicar aqui a sessão vou só renomear para worker Node 01 certo beleza vou entrar aqui nas configurações para editar aqui a sessão vou colocar aqui o IP do worker Node 1 certo vamos lá deixa eu botar aqui. A chave é a mesma, o usuário é o mesmo, então vai funcionar. Se eu der dois cliques aqui, ele vai pedir a chave, ou melhor, a senha.

**[08:52]** Ah, no caso aí já tinha armazenado. Beleza, então autenticou. E aqui eu vou fazer a mesma coisa com o worker node 2. Deixa eu duplicar aqui, beleza. Já troco aqui de um para dois e é isso aí agora eu venho aqui editar a seção pego aqui o ip tá beleza troco aqui certo dou um ok e agora eu vou acessar aqui também beleza vai autenticar, show de bola então aqui eu consegui autenticar e acessar as três máquinas certo então agora que eu tenho aqui todas as máquinas conectadas vamos partir agora realmente para instalação do cluster kubernetes

---

← [Kubeadm - Introdução](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a02-kubeadm-introducao.md) · [Kubeadm - Instalação do Container Runtime](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a04-kubeadm-instalacao-do-container-runtime.md) →
