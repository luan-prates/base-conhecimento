---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Fluxos de Trabalho com Git"
aula: 4
titulo: "GitFlow na Prática"
duracao: "13:32"
status: transcrita
conteudo_id: 883
video_id: "8f74950a-6409-4c98-9bb7-cba9fb52f2fa"
temas: []
---

# GitFlow na Prática

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Fluxos de Trabalho com Git](dp07-m02-fluxos-de-trabalho-com-git.md)

← [GitFlow](../m02-fluxos-de-trabalho-com-git/dp07-m02-a03-gitflow.md) · [GitHub Flow](../m02-fluxos-de-trabalho-com-git/dp07-m02-a05-github-flow.md) →

## Transcrição

**[00:00]** Eu vou criar aqui um novo repositório. Eu não vou trabalhar aqui com o nosso repositório base. Eu vou fazer o seguinte. Eu vou criar aqui mkdir aula git flow. Certo? E aí, ceder aqui aula. E vou criar aqui um novo repositório. Git init. E aí, beleza. Criei aqui o meu repositório vazio vamos lá eu tenho aqui um repositório então vazio deixa eu ver aqui ó tá aqui com a minha branch main certo dessa forma e eu vou fazer aqui o seguinte primeira coisa eu vou criar a minha branch de desenvolvimento vou botar aqui o git checkout menos b e vou criar aqui developer dessa forma aqui git branch-m developer Opa, fiz aqui errado.

**[01:14]** Faz certo que dá certo, né? Developer. Dessa forma. Ah, faz certo que dá certo. Eu nomear. Beleza. Então aqui eu criei agora a minha branch de desenvolvimento, e eu vou trabalhar aqui com uma base de código bem simples, eu vou vir aqui, deixa eu só conferir aqui se eu estou na minha branch, git branch, estou aqui, beleza, deixa eu ver aqui no meu VS Code, está aqui developer, eu vou fazer aqui o seguinte eu vou fazer aqui uma base de código aqui em go é go mod init botar aqui fabrício veronês só pra gente testar aqui a gestão de código e vou colocar aqui é git fabrício veronês, vou botar aqui git flow, vai, vou botar o nome aqui de git flow, beleza.

**[02:11]** E agora eu vou criar aqui a minha base de código, vou criar aqui um main.go, certo? E eu vou criar aqui um projeto rapidinho, vou botar aqui, package main, beleza, vou trabalhar aqui com o import, vou tirar aqui o import que ele já vai fazer direto aqui para mim, aproveitar que o Google me ajuda aqui nisso, vou botar aqui fmt, pronto, ponto printlnn E aqui eu vou fazer a criação do ambiente de desenvolvimento. Então eu vou deixar aqui dessa forma. Beleza? Se eu vir aqui, git run go.

**[02:59]** Aqui o objetivo não é o go. Que git run go? É go run Main.Go. Está aqui, ó, desenvolvimento. O objetivo aqui não é a gente aprender Go, mas é para a gente ter aqui um exemplo e conseguir, para que você verifique aqui e visualize a alteração na prática do GitHub, do Git Flow. Certo?ub então aqui vai ser o meu inicial tá eu vou fazer aqui esse comitê inicial de chad a deixa eu ver aqui adicionar esse cara e aqui o guincho comitê é menos m comitê inicial certo esse cara aqui como é o comit inicial é não tem problema vou colocar em desenvolvimento tal como se fosse um boyle e pait inicial do projeto como se você tivesse iniciando aqui o seu projeto com a base de código mínima então não tem problema fazer esse comit aqui em desenvolvimento inicial mas agora a partir daqui esse cara ele não pode ter um comitê direto certo em desenvolvimento e muito menos aqui em produção um boilerplate inicial comitê inicial aqui do projeto não tem problema mas a partir desse momento é legal que você coloque regras de proteção na branch de desenvolvimento e também na main.

**[04:27]** A gente vai ver como fazer isso mais na frente, mas é bom você fazer isso aqui, certo? Bom, feito isso, o que eu vou fazer aqui? Deixa eu dar um clear. A gente vai criar uma nova feature. Vou criar uma nova feature aqui na minha base de código. Então, eu vou fazer o seguinte, eu vou executar aqui o git checkout de novo, lembrando que eu estou aqui na minha branch developer, vou criar aqui uma nova branch, então, git checkout, menos b, e aí começa a padronização do git flow. nos b e aí começa a padronização do git flow eu vou utilizar aqui a minha branch que eu vou nomear primeiro aqui de feature e eu vou colocar aqui uma barra para colocar o nome dessa minha feature e aí eu vou botar aqui feature xpto certo certo? botar aqui, executo e olha lá, eu criei agora a minha branch de feature eu peguei daqui e vim pra cá, de develop eu vim pra cá, certo?

