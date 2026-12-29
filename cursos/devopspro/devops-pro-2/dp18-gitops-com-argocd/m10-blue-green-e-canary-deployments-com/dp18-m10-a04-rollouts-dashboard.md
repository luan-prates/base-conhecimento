---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Blue-Green e Canary Deployments com Argo Rollouts"
aula: 4
titulo: "Rollouts Dashboard"
duracao: "03:38"
status: transcrita
conteudo_id: 1149
video_id: "57e54818-1786-4ec9-8c1f-93703b46520a"
temas: []
---

# Rollouts Dashboard

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Blue-Green e Canary Deployments com Argo Rollouts](dp18-m10-blue-green-e-canary-deployments-com.md)

← [Blue-Green](../m10-blue-green-e-canary-deployments-com/dp18-m10-a03-blue-green.md) · [Blue-Green no ArgoCD](../m10-blue-green-e-canary-deployments-com/dp18-m10-a05-blue-green-no-argocd.md) →

## Transcrição

**[00:00]** Agora, eu quero mostrar um outro recurso irado aqui para você. Você deve ter pensado assim, putz, Fabrício, maneiro, né? Conseguir fazer o chaveamento aqui, bootlegging e tal. Mas, putz, visualizar dessa forma não é tão legal, né? Não é legal de ver, de controlar e tal. Na hora, executar com linha de comando ajuda, mas poderia ter uma interface melhor. E aí que entra um recurso que é o kubectl argolout dashboard. Olha só que maneiro. Dashboard. E aí o que ele vai fazer? Ele vai conectar aqui. Eu vou entrar aqui na URI que ele me dá, que é o localhost é 3100 deixa eu pegar aqui né e já ah já abriu aqui ó olha lá e aí eu tenho uma interface para visualizar todo esse processo então aqui eu vou fazer o seguinte deixa eu deletar aqui e aí eu vou pegar esse comando pegar aqui esse comando e vou colocar ele pra cá, vou botar no outro terminal pra gente poder visualizar aqui melhor, ó lá, vem aqui, beleza, tá funcionando.

**[01:12]** E aí eu vou fazer o seguinte, eu vou agora deletar esse cara, kubectl, delete, eu vou fazer até melhor, vou fazer aqui kubectl get rollout e aí eu vou pegar aqui o rollout tá aqui, e aí eu vou executar aqui o kubectl delete rollout web color, eu vou manter aqui o service pra ter aqui o mesmo endereço, né, aqui pra poder utilizar e aí beleza, deletei e aí agora eu vou executar o apply de novo, cubectl apply, menos f blue green executo ok, ó lá, e criou, se eu olhar aqui, ó lá, executo beleza, tem aqui a minha revision 1, né? Tô fazendo aqui do zero de novo e e aí se eu olhar aqui agora, vamos ver, estou aqui no green, porque foi o que eu tenho aqui no meu manifesto agora, e aí eu vou fazer o seguinte, eu vou atualizar aqui, vou botar aqui o green, vou botar aqui o blue, certo, e aí eu vou executar aqui o green. Vou botar aqui o blue. Certo? E aí eu vou executar aqui o apply.

**[02:29]** Novamente. Beleza? Configurou. E aí se eu olhar aqui agora. Olha lá. Ele já vai criando aqui todo o processo. E aí aqui eu consigo visualizar. Eu consigo visualizar a versão 1 e a versão 2. E aqui a mesma coisa, aqui no caso vai estar o blue e aqui no caso, vai estar o green, certo? Ok e aí, agora o que vai acontecer? Eu vou fazer agora o seguinte, eu posso dar um rollback se eu quiser, beleza e aí ele não vai habilitar aqui, ou eu posso fazer o seguinte, eu posso promover. Eu venho aqui. Dou um promote. E aí ele vai fazer aqui a troca. Já foi. Se eu olhar aqui agora. Vamos ver.

**[03:14]** Já foi aqui o blue. E aqui ele vai se manter aqui no blue. Então o Argo Rollout Dashboard. Ele me ajuda aqui a ter uma visualização gráfica de todo o processo. Então é molinho, só você vir aqui e executar o comando kubectl argo-rollout-dashboard. Então agora vamos ver o Canary.

---

← [Blue-Green](../m10-blue-green-e-canary-deployments-com/dp18-m10-a03-blue-green.md) · [Blue-Green no ArgoCD](../m10-blue-green-e-canary-deployments-com/dp18-m10-a05-blue-green-no-argocd.md) →
