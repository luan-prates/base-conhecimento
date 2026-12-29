---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Segurança e Controle em Argo CD"
aula: 4
titulo: "Service Accounts e Project Roles"
duracao: "15:59"
status: transcrita
conteudo_id: 1134
video_id: "4655c2af-afa4-42f9-a125-67633dba6c4b"
temas: []
---

# Service Accounts e Project Roles

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Segurança e Controle em Argo CD](dp18-m07-seguranca-e-controle-em-argo-cd.md)

← [RBAC e Policies](../m07-seguranca-e-controle-em-argo-cd/dp18-m07-a03-rbac-e-policies.md) · [Gerenciamento do Admin](../m07-seguranca-e-controle-em-argo-cd/dp18-m07-a05-gerenciamento-do-admin.md) →

## Transcrição

**[00:00]** Bom, até agora você viu como trabalhar com autenticação aqui, autorização no Argo CD, só que a nível de usuário. Eu peguei aqui, autentiquei na interface, autentiquei no CLI, no Argo CD CLI, e consegui fazer aqui as operações, tem sincronização, listei e tudo mais. Agora, tem um ponto muito importante. O usuário sou eu, você, alguém que faz parte da equipe, beleza. Mas, muitas vezes, a gente também precisa autenticar numa ferramenta, que no caso o Argo CD, para fazer o processo de atualização, trabalhar com recursos, só que de forma automatizada, utilizando um software, um script ou uma pipeline.

**[00:47]** E para isso, eu não vou usar o usuário Fabrício para fazer esse processo. Eu preciso criar um service account. Ou seja, eu preciso criar um usuário para o meu software, para o meu robô, para a minha automação. E aí, eu quero mostrar agora para você como você pode fazer isso. Então, para fazer a criação de um service account é muito simples. Eu vou compartilhar aqui a minha tela. E basicamente aqui, dessa forma local de trabalhar com o Argo CD, eu vou criar um service account simplesmente criando como se fosse um usuário, mas eu não vou dar autenticação via login, eu não vou dar uma senha para esse usuário. Então, por exemplo, vamos ver aqui, deixa eu executar aqui, kubectl get config map, certo, "-n", Argo CD. E aí Menos N, Argo CD.

**[01:46]** E aí, eu tenho aqui o Argo CD CM, que é onde eu tenho aqui os meus usuários. E eu vou colocar aqui o usuário, ou melhor, o nome aqui do config map. Vou botar aqui o edit. E aí, vamos editar aqui esse config map e aí, aqui eu tenho o account Fabrício Veronese para criar um service account, é tranquilo o que eu vou fazer? Eu vou vir aqui vou adicionar uma nova linha e eu vou chamar aqui por exemplo, esse usuário de pipeline e o service account ele só não tem a capability aqui de login. Ou seja, eu só vou autenticar e utilizar esse usuário, que na verdade é o Service Account, via API Key.

**[02:38]** E aí eu consigo criar aqui os Service Accounts para trabalhar com as minhas automações com os meus scripts e com os meus softwares ali integrado com o argocd então se eu salvar aqui na beleza eu criei ali e para utilizar esse cara que que eu vou fazer eu vou criar lá o token então antes da gente criar lá o token. Então, antes da gente criar aqui o token e utilizar, eu vou fazer o seguinte, eu vou adicionar também permissão pra esse cara, né? Na verdade, eu vou fazer o seguinte, eu vou testar ele aqui antes sem a permissão. Então, vamos lá. Eu tenho aqui, eu vou executar o ArgoCD, account, generate token e eu vou utilizar aqui o account pipeline certo? opa! ah! o que eu não fiz aqui? eu tenho que trocar provavelmente eu tô aqui aqui, deixa eu ver aqui.

**[03:46]** Eu tô aqui com a com, eu tô com um token lá do Fabrício Veronese aqui na minha máquina. Se eu procurar aqui env, vamos botar aqui um grep. Certo? Opa! Grep é argo cd. Ah, tá lá. Vou fazer aqui um unset. Pegar aqui. O que que tá acontecendo? Eu tô executando o comando, só que ele tá executando como Fabrício Veronese. Fabrício Veronese não pode gerar token. Então eu tiro aqui pra poder gerar o token como ADM. Então vem aqui, ó. Account generate token, beleza? Ele vai gerar aqui o token. Eu vou executar aqui o export, botando aqui o argo cd underscore alph underscore token.

