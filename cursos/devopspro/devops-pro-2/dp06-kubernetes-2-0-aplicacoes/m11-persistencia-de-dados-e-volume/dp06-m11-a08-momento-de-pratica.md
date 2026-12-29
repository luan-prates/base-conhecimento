---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Persistência de Dados e Volume"
aula: 8
titulo: "Momento de prática"
duracao: "01:30"
status: transcrita
conteudo_id: 763
video_id: "38bce663-5f1e-4ff5-bdb6-ccec7af3830b"
temas: []
---

# Momento de prática

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Persistência de Dados e Volume](dp06-m11-persistencia-de-dados-e-volume.md)

← [Definição do Volume no Pod](../m11-persistencia-de-dados-e-volume/dp06-m11-a07-definicao-do-volume-no-pod.md) · [Exemplo - HostPath Introdução](../m11-persistencia-de-dados-e-volume/dp06-m11-a09-exemplo-hostpath-introducao.md) →

## Transcrição

**[00:00]** Bom, então agora está na hora da gente ir para a parte prática e colocar isso para funcionar. Eu separei aqui três exemplos práticos para você entender como funciona o volume na prática. Nós vamos utilizar o volume do tipo HostPath, o NFS e o provisionado em um ambiente de Cloud Provider. O HostPath, como ele utiliza os próprios nodes do Cluster Kubernetes, você pode utilizar o Kind ou o K3D sem problema nenhum. Agora, o NFS e o provisionado na nuvem, eu vou utilizar aqui o ambiente de cloud da DigitalOcean. O NFS, você até pode utilizar um ambiente local, se você tiver servidor para criar o NFS e tal, mas eu recomendo que você utilize a DigitalOcean assim como eu vou utilizar aqui ou outro Cloud Provider como AWS, Azure e por aí vai no caso do provisionamento com Cloud Provider de volume com Cloud Provider ele vai mudar ali porque a DigitalOcean tem os seus serviços de storage e cada Cloud Provider tem o seu.

**[01:07]** Mas relaxa que quando a gente for falar sobre AWS, sobre Azure, sobre os Cloud Providers, eu vou falar para você também sobre como fazer isso nos Cloud Providers e a gente vai ver lá os volumes, certo? Mas foca aqui agora na utilização agnóstica, vamos dizer assim, do Kubernetes e os volumes.

---

← [Definição do Volume no Pod](../m11-persistencia-de-dados-e-volume/dp06-m11-a07-definicao-do-volume-no-pod.md) · [Exemplo - HostPath Introdução](../m11-persistencia-de-dados-e-volume/dp06-m11-a09-exemplo-hostpath-introducao.md) →
