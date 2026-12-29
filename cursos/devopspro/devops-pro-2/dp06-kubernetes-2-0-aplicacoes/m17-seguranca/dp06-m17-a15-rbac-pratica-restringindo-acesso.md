---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Segurança"
aula: 15
titulo: "RBAC - Prática (Restringindo acesso)"
duracao: "05:25"
status: transcrita
conteudo_id: 866
video_id: "e915a02c-a83a-4943-9aad-a423526f93c7"
temas: []
---

# RBAC - Prática (Restringindo acesso)

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Segurança](dp06-m17-seguranca.md)

← [RBAC - Prática (Acesso total)](../m17-seguranca/dp06-m17-a14-rbac-pratica-acesso-total.md) · [RBAC - Role e Role Binding](../m17-seguranca/dp06-m17-a16-rbac-role-e-role-binding.md) →

## Transcrição

**[00:00]** Agora vamos fazer o seguinte, vamos tirar esse full access aqui, esse acesso total aqui do nosso service account aos recursos do Kubernetes. E vamos começar a limitar aqui e ver o que vai acontecer. Eu vou trabalhar aqui com esse mesmo cluster role, certo? Eu vou manter aqui o nome de full access, não tem problema, mas eu vou começar a limitar certas coisas aqui. Então, esse carinha aqui eu vou tirar, certo? E eu vou fazer o seguinte, primeiro, eu vou trabalhar aqui com o API group vazio. O que é o API group vazio? É o grupo de API básico do Kubernetes, o V1. vazio é o grupo de API básico do kubernetes o v1 então todos esses que tem aqui o v1 você vai colocar aqui vazio que é o grupo de API padrão do kubernetes tá então se você executar aqui ó como CTR API resources todos que tiverem aqui só o v1 você vai vai utilizar vazio, certo? Que aí você vai estar especificando esses objetos aqui, certo? Então, beleza, vou colocar aqui vazio, e eu vou dar acesso só aqui aos namespaces, certo? E também aqui aos pods, beleza? Vou botar aqui os pods, certo? E é sempre importante, os resources estão sempre no plural porque eu estou trabalhando com um endpoint de API e aqui eu vou fazer o seguinte o verbo eu vou colocar o opa vou botar aqui o get, o watch e o list

**[01:41]** poderia nem colocar aqui o watch eu vou colocar aqui só o list eu não vou ficar vendo constantemente eu vou fazer uma consulta pontual então o get list vai atender de boa então eu vou agora vir aqui vou dar um apply kubectl apply-f deployment aí beleza Aqui ó Configurei E agora eu vou fazer um refresh aqui No meu Na minha aplicação Certo? Se eu vir aqui em pod Beleza Ela vai funcionar E tá listando o endpoint Aqui É O melhor Os namespaces E aí tá de boa Tá funcionando Agora se eu for aqui em deployment Olha lá Ele dá erro Por quê? Porque Agora, se eu for aqui em deployment, ele dá erro. Por quê? Porque eu não tenho permissão. Se eu pegar aqui e executar kubectl get pod e verificar aqui o log, kubectl logs, botar aqui, ele vai estourar a exceção porque eu não consigo listar aqui os deployments do grupo do API group apps. Então, ou seja, eu não tenho permissão pra acessar o objeto depois, os deployment do API group apps, né? No name space então a própria aqui já me diz mais ou menos eh uma dica do do que eu tenho que liberar por isso que eu deixei aqui esse sem tratamento essa aplicação pra ver realmente explodindo aqui o erro e você acompanhando aqui comigo e debugando o problema então aqui o que eu vou fazer eu vou adicionar aqui o recurso do deployment eu venho aqui vou adicionar aqui o API

**[03:27]** groups e aí eu coloco aqui deixa eu copiar aqui a mesma deixa eu copiar aqui a estrutura completa né porque basicamente a mesma coisa é alterando aqui os valores então o API groups é o apps pô Fabrício mas quando eu boto aqui no API groups eu boto o v1 beleza mas? Mas aqui você não vai colocar, você vai colocar só o EPS. O V1 já está intrínseco aqui, que tem o V1 aqui. E aí, o que eu vou fazer? Eu vou tirar aqui e vou botar aqui o Deployment, certo? E aí, vou atualizar e aí eu vou conseguir aplicar esse cara. Então, vem aqui, do um apply a beleza e agora se eu me está aqui novamente se eu atualizar vamos ver a lá beleza ele funciona mas o dimon set o stateful set eles não vão funcionar porque porque eu não tenho permissão E como eu estou trabalhando aqui com o cluster role Eu estou dando permissionamento para todo o meu cluster Kubernetes Então vamos fazer o seguinte Eu vou mudar aqui um pouquinho Eu vou tirar aqui o acesso Tanto ao apps quanto aqui aos pods Eu vou deixar aí só listar o namespace os namespaces para ele estar ali para ele conseguir preencher aquela minha combo box e agora eu vou fazer o seguinte eu vou tirar esse cara eu vou adicionar aqui uma role e também um role bind para dar permissão especificamente para um namespace então agora eu vou fazer o seguinte eu vou vir aqui e vou utilizar

**[05:14]** o API version certo utilizando aqui o RBAC.authorization.k8s.io e botar aqui o v1

---

← [RBAC - Prática (Acesso total)](../m17-seguranca/dp06-m17-a14-rbac-pratica-acesso-total.md) · [RBAC - Role e Role Binding](../m17-seguranca/dp06-m17-a16-rbac-role-e-role-binding.md) →
