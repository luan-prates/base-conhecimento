---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Gerenciamento de Ambiente e Recurso"
aula: 8
titulo: "Múltiplos Clusters - Escolhendo o KubeConfig"
duracao: "02:21"
status: transcrita
conteudo_id: 733
video_id: "ad588d73-131b-44fd-9332-2d4e2e804d36"
temas: []
---

# Múltiplos Clusters - Escolhendo o KubeConfig

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Gerenciamento de Ambiente e Recurso](dp06-m10-gerenciamento-de-ambiente-e-recurso.md)

← [Múltiplos Clusters - Introdução](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a07-multiplos-clusters-introducao.md) · [Múltiplos Clusters - Kubeconfig Merge](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a09-multiplos-clusters-kubeconfig-merge.md) →

## Transcrição

**[00:00]** Bom, vamos lá. Então aqui, eu vou abrir o meu terminal, certo? E se eu olhar aqui o meu diretório, o meu .kubi, e der uma olhada aqui no conteúdo, aqui, eu não tenho o meu arquivo de config. Na verdade, tem aqui alguns arquivos, mas o config mesmo não está definido aqui. Então, para eu trabalhar com esses meus dois clusters kubernetes eu vou ter que definir aqui o config manualmente na hora de executar o comando e como é que eu faço isso eu faço isso executando meu comando normalmente o kubectl get nodes, por exemplo Mas eu preciso passar esse parâmetro adicional aqui Kubconfig E aí eu especifico qual vai ser o arquivo No caso, K8s Deixa eu botar aqui, por exemplo homolog kubconfig Que é o meu arquivo de homologação Se eu executar Aqui, ele vai listar o meu diretório de homologação, que no caso tem aqui dois nós rodando nesse cluster. prod cubiconfig.yaml e executar aqui, o que vai acontecer? Ele vai executar esse comando utilizando esse arquivo de configuração aqui, e vai listar a quantidade de nós, que no caso, ambiente de produção, tem mais nós aqui e tal, vão ter quatro nós, certo? Então, a forma mais

**[01:41]** simples de você trabalhar com múltiplos clusters Kubernetes é pegar aqui cada um dos arquivos e apontar junto no comando aqui utilizando o kubiconfig. configuração com os dois clusters, os dois contextos e os dois usuários pra gente depois poder chavear isso de uma forma muito mais simples do que utilizando aqui esse parâmetro kubiconfig. Mas, cara, essa forma aqui também vai te ajudar bastante. Mas agora vamos lá fazer o merge das configurações.

---

← [Múltiplos Clusters - Introdução](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a07-multiplos-clusters-introducao.md) · [Múltiplos Clusters - Kubeconfig Merge](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a09-multiplos-clusters-kubeconfig-merge.md) →
