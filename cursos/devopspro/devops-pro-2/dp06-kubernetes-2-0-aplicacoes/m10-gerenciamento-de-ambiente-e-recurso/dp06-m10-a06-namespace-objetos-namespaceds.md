---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Gerenciamento de Ambiente e Recurso"
aula: 6
titulo: "Namespace - Objetos Namespaceds"
duracao: "03:08"
status: transcrita
conteudo_id: 731
video_id: "bb0fa2cf-0ada-4cf1-aa19-519fb2efa24c"
temas: []
---

# Namespace - Objetos Namespaceds

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Gerenciamento de Ambiente e Recurso](dp06-m10-gerenciamento-de-ambiente-e-recurso.md)

← [Namespaces - Comunicação entre namespaces (DNS)](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a05-namespaces-comunicacao-entre-namespaces-dns.md) · [Múltiplos Clusters - Introdução](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a07-multiplos-clusters-introducao.md) →

## Transcrição

**[00:00]** Show de bola, mas antes da gente falar aqui mais sobre... Show de bola, mas antes da gente ir para o próximo tópico, eu quero falar mais alguns detalhes aqui com você. Eu já disse que o namespace serve para separar objetos no Cluster Kubernetes, para você criar diversos ambientes. Mas nem todos os objetos do Kubernetes são separáveis por namespace a gente fala é inclusive a gente tem um termo para isso no kubernetes se um objeto ele é namespaced ou não e para você saber exatamente essa característica do objeto você vai utilizar um comando que você já conhece que é o clube ctr api resources aqui ó em cada objeto aqui na estagem você tem aqui em cima se é nem me espécie de ou não então por exemplo é aqui o o pode o pode ele é nem me espaced, a gente conseguiu separar ele aqui por namespace O deployment ele também é namespaced Deixa eu pegar aqui, deixa eu achar aqui o deployment Aqui ó, o deployment ele é namespaced também Mas você vai ver que tem objetos aqui ó, por exemplo Deixa eu pegar aqui um objeto que você vai ver aqui ó O persistent, não, o persistent volume você vai ver aqui ó o persistente não persistente volume e é aqui ó o persistente volume o persistente volume clãs ele é namespaced mas o persistente volume ele não é então tem objetos que você vai conseguir separar por namespace e outros não e agora algumas dicas para você listar os objetos no Cluster Kubernetes. Novamente, você pode

**[01:48]** utilizar aqui o kubectl get objeto, passando aqui o nome do namespace que você quer utilizar, como por exemplo aqui produção, mas você pode também querer ver todos os objetos de todos os namespaces, melhor, todos os pods de todos os namespaces. Você pode fazer de duas formas, você pode executar o kubectl getpod aqui dessa forma, passando aqui o all namespaces, certo? namespace, certo? E aí você vai ter aqui, ó, todos os pods que estão rodando tanto no kubisystem e no de produção, inclusive ele mostra aqui, né, o namespace, inclusive tem aqui, ó, um rodando aqui também, né, no caso.

**[02:38]** E você... Ah, é, aqui é o nosso container lá de... o nosso pod do cull, néube e eu posso também ao invés de utilizar o all namespaces eu posso utilizar aqui ó o menos a maiúsculo que vai ter aqui o mesmo efeito então você pode utilizar o all namespaces ou o menos a maiúsculo certo essas são as duas últimas dicas que eu queria dar pra você de namespace pra gente passar para o próximo tópico

---

← [Namespaces - Comunicação entre namespaces (DNS)](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a05-namespaces-comunicacao-entre-namespaces-dns.md) · [Múltiplos Clusters - Introdução](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a07-multiplos-clusters-introducao.md) →
