---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Primeiros passos"
aula: 10
titulo: "Rollout - Prática"
duracao: "05:22"
status: transcrita
conteudo_id: 647
video_id: "39e80336-ffbf-4f15-9362-e1b64ef206a9"
temas: []
---

# Rollout - Prática

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Primeiros passos](dp06-m03-primeiros-passos.md)

← [Deployment - Prática](../m03-primeiros-passos/dp06-m03-a09-deployment-pratica.md) · [Services - Introdução](../m03-primeiros-passos/dp06-m03-a11-services-introducao.md) →

## Transcrição

**[00:00]** Legal, então a gente viu aqui como é que funciona o deploy, que ele consegue fazer essa troca de versão. Agora vamos entender um pouquinho mais e ver como é que ele faz para gerenciar o histórico de versões e como a gente consegue fazer rollback. Se eu verificar aqui com o kubectl get replica set ou rs, eu consigo ver dois replica sets aqui sendo criados né que foram criados eu tenho réplica sete que gerencia o pod com template do blue e o outro com green no caso aqui o que tá ativo aqui nesse momento é o blue então se eu pegar aqui agora né o meu deployment executar kubectl describe replica7 e botar aqui o nome do replica7 aqui ó eu viro aqui eu tenho cadê o replica7 aqui ó eu tenho o blue o outro que é o green né ele tá zerado porque o replica7 do blue é que tá sendo utilizado agora e eu posso ver também esse histórico utilizando o comando kubectl rollout history esse cara vai me dar o histórico do meu deployment eu consigo ver as últimas versões aqui da minha aplicação então se eu vir aqui agora e botar sei lá como win né o que que vai acontecer aqui eu salvei o arquivo salvei se eu vir aqui agora cubctl opa se eu executar aqui o cubctl deu problema aqui no terminal mas não tem problema acontece vocês vêm aí que falha técnica vamos lá

**[01:48]** kubectl apply menos f deployment certo e aí eu coloco aqui na watch kubectl get eu vou botar aqui o deploy, o replica set, o pod pra gente ver aqui todos esses caras sendo alterados executo, olha lá, ele vai mostrar pra mim e olha que interessante, ele muda aqui a quantidade de pods pro replica set do green que é o mais recente e aqui ele vai mostrando também no deploy e a troca aqui dos pods se eu utilizar agora o comando kubectl rollout history deixa eu aumentar aqui um pouquinho o history deploy meu deployment eu vou ver aqui ó agora tem a versão 4 e a 3 eu posso agora fazer o seguinte executar o kubectl rollout undo que que o undo vai fazer ele vai voltar a última versão desse meu deploy ele vai voltar a versão anterior que no caso agora é o blue então se eu vir aqui o rollout undo e juntar aqui com o watch certo botando aqui o kubectl get deploy vírgula replica sete vírgula pode e executar esse cara que que opa que que aconteceu a kubectl get deploy rs cadeia meu get pods pods

**[03:37]** vamos ver aqui que quais ressources kubectl ah putz dá certo, né? Botei aqui o undo, né? E, na verdade, eu tenho que botar aqui o deploy, meu deployment, né? Faz certo, dá certo. Executo, aí agora sim, ó, ele vai fazer o rollback, tá vendo? Aqui, ó, ele vai botar a terminate, ele vai trocando a versão. Então, com uma linha de comando, com o rollout undo, colocando correto, colocando lá o resource e tudo, faz certo o que dá certo, você consegue fazer o rollback da sua aplicação mudar para a versão anterior. Então, esse é o poder que utilizar os recursos corretos do Kubernetes, o deployment, o replica set e o pod, sabendo para que serve cada um deles, vai fazer com que você se diferencie como um profissional que sabe trabalhar realmente com o Kubernetes.

**[04:35]** Esses foram os primeiros passos para você aprender a trabalhar com o Kubernetes da maneira correta. com o Kubernetes da maneira correta. Agora, a gente vai aprender como expor essa aplicação, como expor os pods para serem acessados. Não só pelos pods, mesmo por outros pods, mas também por nós acessando de uma forma externa o serviço, tentando acessar pelo Kubernetes. Porque aqui, para a gente acessar a aplicação, a gente utilizou o kubectl port forward. Então, essa não é a maneira correta de fazer. A gente vai ver agora como utilizar o service para acessar da maneira correta.

---

← [Deployment - Prática](../m03-primeiros-passos/dp06-m03-a09-deployment-pratica.md) · [Services - Introdução](../m03-primeiros-passos/dp06-m03-a11-services-introducao.md) →
