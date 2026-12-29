---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Outras formas de criar o seu Kubernetes"
aula: 8
titulo: "Kubeadm - Instalação do CNI"
duracao: "06:31"
status: transcrita
conteudo_id: 667
video_id: "595e6364-ff67-48c6-8842-7949d36d5069"
temas: []
---

# Kubeadm - Instalação do CNI

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Outras formas de criar o seu Kubernetes](dp06-m05-outras-formas-de-criar-o-seu-kubernetes.md)

← [Kubeadm - Join do Worker Node](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a07-kubeadm-join-do-worker-node.md) · [Kubeadm - Destruindo o ambiente](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a09-kubeadm-destruindo-o-ambiente.md) →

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

**[00:00]** Vamos lá, por que esse cara tá aqui como not ready? Esses meus nós, eles não estão prontos pra começar a trabalhar e executar aqui os containers. Acontece que falta ter aqui um elemento que é importantíssimo pra executar ali containers no meu ambiente do Kubernetes. Eu preciso de uma ferramenta, de um software que gerencie a conexão de rede dos meus containers que define ali o endereço IP para o container que faça ali a tabela de rotas de comunicação que defina ali a comunicação do meu serviço e tudo isso é preciso para executar o Cluster Kubernetes da maneira correta e eu preciso então ter uma ferramenta que se comunique com o Kubernetes utilizando a interface de comunicação CNI, o Container Network Interface.

**[00:52]** Então, eu preciso de uma ferramenta que implemente o Container Network Interface, que faça essas comunicações de rede no Kubernetes a nível de containers. E eu tenho diversas opções hoje no mercado. Eu tenho o Evinet, eu tenho o Flanel, eu tenho o Calico. Todos eles têm ali as suas características e você pode eleger o uso de qualquer um deles. No caso aqui, eu vou utilizar o Calico. Isso vai estar também no material complementar que vai estar aí embaixo, para você executar o comando e eu vou executar aqui o comando de instalação aqui do Calico. Você vai ver que nada mais é do que a aplicação de alguns manifestos do Kubernetes. Deixa eu pegar aqui a URL e mostrar aqui para você.

**[01:44]** Deixa eu pegar aqui a URL e mostrar aqui para você. Mas nada mais é do que uma definição de deploy aqui de vários outros elementos no Kubernetes. Deixa eu pegar aqui o link, certo? Deixa eu puxar aqui, beleza? Está aqui. Legal. Aqui, ó. Nada mais é do que o deploy de vários elementos certo que é o certo que a calça tudo isso vocês vão ver tá aqui na no nosso curso mas aqui ele tá fazendo a instalação de vários elementos certo então eu venho aqui aplico ele vai começar a fazer instalação e seu executar aqui agora provavelmente algum já deve estar como ready não, leva só alguns minutinhos para mudar aqui para ready deixa, olha lá o control plane, o worker node 1 já está aqui como ready se eu vir aqui de novo provavelmente já está como ready, certo?

**[02:42]** bom, legal, então a gente conseguiu fazer a instalação com sucesso do que você cobrará vamos fazer aqui agora o seguinte eu vou executar aqui o clube ctr get all e vou passar aqui o menos a calma que depois eu vou explicar melhor no avançado do nosso curso o que é o menos a mais basic vou listar todos os elementos aqui de todos os namespaces do Kubernetes. Se eu executar, olha só que legal, eu consigo ver cada elemento que forma aqui, deixa eu limpar aqui, eu consigo ver, ó, cada elemento que forma o cluster Kubernetes, aqui, ó, eu tenho o Calico, que é a ferramenta de CNI que a gente acabou de executar, eu tenho aqui o CodNS para gerenciar a resolução de nomes no Kubernetes.

**[03:29]** Eu tenho aqui o ETCD, o API Server, o Controller Manager. Eu tenho o Kubiproxy, tenho o Kubischeduler. A gente tem aqui todos os elementos que eu falei lá da arquitetura do Kubernetes, né? Aqui rodando no nosso cluster. Ah, eu não tenho o Kubelet aqui. Por quê? Porque o Kubelet não roda dentro do Kubernetes. A gente vai ver isso lá no nosso curso de Kubernetes Administração. Mas eu posso ver aqui, em System, CTL, Status, Kubelet. Eu consigo ver que o Kubelet está rodando aqui nessa máquina então o kubelet não roda realmente dentro do kubernetes agora pra gente ver aqui tudo funcionando realmente vamos fazer o seguinte vamos fazer um teste eu tenho aqui o deploy do conversão temperatura eu vou criar aqui um arquivo chamado deploy.yml e a gente vai testar aqui ó vou dar aqui um insert vou colar aqui o conteúdo do arquivo vai tá aí também aqui embaixo o conteúdo do deploy mas você já fez esse deploy também, vai estar aqui, certo?

**[04:45]** Vou salvar aqui o arquivo e a gente vai executar o kubectl apply-f deploy.yaml. Deixa eu ver o que aconteceu aqui. Linha 6, vamos ver aqui no meu... Ah, olha aqui, faz certo, dá certo no caso eu venho aqui deixa eu dar um insert aqui, beleza aqui o resto está funcionando a gente vai utilizar aqui no caso o NodePort vamos criar aqui o service como NodePort, deixa eu salvar aqui de novo, vamos executar agora foi, se eu vir aqui de novo vamos executar agora foi eu vir aqui como ctr get pode tá rodando a quantidade de réplicas certo se não me engano tinham 10 e se eu vir aqui agora também executar como ctr get service ele vai criar aqui ele vaiar aqui pra mim o meu service, no caso, NodePort e com a porta 30 mil.

**[05:46]** E pra gente acessar o nosso serviço aqui, acessar o nosso pod os nossos pods, através do service, como eu estou utilizando o NodePort, eu vou utilizar o IP de alguma das máquinas aqui do meu cluster. Então eu venho aqui, coloco aqui o IP, porta no caso 30 mil e esse cara vai ter que tá funcionando lá no caso ele tá funcionando se eu atualizar aqui ó ele vai começar também a fazer o balanceamento deixa eu botar aqui uma guia anônima lá ele já botou outra instância e aí vai fazendo o balanceamento de carga. Então, a gente conseguiu aqui montar um cluster Kubernetes utilizando o Kubernetes. Vamos agora para o próximo setup do Kubernetes.

---

← [Kubeadm - Join do Worker Node](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a07-kubeadm-join-do-worker-node.md) · [Kubeadm - Destruindo o ambiente](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a09-kubeadm-destruindo-o-ambiente.md) →
