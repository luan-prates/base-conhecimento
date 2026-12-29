---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Segurança e Controle em Argo CD"
aula: 6
titulo: "Configuração de Repositórios Privados"
duracao: "10:22"
status: transcrita
conteudo_id: 1136
video_id: "69740150-2c30-4e73-ae03-54f87f506404"
temas: []
---

# Configuração de Repositórios Privados

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Segurança e Controle em Argo CD](dp18-m07-seguranca-e-controle-em-argo-cd.md)

← [Gerenciamento do Admin](../m07-seguranca-e-controle-em-argo-cd/dp18-m07-a05-gerenciamento-do-admin.md) · [Introdução](../m08-gerenciamento-multi-cluster-com-argo-cd/dp18-m08-a01-introducao.md) →

## Transcrição

**[00:00]** Bom, a gente está aqui trabalhando com as applications no Argo CD. Aqui no caso eu tenho o Review de Filmes, eu tenho aqui o WebColor, mas tem um detalhe muito importante. Se eu entrar aqui na minha application e entrar aqui em Details e verificar aqui o meu repositório, você vai ver que esse repositório, Você vai ver que esse repositório, deixa eu entrar aqui, esse repositório é um repositório público. E todos os que a gente utilizou aqui até agora também são públicos. Ou seja, qualquer pessoa pode acessar. E no dia a dia, na nossa empresa e até nos nossos projetos pessoais, a gente não trabalha dessa forma.

**[00:48]** O correto é você ter um repositório privado com credenciais de acesso para você poder codificar e fazer a evolução do projeto, as alterações, criar novas features e tudo mais. Então, agora, o objetivo aqui é mostrar para você como fazer com que o Argo CD consiga autenticar aqui no seu repositório Git para você conseguir trabalhar com repositórios privados. E aí, para isso, eu criei aqui um repositório privado que é o webcolor deploy só que traço priv de privado se você olhar esse repositório aqui está como privado inclusive se eu pegar aqui o endereço aqui na application vir aqui e alterar no manifesto, deixa eu pegar ele aqui, eu vou deletar aqui, por exemplo, o review de filmes, vou executar aqui, cubctl, delete, menos f, app, web, que é o review de filmes, e eu vou alterar ele aqui primeiro poderia ter alterado direto e atualizar mas eu vou fazer aqui dessa forma botar aqui pelo webcaller deploy priv, e vamos aplicar ele aqui agora, cubectl apply menos f app web, tão simples quanto isso.

**[02:25]** Atualizar aqui de novo. E aí vamos ver. Você vai perceber que eu não consigo acessar o repositório. Por quê? Porque eu não estou autenticado. Então agora vamos fazer esse cara aqui funcionar. Já alterei a minha application application mas vamos fazer aqui esse cara autenticar é primeiro que para autenticar aqui no github eu posso trabalhar com ssh ou https eu gosto e normalmente a gente utiliza o ssh então eu vou fazer o seguinte a gente vai trabalhar aqui com o SSH. Para trabalhar com o SSH eu tenho que criar um par de chaves, a chave pública e a chave privada, onde a chave pública eu vou colocar lá na minha conta do GitHub e a minha conta privada eu vou utilizar para, a minha chave privada eu vou utilizar para autenticar.

**[03:24]** Então eu vou criar esse par de chave para poder colocar lá, senão não consigo. Então, vamos lá. Para isso, eu vou executar o comando ssh keygen, certo? Keygen. Vou executar aqui o "-t", para botar aqui a criptografia, que vai ser rsa, e eu vou botar aqui o "-b", que vai ser 2048, certo? Vai ser o tamanho ali da minha chave. Ele vai perguntar onde é que eu quero salvar, eu vou fazer o seguinte, eu vou salvar aqui no meu diretório lá, mas eu vou criar aqui uma chave Argo, certo? Argo CD, vou executar, não vou botar senha, beleza? E aí eu vou gerar aqui o meu par de chave, certo? Se eu vir aqui agora, é is.oppa, vou botar aqui no meu diretório home, barra.ssh, eu vou ter aqui as minhas chaves, inclusive eu tenho aqui a argocd, com a pública e com a privada.

