---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Persistência de Dados e Volume"
aula: 14
titulo: "Exemplo - Provisionamento Dinâmico - Introdução"
duracao: "02:40"
status: transcrita
conteudo_id: 769
video_id: "39b84561-107f-48c4-838c-088e01c8a032"
temas: []
---

# Exemplo - Provisionamento Dinâmico - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Persistência de Dados e Volume](dp06-m11-persistencia-de-dados-e-volume.md)

← [Exemplo - NFS Storage - Deploy com Volume](../m11-persistencia-de-dados-e-volume/dp06-m11-a13-exemplo-nfs-storage-deploy-com-volume.md) · [Exemplo - NFS Storage - Deploy com Volume](../m11-persistencia-de-dados-e-volume/dp06-m11-a15-exemplo-nfs-storage-deploy-com-volume.md) →

## Transcrição

**[00:00]** Show de bola. Então agora como último exemplo, o que a gente vai fazer aqui? Nós vamos utilizar o volume que é provisionado pela DigitalOcean, é disponibilizado como um serviço pela DigitalOcean, já que a gente está utilizando um Cloud Provider, estamos utilizando um Kubernetes como um serviço, e a DigitalOcean também tem um serviço de storage, já tem alguns serviços de storage na verdade. Se a gente olhar aqui no site da digitalocean eu tenho aqui ó é bloco storage e object storage para ser utilizado então eu consigo utilizar esses dois no kubernetes para fazer isso que que eu vou utilizar eu vou utilizar o storage class do meu cluster kubernetes que é disponibilizado pela digitalocean se eu vir aqui o kubectl get storage class eu vou ter aqui ó todos os storage class disponíveis certo é importante o seguinte esses esses storage class eles estão aparecendo aqui estão aparecendo aqui na DigitalOcean, mas na AWS você vai ter também com os serviços de storage da AWS, no Azure, no Google, na Oracle, na IBM, não importa.

**[01:12]** Todos os Cloud Providers, ou pelo menos a maioria, vão ter esses serviços de storage aqui disponibilizados pelos seus Storage Classes, ok? Então, como vai funcionar aqui nesse caso eu vou ter aqui o cluster kubernetes certo deixa eu ajeitar Class que eu tenho aqui no meu cluster, o que eu vou fazer? Eu vou criar aqui um PVC, apontando para esse Storage Class e o serviço aqui disponibilizado pelo Storage Class da DigitalOcean vai criar aqui para mim um PV, um objeto aqui no meu cluster Kubernetes, que vai representar o quê?

**[02:13]** Um volume criado aqui pela DigitalOcean, certo? Ele vai representar exatamente isso. Então, através do Storage Class, eu solicito aqui um persistente volume um volume ele vai se comunicar com a distorção vai criar um volume e vai apontar aqui para um PV que é o persistente volume então vamos fazer tudo isso agora no próximo vídeo

---

← [Exemplo - NFS Storage - Deploy com Volume](../m11-persistencia-de-dados-e-volume/dp06-m11-a13-exemplo-nfs-storage-deploy-com-volume.md) · [Exemplo - NFS Storage - Deploy com Volume](../m11-persistencia-de-dados-e-volume/dp06-m11-a15-exemplo-nfs-storage-deploy-com-volume.md) →
