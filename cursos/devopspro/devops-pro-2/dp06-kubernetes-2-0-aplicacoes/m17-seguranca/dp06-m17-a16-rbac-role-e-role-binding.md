---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Segurança"
aula: 16
titulo: "RBAC - Role e Role Binding"
duracao: "07:33"
status: transcrita
conteudo_id: 867
video_id: "0eb7df9d-8435-471d-a19a-652c1a5f3a43"
temas: []
---

# RBAC - Role e Role Binding

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Segurança](dp06-m17-seguranca.md)

← [RBAC - Prática (Restringindo acesso)](../m17-seguranca/dp06-m17-a15-rbac-pratica-restringindo-acesso.md) · [Network Policy - Introdução](../m17-seguranca/dp06-m17-a17-network-policy-introducao.md) →

## Transcrição

**[00:00]** Agora então vamos começar a restringir aqui o acesso aos recursos do Kubernetes, aos objetos do Kubernetes, só a nível de namespaces. Eu só vou deixar aqui os objetos do namespace default. Só o namespace em si, só o objeto namespace que eu vou deixar ele pegar de todos por conta lá da combo box e a gente vê essa troca certo então eu vou alterar aqui o cluster role eu vou tirar aqui o acesso ao pod eu vou tirar esse aqui em relação ao deployment certo vou remover isso aqui e aí eu vou executar aqui agora vou dar um clear e executar aqui kubectl get pod ou melhor kubectl apply-f deployment para ele alterar aqui e agora eu vou fazer o seguinte eu quero que ele tenha acesso aos pods e aos deployments do namespace default.

**[01:07]** Do kubisystem eu não quero. Eu não quero que ele tenha acesso aos recursos do sistema do Kubernetes. Então, para isso, no lugar da cluster role, eu vou criar uma role. E depois eu vou criar um role bind para fazer esse vínculo. Então, você percebe que eu posso ter inclusive um cluster role, uma role e ter um cluster role bind e um role bind vinculado ao mesmo service account que é o que a gente vai fazer agora. Então eu vou fazer o seguinte, eu vou copiar essa estrutura aqui porque basicamente a estrutura é a mesma então eu vou colar aqui embaixo e eu só vou mudar aqui o lance do nome eu vou trocar aqui vou botar role certo e aí eu vou colocar aqui vou botar aqui full access role tá não vou alterar aqui o nome não e como eu tô trabalhando com a role ela é namespace já tem vínculo com o namespace eu tô trabalhando com a Rory, a Rory ela é já tem vínculo com o eu tô limitando ali os acessos a nível de então eu tenho que colocar aqui também o então aqui no caso eu vou colocar o pra limitar o acesso ou melhor permitir aqui os acessos default e aqui eu vou colocar o API groups vazio, vou listar aqui os pods, vou dar permissão de get e de list e eu vou adicionar aqui também o deployment que no caso vai utilizar aqui o apps, vou colocar aqui o deployment certo? E também get e list e é claro, como eu estou criando aqui uma role, eu tenho que criar também

**[02:48]** um role binding. Então, eu vou vir aqui, vou digitar aqui agora a estrutura de role binding. E também, vou utilizar aqui como base, como cola, vamos dizer assim, o meu cluster role binding, porque a estrutura é basicamente a mesma. E não faz diferença aqui a ordem que eu estou fazendo, não. É claro que eu tenho que criar primeiro a role e o cluster role para poder fazer depois aqui o bind. Mas, assim, se eu vou colocar aqui o cluster role ou o cluster role bind antes não vai fazer diferença e aqui eu vou mudar ao invés de cluster role bind eu vou botar role bind e aqui eu vou colocar o nome aqui no caso a eu vou até botar aqui como role binding beleza deixa eu botar aqui rolebinding default certo e aqui que que eu vou fazer mesmo estrutura botando aqui o namespace e no caso aqui eu tenho que colocar também o namespace que vai ser o default certo dessa forma aqui eu vou tá dando o vínculo aqui a essa role dentro desse name space que é o name space default aqui eu vou manter o service account é aqui o mesmo certo e eu vou colocar aqui no caso agora a minha role a role que eu vou utilizar aqui no caso não vai ser o full access vai ser o full access role certo vem aqui beleza cadê cadê aqui o meu full

**[04:29]** access role certo aqui certo role bind beleza aqui e agora a gente já pode executar ou precisa botar o name space aqui não porque eu já tô colocando o namespace aqui no role by então agora executa aqui por CTL a põe menos f deployment e é bom beleza vamos ver aqui o que que vai acontecer eu vou trocar aqui vamos ver aqui vou tirar aqui beleza vamos aqui em pode a isto agora deixa eu vir aqui em cubi system seu fone com o bici tem ele dá erro se for no log de chover aqui agora ea publicitari apoia menos f depoimento com a cta apoiam pod, pegar aqui, kubectl, logs, executo, vamos ver aqui qual é o erro?

**[05:30]** Ó, o erro é justamente que ele não tem acesso aqui aos pods no kubecystem. Se eu quiser dar esse acesso, eu posso, eu posso copiar aqui, tá? Posso copiar aqui, e aí eu coloco o acesso para ele também no caso aqui eu vou criar aqui deixou só separar aqui o cluster role role role binding aqui eu vou só botar cadê role binding deixa eu pegar aqui tem tem a role role binding role binding aqui me confundi aqui no copiar e colar deixa eu pegar aqui eu tenho o role binding e tenho a role vou pegar aqui deixa eu pegar esse carinha aqui pegar aqui, e aí no final aqui embaixo, deixa eu dar um espaço aqui só para não confundir e quando tem muito arquivo assim acaba confundindo mesmo normal então aqui ó que que eu vou fazer vou botar o namespace como cubisystem certo aqui no caso cubisystem também você vê que eu posso manter o nome não tem problema porque está em outro name space aqui o service account eu vou manter esse aqui porque porque é mesmo o service account no name space default se eu vir aqui agora um apply agora sim eu vou dar um apply ele vai criar aqui novamente novamente. Se eu der um Refresh, ele agora funciona.

**[07:07]** Por quê? Porque eu tenho a permissão. Porque eu criei a role, criei o role base vinculado ao Service Account aqui do meu Cubboard. Então é assim que eu dou permissão de acesso aos objetos do Kubernetes, ao Service Account, ao User e ao grupo de usuário também. De novo, aqui a gente trabalhou com o Service Account, mas no Kubernetes Administração, você vai ver como funciona com o user e também com o grupo.

---

← [RBAC - Prática (Restringindo acesso)](../m17-seguranca/dp06-m17-a15-rbac-pratica-restringindo-acesso.md) · [Network Policy - Introdução](../m17-seguranca/dp06-m17-a17-network-policy-introducao.md) →
