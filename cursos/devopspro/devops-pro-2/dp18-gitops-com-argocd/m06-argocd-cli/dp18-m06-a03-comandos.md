---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "ArgoCD CLI"
aula: 3
titulo: "Comandos"
duracao: "08:00"
status: transcrita
conteudo_id: 1130
video_id: "6f506c67-93b8-4ad7-9ce3-605ff0b920d4"
temas: []
---

# Comandos

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [ArgoCD CLI](dp18-m06-argocd-cli.md)

← [Instalação](../m06-argocd-cli/dp18-m06-a02-instalacao.md) · [Introdução](../m07-seguranca-e-controle-em-argo-cd/dp18-m07-a01-introducao.md) →

## Transcrição

**[00:00]** O primeiro comando que eu quero mostrar para você aqui é o Argo CD App List. Ou seja, esse comando lista as aplicações que eu tenho no Argo CD. E agora ele está mostrando aqui assim bagunçado. Eu vou diminuir aqui um pouquinho. E a gente consegue ver aqui todas as informações no meu Argo CD. Aqui, eu consigo ver o nome da minha application, eu consigo ver o cluster que ele está sendo executado, consigo ver o namespace, o projeto que ele está vinculado, o status, no caso aqui, ele está sincronizado, a saúde dessa minha application, o sync policy, conditions, eu tenho o repo.

**[00:52]** Então eu tenho aqui várias informações referentes às minhas applications. Então a Argo App List vai listar as applications que eu tenho ali no Argo CD. Vai listar as applications que eu tenho ali no Argo CD. E eu posso também criar uma application utilizando a linha de comando. Para isso, eu vou utilizar o Argo CD App Create. E aí eu vou criar aqui uma nova application. Eu vou botar aqui, segundo... Eu vou botar aqui Rotten Potatoes, deixa eu ver aqui qual era o nome do que eu tinha, ah não, é Review Filmes então agora eu vou botar aqui Rotten Potatoes opa Potatoes certo, e aí eu preciso passar os parâmetros, primeiro o repo, que vai ser o repositório eu vou copiar tudo aqui igual desse review de filmes.

**[01:48]** Certo? Então eu vou vir aqui em detail e eu vou pegar aqui, ó. Vai ser... O repo vai ser esse carinha aqui. Beleza? O path vai ser o mesmo também. Aqui, ó. Review. Certo? Opa. Ok. O dash o mesmo também aqui ó review certo opa ok é o dash server que é o cluster kubernetes que eu vou executar esse cara deste nem space que aí no caso eu vou botar outro vou botar aqui é qual foi que eu tinha colocado aqui é review eu vou botar aqui hot em potatoes certo executo e aí ele vai criar a application para mim eu posso inclusive executar aqui ó argocd app list e aí vai mostrar aqui ó outro outra application aqui criado aqui no caso ele tá out of sync aqui ó out of sync ele Aqui, out of sync. Ele está aqui como missing.

**[03:05]** Provavelmente, por quê? Aqui o sync policy está manual. E aí, provavelmente, o que aconteceu? Não tem o namespace lá no cluster Kubernetes. Deixa eu ver aqui. Vamos ver aqui. Cadê? Rotten potatoes. Aqui, out sync. Vamos ver aqui o que aconteceu. Aqui, vamos ver aqui O que aconteceu Aqui, vamos lá Aqui ele deu Algum problema, vamos ver aqui Deixa eu ver aqui Sumar, eventos Beleza Deixa eu dar o sync aqui Ah, porque a sincronização está manual Mas mesmo assim ele falhou. Por quê? Olha lá, não tem o namespace. Não tem problema. Você vê que essa aqui é a sincronização padrão.

**[03:53]** Se eu vir aqui agora, CubeCTL, Create, NS, beleza? Está aqui, sync de novo. Aí ele vai fazer a sincronização. Certo? Deu algum erro aqui? O que aconteceu? Ah. Aqui no caso eu estou utilizando a mesma porta. No Node Port. O problema na sincronização. Porque eu estou usando o mesmo manifesto. Mas enfim. Você viu aqui como criar a sincronização. Mas enfim, essa criação dessa forma da minha application, eu não recomendo que você faça dessa forma. Por quê? Porque você perde o manifesto, você não vai ter ali o manifesto para você colocar no repositório e versionar. Você está trabalhando de forma imperativa.

**[04:47]** Então, eu não recomendo que você faça dessa forma. Até porque você vê que para parametrizar, você vai parametrizar e ele vai criar da forma mais simples. Então, eu gosto de trabalhar com o manifesto. Então, eu estou mostrando aqui para você como criar, mas não recomendo muito tem um outro comando que esse você vai utilizar bastante principalmente em pipeline que é o comando argocd app sync o que esse cara faz ele sincroniza a sua application. Então se eu pegar aqui. A minha aplicação. Por exemplo. Review de filmes. E botar aqui. Review filmes. O que vai acontecer aqui?

**[05:37]** Ele vai forçar. A sincronização. Da minha aplicação. Ele vai fazer com que a sincronização. Aconteça nesse exato momento. E vai fazer com que a sincronização aconteça nesse exato momento. E aí, para você colocar numa pipeline, para forçar a sincronização, assim que você altera o seu manifesto, cara, é muito legal, é muito eficiente. Pô, Fabrício, mas eu tenho lá o webhook, eu posso configurar o webhook? Pode, mas aqui é uma outra forma de você forçar a sincronização naquele momento Então o AppSync, cara, eu recomendo que você utilize bastante Tem outro comando aqui, que é o Argo CD App Get E aí você coloca aqui o nome, Review Filmes E aí esse comando, o que ele vai fazer? Get e aí você coloca aqui o nome, ó, Review Filmes.

**[06:28]** E aí, esse comando, o que ele vai fazer? Com ele, você verifica o status da sua application. Então, você consegue ver, ó, como está o estado atual da sua application. Você consegue ver, ó, os estados de cada objeto. Você consegue ver, ó, o cinco e por isso o cinco status e por aí vai é como se fosse um describe vai da sua aplicação então aqui o o guete você consegue ver todas essas informações eu posso utilizar aqui também o argos de ep logs e aí você vai ver os logs da sua application eu vou botar aqui, ó, Review Filmes e aí você consegue ver, ó todos os logs, tudo que está acontecendo na sua application, aqui, ó você vê que são bastante informações, certo?

**[07:24]** então você consegue visualizar aqui ok eu tenho também o comando para excluir uma aplicação então por exemplo essa aplicação que eu criei aqui o hotend potatoes eu posso vir aqui ó argocd app delete rotten potatoes e ai ele vai deletar aqui a minha application vem aqui delete se eu vir aqui já não está mais aqui ok

---

← [Instalação](../m06-argocd-cli/dp18-m06-a02-instalacao.md) · [Introdução](../m07-seguranca-e-controle-em-argo-cd/dp18-m07-a01-introducao.md) →
