---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Gerenciamento de Sincronização"
aula: 8
titulo: "Reconciliation Loop por WebHook"
duracao: "08:49"
status: transcrita
conteudo_id: 1105
video_id: "0039d8e6-9f3a-46ae-afcf-6557dea0a82e"
temas: []
---

# Reconciliation Loop por WebHook

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Gerenciamento de Sincronização](dp18-m04-gerenciamento-de-sincronizacao.md)

← [Alterando o Reconciliation Loop](../m04-gerenciamento-de-sincronizacao/dp18-m04-a07-alterando-o-reconciliation-loop.md) · [Introdução](../m05-estrategias-avancadas-de-implantacao/dp18-m05-a01-introducao.md) →

## Conteúdo

Link para a documentação:

[https://argo-cd.readthedocs.io/en/stable/operator-manual/webhook/](https://argo-cd.readthedocs.io/en/stable/operator-manual/webhook/)

## Transcrição

**[00:00]** Legal, você viu aqui como diminuir ou aumentar o tempo de sincronização, o reconciliation loop. Mas eu não quero fazer dessa forma, eu não quero fazer essa reconciliação periódica. Eu quero que seja em tempo real, onde eu altero o meu código no repositório e já seja aplicado no Argo CD. Dá para fazer isso? Dá. Você consegue isso utilizando a reconciliação, o reconciliation loop por webhook. Ou seja, sempre que for alterado o seu código na base, vai ser disparado o webhook para o endereço do Argo CD o Argo CD vai receber e vai fazer a alteração automaticamente em tempo real, então eu vou mostrar como fazer isso aqui no GitHub, mas você pode fazer isso no GitHub no GitLab, no Bitbucket no Azure DevOps e também no GOGS, então essasbucket, no Azure DevOps e também no GOGS.

**[01:05]** Então essas são as ferramentas que têm suporte. Eu vou deixar a documentação aí embaixo sobre o Webhook de reconciliação também para as outras plataformas, mas a gente vai fazer isso aqui no GitHub. E para isso, a primeira coisa que eu vou ter que fazer é configurar o Secret na configurar aqui um Secret no no argo-cd para adicionar aqui a credencial que eu vou utilizar no GitHub eu vou adicionar aqui um tolkien onde eu vou utilizar esse tolkien para autenticar o meu webhook. E eu também posso colocar um tamanho máximo do payload, do corpo do meu webhook.

**[01:52]** Mas aqui eu não vou fazer isso, eu só vou realmente trabalhar com o token. E aí para isso, a primeira coisa que eu vou ter que fazer é criar esse token com essa senha. Então, como eu vou trabalhar com o secret aqui no Argo CD, eu preciso criar essa senha, adicionar no meu secret, com base 64. Então, a primeira coisa que eu vou fazer é pegar esse conteúdo. Então, eu vou executar aqui o comando echo, passando aqui a senha que eu quero, e aí no caso eu vou botar aqui, vai, vou colocar aqui passando aqui a senha que eu quero e aí no caso eu vou botar aqui vai vou colocar aqui senha arroba vou botar aqui senha 1234 tão simples quanto isso e aí vou botar aqui base64 vou pegar aqui esse código e vou adicionar aqui no notepad vou botar aqui no notepad só para a gente poder ter aqui esse valor e aí eu vou agora alterar lá a minha secret e aí pra isso eu vou executar o kubectl get secret certo, menos n argo cd pra gente ver qual secret que eu vou ter que alterar.

**[03:06]** E aí eu tenho aqui, ó, o Argo CD Initial Admin Secret, que é pra pegar lá a senha inicial. Eu tenho do Redis, tem de notificação e eu tenho aqui, ó, o Argo CD Secret. É esse aqui que eu vou alterar. Então, eu venho aqui, Kubectl Edit Edit eu vou alterar então eu venho aqui cubctl edit edit secret vou pegar aqui o nome da minha secret que vai ser o argocd secret passando aqui menos n argocd e aí ele vai abrir aqui para mim a edição. Eu vou adicionar aqui no data o campo que vai ser a minha secret do GitHub. Então, boto aqui data.

**[03:54]** Não, data aqui já foi. No caso, webhook.github.secret E aí, cada serviço, cada ferramenta de repositório vai ter aqui um campo diferente. No Azure DevOps é um, no GitLab é um, e por aí vai. Por isso que eu vou deixar a documentação aí para você dar uma olhada. E aí, eu vou pegar aqui esse valor, certo? E vou colocar ele aqui. Salvo esse arquivo, ele vai alterar aqui. Se eu executar aqui o get de novo, ele agora vai ter mais um campo. Tinha cinco, agora tem seis.

**[04:40]** E aí agora as configurações que eu preciso fazer vão ser no meu repositório lá no GitHub, certo? Então eu vou vir aqui agora no meu repositório, aqui, beleza? Eu vou acessar o meu repositório e agora eu vou vir aqui em settings e vou adicionar aqui o webhook, certo? E é importante, pra saber o endereço exatamente, vou ter que pegar aqui a minha autenticação, só um instantinho, vou cortar aqui rapidinho, pronto, voltou aqui. Então, é importante pra conseguir aqui criar o webhook, pra ele disparar corretamente, eu tenho que ter aqui o endereço do meu endpoint, aqui do argocd, que no caso aqui é o IP que eu estou utilizando aqui para acessar ah Fabrício, mas se eu estiver utilizando o meu ambiente, como é que eu faço? Você pode utilizar o IP aqui com o Service Load Balancer também, você pode utilizar o Ingress também, sem problema nenhum.

**[05:50]** Se você estiver trabalhando com o ambiente local, você não vai conseguir porque o GitHub vai executar a requisição para um endereço que tem que estar acessível pela internet. Então, aqui, o Recurric reconciliation loop com o webhook, você tem que estar com acesso, ele tem que estar acessível aqui pela internet. Então no caso aqui eu vou pegar esse endereço, certo? Aqui, vou botar aqui o payload URL e definir aqui API barra webhook, que é o endereço. O content type eu vou colocar como JSON. E aqui, no caso, a secret, eu vou colocar a senha que eu coloquei, que eu defini aqui.

**[06:41]** Que vai ser o senha 1234. três quatro dessa forma aqui beleza e aí eu vou deixar aqui desabilitado certo eu vou deixar aqui desabilitado porque eu não tô utilizando o certificado corretamente certo vou botar aqui para qualquer evento de push e vou adicionar esse web Hulk beleza E aí beleza eu vou ter aqui já definido então agora se eu vir aqui na minha aplicação, vou botar aqui o webcolor, se eu vir aqui e alterar algo aqui no meu código, ele vai ter que fazer o reconciliation loop exatamente no mesmo momento.

**[07:39]** Então vamos testar aqui, deixa eu alterar aqui, botar para editar, deixa eu alterar aqui botar pra editar deixa eu maximizar aqui deixa eu fazer a alteração aqui direto botar por aqui mesmo e aí eu vou vir aqui e vou botar o blue vou botar aqui o blue e vou aumentar o número de réplicas réplicas vou botar aqui o Blue e vou aumentar o número de réplicas réplicas vou botar aqui como 10 certo E aí vamos botar aqui teste teste web Hulk E aí vamos ver vou adicionar aqui beleza comite E aí vamos lá lá exatamente no mesmo momento ele foi lá e fez a atualização.

**[08:27]** Então, se você precisa fazer a atualização em tempo real, no mesmo momento em que você altera o código, utiliza o Reconciliation Loop, certo? Então, eu vou deixar aí embaixo o link com a documentação para as outras ferramentas também, mas no GitHub Actions, ou melhor, no GitHub, você vai fazer dessa forma.

---

← [Alterando o Reconciliation Loop](../m04-gerenciamento-de-sincronizacao/dp18-m04-a07-alterando-o-reconciliation-loop.md) · [Introdução](../m05-estrategias-avancadas-de-implantacao/dp18-m05-a01-introducao.md) →
