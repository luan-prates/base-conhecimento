---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Integração contínua"
modulo: "Iniciando com CI"
aula: 5
titulo: "Trabalhando com Strategy Matrix"
duracao: "10:46"
status: transcrita
conteudo_id: 6784
video_id: "a0480c54-a361-4508-be6d-dc00a0a1e42c"
temas: []
---

# Trabalhando com Strategy Matrix

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Integração contínua](../f304-integracao-continua.md) › [Iniciando com CI](f304-m03-iniciando-com-ci.md)

← [Ativando status check](../m03-iniciando-com-ci/f304-m03-a04-ativando-status-check.md) · [Criando Dockerfile](../m04-ci-com-docker/f304-m04-a01-criando-dockerfile.md) →

## Transcrição

**[00:00]** Uma das coisas que realmente vale muito a pena a gente levar em conta quando nós estamos trabalhando aí com integração contínua, é o processo de conseguir testar em diversos ambientes ou mesmo com diversas versões do mesmo ambiente ou da mesma linguagem. E o GitHub Actions ele provê essa facilitação, ele facilita esse processo, nós conseguimos criar ali basicamente uma estratégia e baseado nessa estratégia você cria uma matriz ali basicamente falando em quais versões você quer testar. Como que isso funciona? Eu vou dar um exemplo bem simples, baseado nessa action que nós estamos utilizando para Golang. Olha só que interessante, eu tô falando aqui que esse cara vai rodar no Ubuntu 16.4, mas aqui eu tenho uma strategy e aqui eu coloco uma matrix.

**[01:01]** Olha só que maneiro, então eu vou fazer o seguinte, aqui run on, aqui eu vou colocar dessa forma, e aqui eu vou colocar uma strategy. Nessa strategy eu vou falar o seguinte, que ela vai rodar no formato de matriz, então vou colocar matrix, e aqui dentro eu vou colocar basicamente um array e também com o nome, com o nome de uma key que eu queira trabalhar. Então nesse caso ele está usando aqui Go, porque a gente está trabalhando com a linguagem Go, poderia ser o nome daqui que nós quiséssemos. E aqui eu vou colocar basicamente quais as versões que eu quero que ele teste, eu quero que ele teste esse meu programa na versão 1.14 e na versão 1.15.

**[01:49]** Então está feita aqui, e agora o que pode acontecer? Na hora que eu chego aqui no Go version, eu simplesmente posso mudar isso para um formato de matrix, aqui, e eu passo essa chave. Então o que vai acontecer? Ele sabe que ele vai ter que rodar duas vezes esse processo, sendo que na hora que ele for rodar esse processo, ele vai utilizar essa key aqui, com esses dois valores, e esses dois valores serão os valores que vão fazer a mudança em algum aspecto no ambiente que a gente vai trabalhar. Nesse nosso caso, na primeira vez que ele vai rodar, ele vai rodar com a versão 1.14, ele vai voltar de novo e vai rodar aqui com a versão 15.

**[02:40]** Isso dá pra fazer com a versão do Ubuntu, dá pra fazer com o que você quiser basicamente, porque o que depende mesmo é do que você está querendo testar e de como você está querendo testar. Você consegue colocar o valor que você quiser. Vamos fazer um teste? Vamos! Então vou chegar nesse cara aqui, obviamente eu vou ter que criar um git checkout-b barra-feature barra-github-matrix, por exemplo. Ok? Vou adicionar esse cara, git-add. E aqui eu vou, por exemplo, nesse meu caso, deixa eu cancelar esse cara aqui, nesse meu caso aqui, eu vou colocar que é CI, que é Continuous Integration, e eu vou colocar aqui, add different versions to test with Golang.

**[03:47]** Maravilha! E agora, se ele fez isso, eu vou dar um push aqui pra mim. Legal! Would you like to publish this branch? Yes! E agora ele vai subir esse novo branch aqui pra gente. Cadê? Aqui! Ele já identificou que eu posso criar uma pull request, vou dar um compare, ele vai criar aqui a minha pull request, minhas descrições não funcionaram, vou dar um criar aqui pra mim, e agora ele vai rodar aqui, os nossos status checks. Então a gente sabe que ele está rodando as nossas actions. Se eu for aqui, agora, para as minhas actions, eu vou ver esse cara rodando. Opa! E não funcionou por algum motivo, hein?

