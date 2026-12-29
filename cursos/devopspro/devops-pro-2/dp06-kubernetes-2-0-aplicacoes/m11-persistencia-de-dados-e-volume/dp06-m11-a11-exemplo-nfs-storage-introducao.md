---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Persistência de Dados e Volume"
aula: 11
titulo: "Exemplo - NFS Storage - Introdução"
duracao: "02:28"
status: transcrita
conteudo_id: 766
video_id: "3cdcd98b-9d9c-4ca2-a381-5d69670110d5"
temas: []
---

# Exemplo - NFS Storage - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Persistência de Dados e Volume](dp06-m11-persistencia-de-dados-e-volume.md)

← [Exemplo - HostPath Execução](../m11-persistencia-de-dados-e-volume/dp06-m11-a10-exemplo-hostpath-execucao.md) · [Exemplo - NFS Storage - Servidor NFS](../m11-persistencia-de-dados-e-volume/dp06-m11-a12-exemplo-nfs-storage-servidor-nfs.md) →

## Transcrição

**[00:00]** Bom, legal. Então agora, como segundo exemplo, a gente vai utilizar o volume como um NFS. Mas como é que vai funcionar esse esquema? De novo, deixa eu pegar aqui. Eu tenho o meu cluster Kubernetes, certo? Vou ter aqui o meu cluster e nele eu vou ter os meus worker nodes, certo? que é nodes, certo? Mas fora do cluster Kubernetes, eu vou ter um servidor que vai hospedar aqui um NFS server, ou seja, um Network File System Server. Nada mais é do que um servidor de sistema de arquivos, onde eu consigo compartilhar diretórios e acessar via rede então com o nfs server aqui eu vou mapear um diretório certo e esse diretório ele vai ser acessível por qualquer worker node aqui do meu cluster kubernetes para poder criar ali os volumes é importante o seguinte você tem que entender uma parada que pode fazer diferença no seu dia a dia é o nfs é legal porque você consegue rodar o volume você consegue acessar o volume de qualquer worker Node ou seja ele tem ali o acesso read write many certo mas eu tenho um problema aqui que é a latência. É a questão da velocidade.

**[01:27]** Opa! Velocidade. Certo? O que vai acontecer aqui? Como o acesso ao sistema de arquivo é baseado em rede, e rede tende a ser muito mais lento do que um acesso a disco direto, esse acesso aqui não vai ser tão performático. Você pode utilizar, sem problema nenhum, tem vários casos que o NFS atende muito bem, mas isso tem que estar em mente para você, certo? Nem em todos os casos você vai utilizar esse tipo de volume. Banco de dados, por exemplo, não recomendo, porque o que você mais utiliza em banco de dados é leitura escrita em disco então eu utilizaria um outro tipo de volume não o NFS certo mas com isso em mente vamos agora implementar essa abordagem utilizando NFS mapeado no cluster kubernetes o primeiro passo vai ser criar o nosso servidor NFS e depois utilizar ele no kubernetes

---

← [Exemplo - HostPath Execução](../m11-persistencia-de-dados-e-volume/dp06-m11-a10-exemplo-hostpath-execucao.md) · [Exemplo - NFS Storage - Servidor NFS](../m11-persistencia-de-dados-e-volume/dp06-m11-a12-exemplo-nfs-storage-servidor-nfs.md) →
