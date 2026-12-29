---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Primeiros passos no ArgoCD"
aula: 5
titulo: "Application Básico com Manifesto ( Directory )"
duracao: "10:39"
status: transcrita
conteudo_id: 1068
video_id: "657729b3-0169-42c8-a1a5-32e7f62df8bf"
temas: []
---

# Application Básico com Manifesto ( Directory )

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Primeiros passos no ArgoCD](dp18-m03-primeiros-passos-no-argocd.md)

← [Gerenciando a minha Application](../m03-primeiros-passos-no-argocd/dp18-m03-a04-gerenciando-a-minha-application.md) · [Recursos Importantes do Application Directory](../m03-primeiros-passos-no-argocd/dp18-m03-a06-recursos-importantes-do-application-directory.md) →

## Conteúdo

Repositório do Projeto

[https://github.com/KubeDev/web-page-deploy](https://github.com/KubeDev/web-page-deploy)

## Transcrição

**[00:00]** Bom, já que você já viu agora como criar a application utilizando a interface aqui do Argo, vamos utilizar agora o manifesto. Mas primeiro eu vou fazer o seguinte, eu vou deletar aqui essa application, a operação que a gente não fez aqui antes. Então eu vou vir aqui, vou fazer a exclusão da minha application, e aí vou colocar aqui, vou dar um ok, beleza? E ele vai fazer aqui o processo de exclusão para a gente agora utilizar o manifesto. Então, enquanto ele está fazendo aqui a exclusão, eu vou fazer o seguinte, eu vou abrir aqui o terminal e eu vou abrir o VS Code.

**[00:48]** Aqui a gente vai trabalhar com arquivo em Elbow, preciso trabalhar com um editor de texto. Então eu vou utilizar aqui o VS Code, você pode utilizar qual você quiser, não tem problema nenhum. Um ponto importante que a gente precisa ter em mente quando vai começar a criar aqui a application. Eu preciso definir qual vai ser o tool, qual vai ser a ferramenta que eu vou utilizar para criar ali o meu manifesto final e fazer o deploy, criar a minha aplicação que vai ser gerenciada pelo application. No caso aqui, eu vou mostrar para você primeiro utilizando o application directory, onde eu defino um diretório onde eu vou ter os arquivos de manifesto para ser gerenciado pela minha application.

**[01:37]** Igualzinho eu fiz aqui com a interface. Depois a gente vai para o Helm e depois para o Customize. Então, beleza, definido isso que eu vou utilizar o Application Directory o próximo passo é definir aqui o meu manifesto da Application, então eu vou botar aqui, ó, app webcolor .yaml, certo? Vou deixar ele aqui, ok e aí eu vou fazer da mesma forma que eu crio qualquer manifesto no Kubernetes. Eu vou ter aqui o API version, e aí é claro que eu não vou utilizar os do Kubernetes, eu vou utilizar o específico do Argo CD, já que esse cara é um CRD, e esse cara é o Argo proj.io barra v1 alfa 1, quase que não saiu mas, beleza, API version Argo CD, certo?

**[02:37]** E o kind, o tipo de objeto que eu vou criar vai ser justamente um application vai ser uma aplicação que o Argo CD vai gerenciar, e aí eu vou criar vai ser justamente um application, vai ser uma aplicação que o ArgoCd vai gerenciar. E aí eu vou colocar aqui o metadata, definindo aqui o nome desse cara, que no caso vai ser webcolor mesmo, certo? colo, e um ponto importante aqui, você precisa definir a application no mesmo namespace que você fez o deploy do Argo CD dá pra fazer em outro namespace? Dá mas é uma boa prática você colocar esse namespace no mesmo namespace com a configuração que a gente utilizou aqui, ele só vai funcionar se a gente colocar no mesmo namespace, dá pra alterar essa configuração, a gente utilizou aqui, ele só vai funcionar se a gente colocar no mesmo namespace.

**[03:25]** Dá para alterar essa configuração, mas eu não recomendo. Então, vamos colocar aqui o namespace Argo CD, certo? E aqui, em seguida, eu vou definir o meu spec. E aí, praticamente tudo que eu coloquei lá na interface, aqui quando eu criei a aplicação, eu preciso definir aqui no manifesto também. Tanto que eu mostrei pra você que dá pra gente pegar ali o manifesto também pela interface. Então, agora o que eu vou fazer? Vou botar todas essas informações. Primeira informação que eu vou colocar aqui é o project. Qual vai ser o projeto que esse cara vai fazer parte?

**[04:12]** No caso, a gente utilizou o default. Eu vou utilizar o default aqui também. Agora, o próximo ponto é o source. O ponto é o source, qual vai ser o repositório Git que eu vou definir como base de verdade para a minha aplicação, para o deploy que eu estou gerenciando aqui no application. Então vou colocar aqui o meu source, o repo URL, e aí eu tenho que pegar aqui o repositório lá no GitHub. Deixa eu pegar aqui. Beleza. Opa, aqui. E você pode estar até se perguntando também, ponto importante, esses repositórios que eu estou utilizando, ou melhor, esse repositório que eu estou utilizando aqui, ele é público, eu não estou colocando nenhuma credencial.

**[05:05]** E aí você pode estar pensando, pô, Fabrício, eu quero botar meu repositório privado e tal. Calma, a gente vai ver isso na parte de segurança, mas por enquanto vamos trabalhar aqui com o repositório público mesmo, eu quero introduzir você nesse conhecimento pouco a pouco, para que fique claro cada conceito aqui que é importante. Depois aqui do repo URL, eu vou inserir o path, que é o caminho, o diretório, que vai ter ali os meus manifestos, que no caso aqui é o K8S. Então coloco aqui o K8S, beleza? Igualzinho a gente fez lá na interface. Eu vou ter também aqui o target revision e eu vou colocar aqui o head, como eu fiz também lá na interface.

**[05:56]** E aí, definido aqui o project, definido aqui o source, eu preciso definir o destino, destination, certo? E de novo, o que é o destination? É aonde eu vou aplicar o que está aqui no repositório. Onde é que vai ser o meu live source? Onde vai estar a minha aplicação rodando? Aqui é o target source e aqui é o live source, certo? Beleza. E agora eu vou... Ou melhor, target state e o live state. Vou ter aqui o source todo maluco. Mas aqui é o meu target state e aqui é o meu live state, certo?

**[06:44]** E aí eu vou colocar aqui o namespace, certo? E aí vai ser web-color e aí de novo, do modo que a gente está configurando aqui, eu preciso ter o namespace já criado. Depois a gente vai ver como alterar, mas por enquanto não. Então agora eu vou botar aqui o meu server, que vai ser o endereço aqui do cluster Kubernetes que eu vou trabalhar. No caso, eu vou botar o próprio cluster Kubernetes aqui, https kubernetes.default.svc, e está tudo bem, beleza, vai funcionar. Vc, e tá tudo bem, beleza, vai funcionar. E aqui ele já começa a soltar um spoiler, né, o Copilot, o SyncPoise, a gente não vai ver isso agora. Por enquanto, isso aqui já vai atender o que a gente precisa.

**[07:36]** Então, agora eu posso pegar esse cara, já vem aqui, ó, ls, beleza, e posso executar, cubctl, ó, ls, beleza, e posso executar, cubctl, apply-f, app, webcolor, e aí, se eu executar, a gente cancelar aqui, ó, já tenho aqui criado, né, o meu, o meu deploy, já tenho aqui criado o que eu quero que seja gerenciado pelo Argo CD. Tá da mesma forma que a gente fez na interface, porque eu não botei sincronização automática, nada disso, ele tá aqui, ó, como out of sync, está aqui como missing. Se eu der um sync agora, ele vai sincronizar todos esses caras.

**[08:29]** Ele vai começar a fazer todo o processo de sincronização e a minha aplicação vai estar rodando. Eu posso vir aqui agora, inclusive, né, e colocar pra acessar. E aí ele tem que acessar, no caso aqui deve estar com green, porque, né, se eu for lá no repositório, deixa eu ver aqui, ó, ele tá com green realmente. E aí, vamos fazer o seguinte agora, eu vou botar aqui, é, blue, certo? botar aqui blue, certo? Vamos botar aqui o blue e agora eu vou adicionar aqui esse cara vou botar versão blue opa, blue, e vamos agora fazer aqui o nosso commit beleza, alterou aqui e aí vamos ver aqui agora o que vai rolar.

**[09:29]** Deixa eu voltar aqui no Applications, dou aqui um refresh. Opa, aqui no caso eu estou no painel principal, não estou aqui dentro, aí ele não vai mostrar a atualização da aplicação, aqui no caso refresh eu tenho que selecionar qual que eu quero atualizar, aí vai fazer o refresh, aparece, sei lá, para mim, out of sync, e aí eu posso vir aqui e fazer o sync, poderia também fazer o refresh aqui, então vem aqui, sync, quero sincronizar, ele vai fazer lá o processo de atualização para mim, inclusive, a gente pode voltar aqui, olha lá, ele está fazendo, e aí, beleza, olha lá, ele já atualizou aqui para o Blue.

**[10:14]** Então, essa aqui é a forma básica de criar a nossa application utilizando o Application Director, utilizando a abordagem baseada em diretório com arquivo YAML e utilizando o application direct utilizando a abordagem baseada em diretório com arquivo yaml e utilizando o manifesto mas tem aqui alguns recursos a mais aqui que eu posso definir no application direct que eu quero te mostrar no próximo vídeo

---

← [Gerenciando a minha Application](../m03-primeiros-passos-no-argocd/dp18-m03-a04-gerenciando-a-minha-application.md) · [Recursos Importantes do Application Directory](../m03-primeiros-passos-no-argocd/dp18-m03-a06-recursos-importantes-do-application-directory.md) →
