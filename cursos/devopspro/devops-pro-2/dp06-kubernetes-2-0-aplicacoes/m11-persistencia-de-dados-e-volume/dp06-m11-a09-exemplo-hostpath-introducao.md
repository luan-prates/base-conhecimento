---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Persistência de Dados e Volume"
aula: 9
titulo: "Exemplo - HostPath Introdução"
duracao: "01:10"
status: transcrita
conteudo_id: 764
video_id: "2e8fd2a0-c1c0-49cd-80c9-972b9aac4783"
temas: []
---

# Exemplo - HostPath Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Persistência de Dados e Volume](dp06-m11-persistencia-de-dados-e-volume.md)

← [Momento de prática](../m11-persistencia-de-dados-e-volume/dp06-m11-a08-momento-de-pratica.md) · [Exemplo - HostPath Execução](../m11-persistencia-de-dados-e-volume/dp06-m11-a10-exemplo-hostpath-execucao.md) →

## Transcrição

**[00:00]** Bom, nosso primeiro exemplo nós vamos utilizar o volume do tipo host path. Como é que funciona esse cara? Eu vou mostrar para você aqui no board para ficar bem detalhado aqui como ele funciona. Novamente, eu tenho sempre o meu cluster Kubernetes, certo? E o meu Kubernetes é formado por worker nodes, pelas máquinas que formam aqui o meu cluster. Tem os control planes e tal, mas eu estou falando aqui o worker node, que é quem vai executar os containers. E o volume do tipo host path, ele utiliza um diretório específico aqui no meu node. do meu Node. Então, sempre que eu declarar o uso do host path, na verdade, ele vai utilizar um diretório do meu worker node para armazenar as informações.

**[00:54]** E aí, opa, eu vou ter aqui o meu pod, certo? E o meu pod vai acessar esse diretório mapeado, beleza? Então, basicamenteamente é assim que funciona o host path então vamos agora implementar ele na prática

---

← [Momento de prática](../m11-persistencia-de-dados-e-volume/dp06-m11-a08-momento-de-pratica.md) · [Exemplo - HostPath Execução](../m11-persistencia-de-dados-e-volume/dp06-m11-a10-exemplo-hostpath-execucao.md) →