**[05:34]** agora, eu vou fazer o seguinte eu daqui da minha branch de feature eu vou começar a codificar essa minha nova feature e aí eu vou fazer o seguinte eu vou pegar aqui e vou criar uma nova linha, vou começar a codificar essa minha nova feature e aí eu vou fazer o seguinte eu vou pegar aqui e vou criar uma nova linha vou botar aqui feature xpto xpto tá aqui ó feature xpto e aí agora eu vou fazer aqui o git add certo e aqui o git commit. Botando aqui a mensagem linha nova no código, certo? E aí executo. Adicionei aqui a linha e agora eu fiz aqui um commit. Eu tenho um commit mais aqui, ó. Eu botei daqui, eu vim pra cá. Eu criei esse novo commit. Se eu vir aqui, ó, eu botei daqui, eu vim pra cá, eu criei esse novo commit.

**[06:26]** Se eu vir aqui ó, git logs, git log, aqui ó, eu tô daqui de developer, eu fiz aqui a minha feature xpto. Agora, o que que eu vou fazer? Eu vou criar uma branch de release, certo? Vou criar aqui a minha branch de release. E aí, eu vou vir aqui, deixa eu voltar aqui o meu código, certo? Deixa eu pegar aqui, cadê? Cadê, cadê? Ah, o terminal está aqui. Eu vou vir aqui e vou executar git checkout, na verdade, eu vou vir aqui e vou executar git checkout na verdade eu vou vir aqui para develop né vou pegar aqui opa vou pegar na verdade. E vou vir aqui em Git.

**[07:26]** Branch. Ou melhor, Git. Checkout. Develop. E vou fazer aqui o checkout. Vou voltar aqui para a minha branch develop. Se eu vir aqui em Git. Branch. Tá lá. Voltei aqui em develop. Mas, o que eu vou fazer? Eu vou pegar aqui nessa minha nova feature e vou fazer o merge com developer certo eu vou fazer aqui o meu merge então agora eu vou executar o git merge pegando aqui essa minha branch feature executo tá lá ó fiz aqui a minha o meu merge aqui com a feature xpto então aqui eu vim daqui e voltei aqui E aí eu criei aqui o meu ambiente de homologação, né?

**[08:39]** O meu ambiente de homolog. Faço aqui todo o desenvolvimento, ou melhor, faço todo aqui o teste dessa minha branch e aí o que eu vou fazer? Vou executar aqui o git checkout main, certo? Deixa eu ver aqui o que aconteceu. O que aconteceu? Git, checkout, vou botar aqui o "-b", main. Aqui, já sumiu, já voltou aqui para a minha branch main. E agora, o que eu vou fazer aqui eu vou executar um git checkout o melhor git merge com a minha release agora que vou botar git log se eu olhar aqui ó eu tenho main release e a feature todos eles aqui com a mesma base eu acabei não deletando aqui as branch mas eu poderia deletar as branch também então agora se eu olhar aqui em main ó eu tenho aqui o ambiente de desenvolvimento Com a minha feature Ou melhor, com a minha feature aqui XPTO Está aqui desenvolvimento, mas agora eu estou em produção Certo?

**[10:11]** E aí, putz, cara, deu um bug Eu quero corrigir aqui o meu bug Não tem problema Eu venho aqui, git checkout-b E aí eu coloco aqui. Hotfix. E eu boto aqui. Correção XPTO. Certo? Executo aqui. Ele vai voltar aqui para a branch. Está vendo? Aqui. Correção XPTO. E aí eu vou criar uma nova linha. Vamos pegar aqui. E eu vou botar aqui. Hotfix. hotfix xpto beleza e aí que eu vou fazer git add git commit menos m e aí vamos botar aqui, correção da gambiarra não coloquem isso por favor, tá galera?

**[11:15]** não coloque isso nos comentários de produção não, pelo amor de Deus né? não vai botar um negócio desse mas aqui, correção da gambiarra né se eu vir aqui agora git checkout menos b main vou aqui para produção beleza né eu ó já tô na minha a não foi também a grande mente nem de it check out a nem a que isso mudou para a grande mente aqui e agora vou fazer o médico it mede a deu hotfix correção xpto a lá fiz o merge beleza então aqui em main beleza se eu vir aqui go run main.go tá lá, desenvolvimento, features, XPTO, hotfix, XPTO. Ok, agora, se eu vir aqui, ó, e executar um git checkout na minha branch de desenvolvimento, né?

**[12:33]** Se eu voltar aqui, ah lá, eu não tenho o hotfix. Se eu executar aqui o go run main.go, eita, ó, desenvolvimento fit xpto e eu não tenho aqui o meu o meu fit a minha hotfix aqui de correção então eu tenho que voltar aqui e fazer o merge executando o git merge a fit ou Feature Feature não Hotfix Correção XPTO Tem que fazer um merge aqui para develop também Se não, acontece o que? Esse cara vai estar desatualizado aqui Certo? Então é importante Ter aqui essa alteração também O Hotfix vai para main E também vai para develop, certo?

**[13:27]** É assim que funciona o fluxo do Gitflow.

---

← [GitFlow](../m02-fluxos-de-trabalho-com-git/dp07-m02-a03-gitflow.md) · [GitHub Flow](../m02-fluxos-de-trabalho-com-git/dp07-m02-a05-github-flow.md) →