**[04:43]** E vou colocar aqui o token. E aí agora, como eu coloquei o token da pipeline aqui, eu vou estar utilizando aqui como o service account da pipeline. Então, por exemplo, eu posso ver aqui, argo cd app list. Vamos ver o que vai acontecer lá, ó. Não tem aqui nenhum, nenhuma application. E aí você pode estar pensando, pô, Fabrício, mas, cara, eu tenho aqui a autenticação, né, beleza, o CFC Account, mas deveria aparecer. esse account, mas deveria aparecer. Se a gente der uma olhada aqui, lá no nosso config map, kubectl get, botar aqui config map, certo?

**[05:34]** Menos n, argo cd, vamos dar uma olhada aqui no nosso rbac. Se a gente olhar aqui, kubectl edit, config map, botectl, edit, config, map, botar aqui o nome, "-n argocd", vamos dar uma olhada. Eu não tenho aqui a policy default. Então, por padrão, realmente eu não vou ter acesso a nada. Mas eu posso fazer o seguinte, eu posso adicionar aqui policies específicas para o meu service account. e aí eu posso, deixa eu pegar aqui também o resto, botar aqui o get, vir aqui e colocar a mesma coisa aqui, copiando aqui, um copy and paste aqui, maneiríssimo.

**[06:41]** Então criando aqui a policy de get e de sync aqui para a role pipeline sync, eu posso adicionar aqui o g pipeline e adicionar para ele aqui a role pipeline sync. Vou botar aqui de volta. Aqui, dessa forma e aí eu consigo novamente se eu executar aqui o app list agora ele funciona e eu posso inclusive executar aqui argocd app sync executar aqui, Argo CD, App, Sync, botar aqui Web, Color, para fazer aqui a sincronização.

**[07:34]** Então, quando eu trabalho com o Service Principal, basicamente eu vou tirar a capability de login, vou trabalhar só com API Key e aí eu já vou trabalhar com o Service Account. E aí eu vou fazer as permissões como se eu estivesse fazendo ali para qualquer usuário, adicionando a role e fazendo aqui o vínculo, vinculando aqui no meu Service Account. meu service account. Mas eu posso também fazer o seguinte, vincular as permissões em um service account, em um usuário, direto no meu app project. Aqui, por exemplo, eu tenho dois projects. Eu tenho o project que aqui no caso não está listando, deixa eu pegar aqui o admin.

**[08:23]** Aqui no caso eu tenho dois projects eu tenho o default e eu tenho o exemplo project eu posso definir aqui permissões direto direto aqui no app project, aqui ó, inclusive está aqui roles, eu posso adicionar a roller aqui diretamente, adicionar aqui as policies e aí vincular aqui ao meu service principal, ao meu usuário, sem problema nenhum, vou fazer isso aqui agora, deixa eu voltar aqui no meu app project e eu posso adicionar aqui no meu próprio manifesto poderia fazer ali na interface também mas eu vou mostrar aqui utilizando o manifesto, adicionar aqui umas holes aqui no meu app project aqui ó, holes opa, faz certo dá certo, vamos lá, holes ok beleza e aí eu adiciono Faz certo? Dá certo? Vamos lá. Roles. Ok. Beleza.

**[09:27]** E aí eu adiciono name. Vou botar aqui pipeline sync. Certo? E aí eu vou botar aqui uma description. Vai ser role para sincronização automática. Certo? E aí, eu vou botar aqui as policies vinculadas aqui ao meu projeto, ao meu app project. Então, pegar aqui as policies. A forma de declarar é igualzinho. Inclusive, eu posso pegar aqui, ó. Vou vir aqui. Botar aqui para editar. Eu posso pegar aqui a mesma coisa.

