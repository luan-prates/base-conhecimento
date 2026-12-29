---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Outras formas de criar o seu Kubernetes"
aula: 6
titulo: "Kubeadm - Iniciando o Cluster Kubernetes"
duracao: "07:16"
status: transcrita
conteudo_id: 665
video_id: "08825bef-084d-497e-9c90-f079e09b121d"
temas: []
---

# Kubeadm - Iniciando o Cluster Kubernetes

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Outras formas de criar o seu Kubernetes](dp06-m05-outras-formas-de-criar-o-seu-kubernetes.md)

← [Kubeadm - Instalação do kubeadm, kubelet and kubectl](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a05-kubeadm-instalacao-do-kubeadm-kubelet-and-kubectl.md) · [Kubeadm - Join do Worker Node](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a07-kubeadm-join-do-worker-node.md) →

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

**[00:00]** Bom, legal. Então agora a gente vai fazer aqui a inicialização do Cluster Kubernetes. Eu vou limpar aqui o terminal, certo? E é importante o seguinte, esse comando você vai executar no control plane. Então eu estou aqui, no cp01. É aqui que eu vou executar, porque quando eu inicio o Cluster Kubernetes, ele inicia no control plane. Ah, Fabrício, e quando eu tenho múltiplos control planes e tal como é que eu faço? A gente vai ver isso, Kubernetes administração e para inicializar aqui o nosso cluster kubernetes você vai executar aqui o comando kubemdm init é o comando de inicialização do cluster kubernetes. Esse aqui é a forma mais simples de você fazer essa configuração.

**[00:48]** A gente tem outros parâmetros e tal para fazer essa configuração da inicialização, mas a gente vai ver isso no Kubernetes Administração, certo? Aqui a gente está focando na parte mais simples da instalação. E aí quando eu executo aqui o init init ele vai fazer toda a verificação né que é o pre-flight na verificação de todos os requisitos ali para executar a inicialização do cluster kubernetes vai pegar as imagens necessárias e vai fazer aqui o processo de inicialização esse processo ele demora bastante que tem várias etapas aqui que ele faz a gente vai ver daqui a pouquinho aqui todas elas a gente vai dar uma olhada aqui quando terminar mas eu vou fazer o corte aqui para o momento em que ele termina show de bola que ele terminou de fazer a instalação na inicialização do kubernetes e aqui ó vamos ver dá só uma olhada aqui rapidinho a gente vai entrar mais detalhes no kubernetes administração mas vamos entender aqui passo a passo que que ele fez primeira coisa foi o pre-flight né que é a verificação se atende todos os requisitos para inicializar o cluster kubernetes então por exemplo se o seu cluster kubernetes não tiver duas vcpus ele vai chiar aqui e não vai continuar a instalação se você não tiver lá o containerd funcionando corretamente também vai dar ruim aqui e ele vai dar o erro aqui vai explicar o que que acontece para você corrigir tentar de novo fazer a instalação depois aqui ele vai fazer a geração dos certificados né porque o

**[02:28]** kubernetes internamente ele tem os seus certificados para validar a comunicação entre os componentes do kubernetes então ele vai criar ali as chaves tls as chaves vai ter ali a autoridade certificadora que no caso é ele mesmo fazendo a criação dos certificados. Mas isso a gente vai ver mais na parte de Kubernetes Administração, mas ele tem essa geração de certificados, que é bem importante para garantir a comunicação e a segurança do cluster Kubernetes. Aí depois ele vai fazer aqui a configuração do kubiconfig, vai gerar toda a parte de configuração pra você conseguir acessar o cluster kubernetes, vai começar a inicializar aqui e instalar os elementos do control plane vai dar um start aqui no kubelet, o processo de startar o kubelet pra ele criar os containers dentro do cluster kubernetes, vai esperar aqui o control plane e fazer todo esse processo aqui, verificar o api Kubernetes, vai esperar aqui o control plane e fazer todo esse processo aqui, verificar o API client, vai subir o config, certo? Vai criar aqui o token para você fazer aqui também o acesso, executar aqui a adição dos addons, que no caso aqui é o core DNS e o kubeproxy, ou seja, tem todos esses passo a passo que a gente vai ver em mais detalhes, certo?

**[03:47]** E aí no final ele mostra aqui que terminou a instalação e aí faz o seguinte, ele fala, olha, você agora precisa executar o comando mkdir diretório home.kubi para criar a pasta do .kubi, copiar aqui o arquivo config para o .kubi também, diretório home.kubi, e depois ele dá um chown aqui para mudar a propriedade desse arquivo. Basicamente aqui, o que eu estou fazendo? Eu estou pegando o arquivo de configuração kubiconfig do cluster kubernetes com todas as informações certificadas para acessar e me comunicar com o cluster kubernetes pelo kubectl e tô botando no diretório de configuração do kubectl então toda vez que eu crio um cluster kubernetes com kubedm, ele vai criar aqui o barra etc, barra kubernetes, barra admin.conf, que vai ser o arquivo que vai ser utilizado no kubiconfig.

**[04:51]** Então, eu tenho que executar aqui esses comandos. Deixa eu executar aqui. No caso, eu vou copiar daqui mesmo, certo? Vou fazer aqui a cópia, vou colar aqui e executa esse comando e aí agora eu se eu executar aqui ó cubicetr getnodes eu já me comunico com o cluster kubernetes eu tenho aqui o cluster kubernetes criado utilizando aqui um nó que é o control plane que essa máquina que a gente tá aqui rodando nesse momento eu tenho aqui também ó o comando kubedm join, que é o comando que eu tenho que executar nas outras máquinas para fazer a ligação entre os worker nodes aqui no cluster Kubernetes. Mas calma, a gente vai ver isso depois.

**[05:37]** Antes da gente entrar e fazer aqui o join dos worker nodes, vamos fazer o seguinte, vamos entrar aqui, ou melhor, vamos dar um ls nesse diretório aqui ó ls barra etc barra kubernetes aqui ó você vai ver que tem ó diversas configurações do kubernetes aqui certo mas a gente vai entrar em mais detalhes em kubernetes administração certo é legal então aqui eu já tenho meu curso kubernetes criado na utilizando aqui ó a versão 1.29.1 que a versão mais recente que a gente tem nesse momento se você tiver assistindo o vídeo depois e tiver uma nova versão você vai ver que aqui vai ser diferente beleza e aqui eu tenho alguns detalhes ele tá aqui rodando só tenho um nó e aqui está como not ready vamos começar a evoluir então aqui nosso processo e fazer aqui a alteração aqui fazer com que ele fique como ready pronto e aqui o ele tenha os worker nodes agora para adicionar os worker nodes eu tenho que utilizar esse comando Join, certo?

**[06:45]** Mas eu vou fazer o seguinte, eu vou limpar aqui o terminal, né? E, putz, Fabrício, tá maluco, brother? O que tu fez? Tu limpou aqui e tirou o comando Join, né? Para copiar e executar. Não tem problema, porque a gente pode regenerar esse cara, né? Porque, putz, vai que você está fazendo fazendo isso Dá um clear aí e perde a parada Então é importante você saber como recuperar esse comando E a gente fazer aqui o join Mas a gente vai fazer isso no próximo vídeo

---

← [Kubeadm - Instalação do kubeadm, kubelet and kubectl](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a05-kubeadm-instalacao-do-kubeadm-kubelet-and-kubectl.md) · [Kubeadm - Join do Worker Node](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a07-kubeadm-join-do-worker-node.md) →
