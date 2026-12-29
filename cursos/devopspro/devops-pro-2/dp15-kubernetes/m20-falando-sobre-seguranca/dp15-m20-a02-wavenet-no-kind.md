---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Falando sobre Segurança"
aula: 2
titulo: "WaveNet no Kind"
duracao: "05:55"
status: transcrita
conteudo_id: 151
video_id: "fdf4423f-f09a-4117-863d-60fa204ba05b"
temas: []
---

# WaveNet no Kind

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Falando sobre Segurança](dp15-m20-falando-sobre-seguranca.md)

← [Introdução](../m20-falando-sobre-seguranca/dp15-m20-a01-introducao.md) · [NetworkPolicy](../m20-falando-sobre-seguranca/dp15-m20-a03-networkpolicy.md) →

## Transcrição

**[00:00]** Se você estiver trabalhando com o Kind, o CNI padrão dele não funciona com o Network Policy. Então você precisa criar um cluster customizado no Kind com o CNI dele desabilitado e depois você vai instalar um CNI para poder trabalhar com o Network Policy. Eu vou ensinar como fazer isso agora. Primeiro, você vai criar o arquivo de configuração aqui kind.yml para criar aquele arquio-v1-alpha4.

**[00:58]** Agora eu vou colocar aqui networking. Com o networking eu vou configurar os dados de rede desse cluster então é ney que eu vou colocar aqui ó tisei vou roupa de zé e vou de for cn opa. Vou colocar aqui true. E agora eu vou colocar aqui o pod subnet, que vai ser a subrede, o range de IP de subrede do meu kind. No caso, eu vou colocar aqui subnet 192.168.0.0.16 Para mim isso aqui já é o suficiente.

**[01:51]** E vou criar o meu Kubernetes, o meu cluster Kubernetes, da mesma forma que eu sempre faço com o Kind. Depois você pode adicionar outros nós, mas no caso aqui eu só vou trabalhar com o nó mesmo o nome mesmo tem problema nenhum só isso aqui já vai me atender vem aqui ó time de cliente cluster o painel botar aqui o este WaveNet eu vou utilizar o WaveNet nesse cluster e vou colocar agora o config que vai ser o kind yaml e vai fazer instalação você vai ver que ele vai pular o step de instalação do CNI e vai concluir a instalação do kind para mim, a criação do cluster com kind para mim executando aqui o kubectl get nodes eu eu tenho lá o meu nó, só que o status dele é not ready, igual quando eu instalei lá o cluster Kubernetes utilizando o kubedm. Por que ele está com status not ready? Porque eu não tenho CNI instalado nesse cluster, então os meus pods eles não se comunicam esse cluster não tá pronto para poder trabalhar para isso eu vou fazer instalação do wavenet que foi o mesmo que eu utilizei lá

**[03:34]** quando trabalhei com kubadm vou fazer aqui igualzinho mesmol apply f e vou colocar a url do wave net http://tps https dos pontos barra barra K8S, barra net, dois pontos, K8S, traço, version, igual, dólar, parênteses, cube, CTR, version, version pipe base64 pipe trd Ah, deixa eu copiar esse comando, porque o que acontece?

**[05:02]** O PowerShell não tem o Base64 Então eu tenho que rodar esse cara No Git Bash Vou pegar ele aqui Beleza Vou colar E aqui ele executa de boa Posso fechar de novo Não cria Kubectl. Get pods. Não tem nada. Kubectl. Get nodes. Está ainda instalando. Demora um pouquinho. Assim como é lá no kubedm. Já está como ready. Então eu já posso começar aqui a utilizar o kind utilizando o WaveNet como CNI, como Container Network Interface e suportando o Network Policy.

---

← [Introdução](../m20-falando-sobre-seguranca/dp15-m20-a01-introducao.md) · [NetworkPolicy](../m20-falando-sobre-seguranca/dp15-m20-a03-networkpolicy.md) →
