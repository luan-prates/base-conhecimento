---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Persistência de Dados e Volume"
aula: 18
titulo: "ConfigMap e Secrets como Volume"
duracao: "01:11"
status: transcrita
conteudo_id: 773
video_id: "f8b242ba-d96f-418d-aab4-a26dda555993"
temas: []
---

# ConfigMap e Secrets como Volume

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Persistência de Dados e Volume](dp06-m11-persistencia-de-dados-e-volume.md)

← [Resource Quota pra Volume](../m11-persistencia-de-dados-e-volume/dp06-m11-a17-resource-quota-pra-volume.md) · [ConfigMap como Volume](../m11-persistencia-de-dados-e-volume/dp06-m11-a19-configmap-como-volume.md) →

## Transcrição

**[00:00]** Show de bola, Caio. Você já aprendeu muita coisa sobre volume aqui com o Kubernetes. Mas tem mais dois pontos que são muito importantes aqui, principalmente na hora de configurar aplicações que precisam de arquivos de configuração. A gente já falou sobre configuração de aplicações, configuração de ambiente, que a melhor prática é sempre utilizar variáveis de ambiente, mas a gente sabe que tem aplicações, que tem ferramentas, que não tem jeito. A gente precisa criar arquivos de configuração. Mas não é motivo de desespero. Você não precisa recriar as suas imagens o tempo todo por conta disso. Por quê? Porque é possível utilizar config maps e secrets para mapear como um volume dentro do seu container. Dá para a gente criar o nosso arquivo de configuração dentro de um config map, dentro de um secret e mapear ele como um volume dentro do container e aí você consegue carregar a sua configuração sem problema nenhum.

**[01:06]** Vamos fazer isso agora na prática com o ConfigMap e com o Secrets.

---

← [Resource Quota pra Volume](../m11-persistencia-de-dados-e-volume/dp06-m11-a17-resource-quota-pra-volume.md) · [ConfigMap como Volume](../m11-persistencia-de-dados-e-volume/dp06-m11-a19-configmap-como-volume.md) →
