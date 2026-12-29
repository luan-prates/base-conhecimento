---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Persistência de Dados e Volume"
aula: 3
titulo: "Volume"
duracao: "02:59"
status: transcrita
conteudo_id: 758
video_id: "807d146f-204b-44cc-a49a-3cf10ef81a82"
temas: []
---

# Volume

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Persistência de Dados e Volume](dp06-m11-persistencia-de-dados-e-volume.md)

← [Como funciona volume no Kubernetes](../m11-persistencia-de-dados-e-volume/dp06-m11-a02-como-funciona-volume-no-kubernetes.md) · [Persistent Volume](../m11-persistencia-de-dados-e-volume/dp06-m11-a04-persistent-volume.md) →

## Conteúdo

Link da documentação:

[https://kubernetes.io/docs/concepts/storage/volumes/](https://kubernetes.io/docs/concepts/storage/volumes/)

## Transcrição

**[00:00]** Vamos lá, eu quero falar com você agora sobre o volume. O que é o volume? O volume nada mais é do que o storage que eu vou utilizar ali para persistir as minhas informações que vão estar lá rodando no container no Kubernetes. Esse serviço normalmente é um serviço de storage externo, fora do meu cluster Kubernetes. E como é que eu faço para comunicar esse meu storage com o Cluster Kubernetes? É aí que entram as interfaces do Kubernetes. Lembra que eu falei lá atrás sobre a arquitetura do Kubernetes, que o Kubernetes é altamente extensível, flexível e que eu consigo plugar diversas outras ferramentas nele através de interfaces? Então, é aí que entra, opa, deixa eu compartilhar aqui então é aí que entra Opa deixa eu compartilhar aqui é aqui que entra essas interfaces que no caso eu falei lá atrás é o container runtime interface que a interface de comunicação com container runtime lá o container-g, cryo e por aí vai eu tenho o container network interface que vai comunicar lá com o WaveNet, com o Cilium, o Calico, para fazer todo o gerenciamento de rede dos containers do Kubernetes.

**[01:10]** E eu tenho o container storage interface, ou seja, a interface de comunicação com storage. Então, eu vou ter o meu cluster Kubernetes, o meu K8S, certo? E através dessa interface de comunicação, eu vou me comunicar com o storage, com o meu volume, com o meu serviço de volume, certo? Pô, Fabrício, legal, mas como é que eu sei quais storages têm essa implementação, quais que eu posso trabalhar? Aqui na documentação, agora sim, vamos para a tela do computador, aqui na documentação eu tenho uma parte da documentação dedicada só para a parte de volumes, quais são os serviços de volume que eu posso utilizar aqui. Inclusive, eu tenho alguns que foram removidos, que estão depreciados. Então, é importante você verificar aqui e não só verificar, mas sempre se atualizar, porque você vê que aqui, diversos foram removidos conforme foram evoluindo.

**[02:15]** Então, quando você quiser utilizar um serviço de histórias, procure aqui na documentação se ele implementa o CSI, se ele utiliza o CSI, se ele está disponível naquela versão que você vai utilizar do Kubernetes, certo? Então, lembrando, o volume ele está fora do cluster Kubernetes. Normalmente, ele está fora do cluster Kubernetes, certo? Ah, Fabrício, legal, ele está fora aqui do cluster Kubernetes, mas como é que eu faço para fazer essa comunicação? Como é que eu transformo, como é que eu represento esse volume, esse storage externo do Cluster Kubernetes dentro do Kubernetes? É aí que entra o persistent volume, que é o que a gente vai falar agora em seguida.

---

← [Como funciona volume no Kubernetes](../m11-persistencia-de-dados-e-volume/dp06-m11-a02-como-funciona-volume-no-kubernetes.md) · [Persistent Volume](../m11-persistencia-de-dados-e-volume/dp06-m11-a04-persistent-volume.md) →