**[04:35]** O que eu fiz de errado? Ele nem começou a rodar porque eu fiz alguma besteira, e uma besteira enorme, né? Porque ele nem conseguiu rodar o meu check application. O que eu fiz de errado? Vamos lá, Mr. Wesley! Jobs go, pull strategy, matrix go, deixa eu só dar uma olhada. Oh my gosh! Matrix.go. Ele conseguiu colocar o erro pra mim aqui, porque que ele falhou? Ele falou que a linha 6 estava unexpected.

**[05:22]** Ele não estava permitindo o strategy aqui, será que é aqui dentro? Ah! Uma coisa que é importante, tá? Ele falhou aqui, não falhou? Como ele sabe que esse meu cara falhou? Deixa eu até dar um atualizar aqui. Eu não consigo dar um merge no meu pull request. Então isso aqui é importante você sempre ver. Não dá pra dar merge se tem erro que não está passando. Foi até bom a gente lembrar. Deixa eu colocar, mas não dá pra ser on. É dentro do strategy mesmo, meu amigo. Deixa eu voltar aqui. On push, pull request, strategy.

**[06:14]** GitHub actions, strategy, matrix. Docs, page release, deixa eu colocar aqui, strategy. Aqui, strategy, ele está dentro da mesma identicação de steps. Ah! My gosh! Claro que não ia funcionar, né, doutor? Esse cara aqui tem que estar aqui dentro. I'm so sorry, galera. Prontinho, né? O strategy tem que estar aqui. Claro! Então vamos lá.

**[07:01]** Vou dar um git add ponto aqui pra mim. Vou colocar aqui ainda no CI. None. A short description. Fixed strategy matrix for GitHub actions. Beleza. Agora vou dar um git push. Deixa eu até dar um git push por aqui mesmo. Git push. E vamos ver esse cara aqui, ver se ele começa a rodar de novo. Começou a rodar de novo.

**[07:49]** Deixa eu clicar em actions aqui. Está rodando. Vamos ver se esse cara vai rolar. Está com dois jobs, porque eu acho que ele é... Ah! São dois jobs. Por que são dois jobs, galera? Um job na versão 1.14 e o outro job na versão 1.15. Eu já ia esquecendo de contar esse detalhe. O que acontece aqui pra gente? Como ele está dentro de uma matriz, ele vai testar os mesmos steps, mas com dois ambientes diferentes. Por isso que ele trabalhou dessa forma. E agora que está assim, provavelmente quando eu atualizar esse camaradinha e ele perceber que dá tudo certo... Ah! Ele não terminou todos ainda, porque ele não passou daquele e daquela hora.

**[08:41]** Deixa eu ver se tem alguma action pendente. Ah! Porque esse aqui não estava indo, inclusive. Posso até dar um rerun, all jobs, mas esse cara aqui é o que vai dar aquele pau. Lembra? Então por isso que ele sempre fica marcado. Um ponto importante que você tem que se ligar, é que quando você for em actions, você vai ter acesso a diversos workflows. E quando você clica no workflow, você vai ver todas as tarefas que acabaram rodando nesse workflow e você tem o histórico absolutamente de tudo. Então qualquer coisa que você fizer sempre, mas sempre mesmo, vai estar documentada. Legal? Aqui mostra passando, aqui mostra o histórico de tudo que pode ter dado errado durante aquele processo.

**[09:30]** Legal? Aqui como ele estava dependente... Cadê o nosso camarada aqui na nossa pull request? Deixa eu voltar. Como essa nossa pull request por algum motivo aqui tinha enterrado, o que é isso? Ele começou a falar que todos os testes tinham que rodar e aquele teste lá que a gente fez, aquela mudança não foi alterada, ele fica aqui travando todo o nosso processo, falando que esse processinho aqui, ele não foi completado. E na realidade ele não foi completado porque a gente mudou completamente o processo disso aí. Eu vou dar um... Eu posso chegar depois e forçar aqui porque eu sou admin, ou botar e ajustar aquele cara com aquele mesmo branch, para ele fazer aquela modificação.

**[10:15]** Legal? O que mais que eu queria passar sobre esse aspecto? Vamos lá? Não, eu acho que é isso. A gente segue no próximo vídeo porque eu também quero fazer algumas considerações antes de nós irmos para um outro ponto aqui na parte de integração contínua. Então, bora lá! Legendas pela comunidade Amara.org

---

← [Ativando status check](../m03-iniciando-com-ci/f304-m03-a04-ativando-status-check.md) · [Criando Dockerfile](../m04-ci-com-docker/f304-m04-a01-criando-dockerfile.md) →