**[10:12]** Posso pegar aqui, ó. O pipeline sync. E aí, eu adiciono aqui. Opa! É importante colocar aqui dessa forma, certo? Colocando aqui, certo? Beleza. A única coisa que eu vou alterar é que ao invés de ter aqui a role dessa forma aqui eu vou colocar proj e aí eu coloco o nome do meu projeto que vai ser o exemplo exemplo project é dessa forma aqui, pegando aqui exemplo project e aí eu coloco assim certo?

**[11:07]** tiro aqui a role, coloco aqui dessa forma beleza, e aí agora, o que eu vou fazer aqui eu vou definir o groups e aqui eu vou botar o meu usuário, ah Fabrício, mas é, cara, você está colocando aqui em grupo? Não. Pode botar um usuário que vai ter aqui o mesmo efeito. Certo? Salvei aqui. E aí, agora eu vou fazer o seguinte. Eu vou deletar essas duas linhas aqui. Certo? Vamos lá. Deletar aqui, aqui e aqui, certo? Beleza, vou salvar, e aí, agora, como eu tirei essa permissão no meu, nas minhas policies, se eu executar aqui o list de novo, ele não aparece nada, ele não vai funcionar, inclusive, se eu der um sync aqui, permissão negada, não vai funcionar.

**[12:08]** Mas, quando eu atualizar aqui agora o meu App Project, adicionando aqui essa role aqui no App Project, vinculando aqui ao pipeline, que é o meu service account, e eu poderia colocar aqui Fabrício Veronese, qualquer outro que eu quisesse, ele vai mudar ali as permissões. Cube CTR, Apply, menos F, Project. Aqui, beleza. Aplico. Olha lá, configurou. Se eu executar aqui de novo, vamos ver aqui o list. Olha lá. Eu consigo ver todas as aplicações, todas as applications que estão no meu app project.

**[12:57]** No caso, review filmes. O outro está no default. No default. Vamos ver. O outro está no default. E aí eu não vou ter o acesso, mas aqui eu posso, inclusive, agora, ó, AppSync, é, qual é o nome mesmo? Review Filmes, aqui, ó, Review Filmes, executo, ele vai fazer aqui a sincronização, opa, Review Filmes fez vamos ver aqui porque não e viu filmes certo vamos ver aqui o que aconteceu e vamos ver aqui deixa eu ver aqui porque que não fez a aplicação a faz applications, ah, faz certo que dá certo, né?

**[13:54]** Vamos lá, aplico aqui, beleza, apply, review films, vamos ver, ah lá, funcionou, faz certo que dá certo, esse copy and paste, né, dá nisso, eu não consigo ali fazer, então é importante você entender que você pode colocar dessa forma aqui as roles vinculadas ao App Project e isso é muito bom porque você tem esse controle, você tem a granularidade aqui, se você quiser dar permissões específicas para as applications de um App Project, para um usuário, para um service account, fazendo isso aqui direto no manifesto, você consegue ter essa granularidade, esse controle. E aí, esse App Project, por algum motivo, não existe mais, você deletou, todas as permissões vão embora também. Você não precisa se preocupar em colocar as policies lá no policies.csv, acabar esquecendo ou algo do tipo.

**[14:48]** Então, principalmente quando a gente fala em automação, é legal colocar aqui vinculado ao App Project, você colocar as permissões do seu service account ali. E aí, só para a gente ver aqui, deixa eu mostrar aqui para você também, aqui na interface, se a gente olhar aqui em Projects, eu estou aqui no Fabrício, vamos voltar aqui para o outro, para o Admin, se eu vir aqui, eu tenho, eu entrei em Clusters, se eu vir aqui da Rory e também aqui a pólice e aqui aos grupos. Eu poderia vir aqui, por exemplo, botar também Fabrício Veronese, qualquer outro que eu quisesse, adiciono aqui e aí, beleza, certo? Então, dessa forma, você consegue fazer um gerenciamento refinado das políticas de acesso no Argo CD.

**[15:51]** Agora que você sabe como fazer isso, vamos ver como gerenciar também o usuário administrativo no próximo vídeo.

---

← [RBAC e Policies](../m07-seguranca-e-controle-em-argo-cd/dp18-m07-a03-rbac-e-policies.md) · [Gerenciamento do Admin](../m07-seguranca-e-controle-em-argo-cd/dp18-m07-a05-gerenciamento-do-admin.md) →