**[04:25]** A pública, como eu disse, eu tenho que pegar aqui e adicionar na minha conta lá do GitHub, certo? ArgoCD.pub, beleza. E aí eu vou pegar aqui, ok. Vou colocar aqui na minha conta, vou acessar aqui, settings, vou vir aqui em SSH e vou adicionar esse cara, certo? Vou botar aqui aula, argo, cd e aí vou colar aqui a chave, beleza? E aí, vou colar aqui a chave, beleza? Então, agora, o meu GitHub, deixa eu até colocar aqui a autenticação, ele vai conseguir trabalhar aqui com essa chave.

**[05:17]** Deixa eu adicionar aqui. Espera aí. Beleza, deixa eu só colocar aqui o meu código. Beleza. beleza ok então aqui eu adicionei ó é aula argocd ok e agora se eu voltar lá na minha conta não deixa eu pegar aqui a url aqui ó eu consigo... Eu vou conseguir aqui acessar esse repositório. Mas eu tenho que fazer uma outra alteração. Por quê? Porque aqui eu estou utilizando o HTTPS. Até agora a gente utilizou o HTTPS, na verdade. Então, eu agora vou vir aqui e vou alterar o endereço para trabalhar com aqui o SSH.

**[06:13]** Então, beleza. Vou colocar esse carinha dessa forma. Já vou aqui executar o Apply, certo? Aqui de novo. Aqui, o Apply. No caso aqui, ele já configurou, se a gente olhar aqui de novo, vamos ver aqui, ó, ele já alterou no repositório, mas ainda não funcionou. Por quê? Porque eu peguei a chave pública e coloquei no GitHub, mas eu ainda não adicionei aqui a chave privada, né, e o repositório no Argo CD. Eu posso vir aqui em Settings, na interface, e adicionar aqui repositories, repositórios, e conectar esse repositório. Ele pede via SSH e aí eu posso colocar aqui o projeto, o repositório e tudo mais.

**[07:05]** Mas eu vou fazer o seguinte, eu vou adicionar ele via linha de comando. Então, primeiro eu vou autenticar aqui, né? Argo CD, login. Vou vir aqui com o endereço, certo? Colocar aqui. aqui com o endereço, certo? Colocar aqui, é o user account, eu vou, ah, user, username, né, username, passar aqui o admin, né, o password, eu vou pegar aqui a minha senha, deixa eu pegar esse carinha aqui, né, a minha senha, e aí, beleza, né, executo aqui, beleza. Eu agora posso fazer o seguinte. Eu posso executar o comando argo cd repo add.

**[08:16]** E aí eu vou pegar aqui o meu endereço do repositório. Cadê? Está aqui. Aqui o meu repositório. Passar aqui o name. E aí eu vou botar aula Argo CD. Passar aqui também o SSH private key path. Certo? E aí aqui eu vou passar aonde está a minha chave privada. É a forma mais fácil, mais rápida de você fazer essa configuração. Eu venho aqui, Argo CD, e aí eu vou vincular ao projeto. Posso botar aqui, Project Default. Se não me engano, deixa eu até dar uma olhada aqui, mas espera aí.

**[09:01]** Ah não, ele está no exemplo Project. Eu venho aqui, boto aqui, exemplo project, executo. E aí ele vai adicionar. Se eu olhar aqui agora, se eu atualizar aqui, eu já tenho aqui o meu repositório adicionado, certo? E aí eu consigo acessar agora aqui a minha aplicação deixa eu sincronizar aqui e aí vamos ver o que que vai acontecer sincronizo, olha lá, agora funcionou, por quê? Porque eu coloquei a autenticação correta coloquei a minha chave SSH, adicionei aqui o meu repositório certo? E aí eu consigo trabalhar tranquilamente.

**[09:48]** Então dessa forma você consegue adicionar os seus repositórios aqui, vincular aos seus projetos. Eu recomendo que você sempre coloque aqui o projeto que ele vai fazer parte e aí você consegue trabalhar numa boa com os seus repositórios, mesmo que eles precisem de autenticação. Então, aqui, ele já foi lá e sincronizou. Certo? Então, dessa forma, você consegue trabalhar com os repositórios privados da sua empresa ou dos seus projetos pessoais.

---

← [Gerenciamento do Admin](../m07-seguranca-e-controle-em-argo-cd/dp18-m07-a05-gerenciamento-do-admin.md) · [Introdução](../m08-gerenciamento-multi-cluster-com-argo-cd/dp18-m08-a01-introducao.md) →
