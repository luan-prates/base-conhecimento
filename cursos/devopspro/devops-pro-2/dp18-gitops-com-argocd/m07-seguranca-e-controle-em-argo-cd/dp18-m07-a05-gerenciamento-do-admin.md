---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Segurança e Controle em Argo CD"
aula: 5
titulo: "Gerenciamento do Admin"
duracao: "05:56"
status: transcrita
conteudo_id: 1135
video_id: "a84c3768-6048-4da3-af75-163c9fe4d86c"
temas: []
---

# Gerenciamento do Admin

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Segurança e Controle em Argo CD](dp18-m07-seguranca-e-controle-em-argo-cd.md)

← [Service Accounts e Project Roles](../m07-seguranca-e-controle-em-argo-cd/dp18-m07-a04-service-accounts-e-project-roles.md) · [Configuração de Repositórios Privados](../m07-seguranca-e-controle-em-argo-cd/dp18-m07-a06-configuracao-de-repositorios-privados.md) →

## Transcrição

**[00:00]** Bom, então agora que você conseguiu criar novos usuários, conseguiu criar service account, você consegue agora fazer o gerenciamento de autenticação e autorização também no Argo CD, uma outra boa prática é você deletar o usuário admin. Por quê? Porque o usuário admin é muito fácil de entender que existe esse usuário e tentar quebrar a senha. muito fácil de entender que existe esse usuário e tentar quebrar a senha. Ou, caso alguém tenha acesso ao usuário admin, a credencial de acesso, você pode perder o seu Argo CD. Então, criou os usuários, deu ali todo o permissionamento, deleta esse cara pra você não ter problemas. E pra fazer isso, é bem tranquilo. Na verdade, não é deletar, é desabilitar o admin.

**[00:46]** Para desabilitar o admin, é bem tranquilo. A gente pode vir aqui, CubeCTL, Edit, Config, Map, certo? Ir lá no Argo CD CM, certo? Menos N, Argo CD. Editar lá o nosso arquivo de cont N, Argo CD. Editar lá o nosso arquivo de contas do Argo CD. E adicionar aqui o admin.enabled. E colocar aqui como, vou botar aqui entre aspas como false. Certo? Tão simples quanto isso. E aí agora se eu vir aqui tentar executar alguma operação deixa eu primeiro tirar aqui o meu token então deixa eu vir aqui env dar aqui um grep com argo vou botar aqui o "-i", para poder tirar esse token, certo?

**[01:54]** Vamos executar aqui, por exemplo, o argo cd app list. Vamos ver o que vai acontecer. Olha lá. Eu não estou autenticado. Por quê? Porque o admin foi removido. Então, dessa forma, eu desabilito aqui o usuário admin. Agora, digamos que você queira reabilitar esse cara. Putz, você teve algum problema ali e precisa do admin de volta. É só você vir aqui adicionar aqui de novo o admin tirar aqui o admin enabled certo? e vir aqui e botar, vamos lá o accounts .admin e aí você pode botar aqui só o acesso de login okmin e aí você pode botar aqui só o acesso de login ok? e aí depois disso o que você precisa fazer?

**[02:53]** vir aqui kubectl e deletar a senha que é gerada aqui pra ele vindo aqui kubectl get secret, e aí vamos botar aqui "-n argo cd", e aí aqui, ó, eu tenho o argo cd secret, eu posso vir aqui, ó, kubectl edit secret, botar aqui o nome da Secret Menos N Argo CD Certo? E aí aqui, ó Eu tenho a senha de todos os usuários Aqui, ó Armazenadas E aqui O momento em que foi criada essa senha E aí eu venho aqui, ó Admin password Eu vou deletar esse cara, ó Deleto esse Deleto esse E aí eu venho aqui ó admin password eu vou deletar esse cara deleto esse deleto esse e aí eu venho aqui e ele vai zerar aqui a senha e aí como é que eu pego essa senha novamente simplesmente pego ali aquele comando do init ao password admin password que vai estar aí embaixo também. Executo e está aqui, ó.

**[04:06]** Eu tenho aqui a senha, certo? E aí, vamos lá. Ah, importante. Eu tenho que reiniciar aqui o Argo CD. Kubectl get Argo CD. Ou melhor, get pod-n Argo cd. Ou melhor, get pod. Menos n, argo cd. Aqui no caso, eu vou pegar aqui o meu server. Cadê o meu argo cd server? Kubectl. Delete. Pod. Deleto aqui meu argo. Cd. Beleza, argo. Decidi. Beleza. E vai recriar. Cadê? Está aqui. Está criando novamente.

**[04:53]** Vamos lá. Deixei criar aqui novamente. Vamos lá. Está iniciando aqui. Vamos lá. Tá iniciando aqui. Vamos lá. Vamos ver aqui. Ah lá, já foi. Agora eu posso ver aqui. Ah lá, você vê que ele já gerou uma nova senha. E aí, eu posso vir aqui, deixa eu ver se é esse carinha aqui mesmo, ele já saiu aqui, admin, coloco a senha, e aí ele autentica novamente.

**[05:40]** Certo? Então, essas são as etapas para você desabilitar e para você reabilitar o seu admin aqui do Argo CD, certo? Então, essas são as etapas para você desabilitar e para você reabilitar o seu admin aqui do Argo CD, certo? Então, agora, vamos ver como a gente consegue gerenciar repositórios privados no Argo CD.

---

← [Service Accounts e Project Roles](../m07-seguranca-e-controle-em-argo-cd/dp18-m07-a04-service-accounts-e-project-roles.md) · [Configuração de Repositórios Privados](../m07-seguranca-e-controle-em-argo-cd/dp18-m07-a06-configuracao-de-repositorios-privados.md) →
