---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Padrões e técnicas avançadas com Git e Github"
modulo: "PRs e Code Review"
aula: 7
titulo: "Trabalhando com CODEOWNERS"
duracao: "09:26"
status: transcrita
conteudo_id: 6768
video_id: "02790960-b134-4b5d-a5df-848edb8898c8"
temas: []
---

# Trabalhando com CODEOWNERS

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Padrões e técnicas avançadas com Git e Github](../f303-padroes-e-tecnicas-avancadas-com-git-e-github.md) › [PRs e Code Review](f303-m04-prs-e-code-review.md)

← [Protegendo branch para Code Review](../m04-prs-e-code-review/f303-m04-a06-protegendo-branch-para-code-review.md) · [Extensão do Github para o VSCode](../m04-prs-e-code-review/f303-m04-a08-extensao-do-github-para-o-vscode.md) →

## Transcrição

**[00:00]** Um recurso que é extremamente útil quando você está trabalhando com processos de Code Review é em relação a um camarada chamado de Code Owners, tá? O que esse cara faz no final das contas? Vamos pensar o seguinte galera, vamos imaginar que eu tenho um algoritmo que eu Wesley desenvolvi e ele é mega complexo e daí de repente o que acontece? Eu tenho um monte de gente do meu time tudo mais, mas o Luiz fala, ah eu vou dar uma refatorada no algoritmo que o Wesley fez e o Luiz vai lá e mexe no algoritmo. Quem estava bem por dentro desse código? Wesley. Então não seria legal que o Wesley pelo menos ele fosse um dos revisores daquele pull request? Porque ele está mais familiarizado com aquilo? Da mesma forma o Luiz está mexendo mais em arquivos javascript, aí o Wesley mexe, começa a mexer em arquivos javascript que normalmente o Luiz mexia, porque o Luiz é o cara do javascript. Seria legal o Luiz automaticamente ser atribuído para fazer a review dos códigos javascript. Então por caso disso nós temos um recurso chamado de Code Owners. Code Owners é mais ou menos de dono do código, você pode explicitar quem é dono de certos tipos de código, você pode ser dono de um diretório, de uma extensão de arquivos ou até mesmo de um arquivo. Então quando você faz isso, automaticamente você como dono, você pode ser responsável por fazer aquela revisão automaticamente. Eu quero mostrar

**[01:40]** isso pra você porque isso é extremamente importante, é muito bom para ser utilizado no dia a dia entre equipes. Se eu não me engano a sua organização tem que ter um plano pago aí no GitHub, mas vale cada centavo e provavelmente você já deve ter um plano pago aí ou qualquer coisa desse tipo. Se o projeto for público, você não precisa pagar para a parte de Code Owners. Então vamos lá mexer nessa parada. A gente criou aquele pull request aquela hora, eu vou tentar reaproveitar aquele branch pra gente criar um arquivo aqui pra gente. Então o que acontece? Dentro do meu arquivo .github, eu vou criar um novo arquivo e esse arquivo eu vou chamar de Code Owners, tá vendo? Eu vou ver se eu consigo aumentar o zoom aqui pra ficar melhor pra você. E no Code Owners, a gente pode ter alguns pontos na hora que a gente for escrever. Eu posso fazer o seguinte, eu posso colocar asterisco.js e eu coloco assim, arroba argentina luis, legal?

**[02:52]** Eu posso colocar .github barra, eu posso colocar que vai ser para o Wesley Williams, legal? Eu posso colocar asterisco.go, vai ser para o arroba Wesley Williams, legal? Então a gente consegue deixar esses caras aqui responsáveis por determinados códigos. Então todas as vezes que esses códigos forem criados, automaticamente esses caras aqui se tornam donos. Uma outra coisa interessante é que eu consigo fazer assim, arroba grupo x, arroba grupo y, porque muitas vezes a gente trabalha com times e esses times aí são separados nos grupos. No github a gente trabalha com os times então a gente coloca ali o nome do time. Então a gente consegue trabalhar dessa forma aqui também. Então assim fica muito mais fácil de você ter um pouco mais de tranquilidade na hora de você trabalhar. Então eu vou criar esse exemplo aqui pra mim. Eu vou fazer o seguinte, eu vou colocar aqui Wesley Williams 2 é asterisco.go, a pasta .github é Wesley Williams e no js é o argentina luis, legal? Então agora eu vou criar esse arquivo aqui, vou criar um new branch aqui pra gente, vou criar uma pull request já nesse cara. Tá precisando pelo menos de uma revisão, porque a gente selecionou aquela

**[04:40]** parada, então eu vou botar pelo menos um revisor aqui o Wesley Williams 2 pra revisar. Vou abaixar aqui meu browser, vou cair em pull request, porque eu estou com Wesley Williams 2, create code owners, eu vou adicionar minha review aqui e vou aprovar esse camarada, legal? E agora uma vez que esse cara está aprovado, pode ver que o Wesley Williams 2 já aprovou, se eu tivesse mais caras ia mostrar todos os caras aqui, eu vou atualizar e vou dar um merge nesse cara aqui, no code owners. Agora vem a brincadeira legal, agora que a gente fez isso aqui, deixa eu até deletar esse branch, agora vem a brincadeira legal, porque eu vou adicionar um novo arquivo chamado teste.js e eu vou colocar alerte Oi, legal? E vou criar aqui pra mim, vou fazer a criação do pull request, mas antes de eu fazer esse processo de pull request, eu vou fazer uma configuração aqui pra mim, eu vou chegar aqui em settings, no meu repositório, vou chegar aqui nos meus branches, vou aqui no meu branch develop e aqui eu vou marcar

**[06:22]** aqui, require review from code owners, ou seja, é importante que um code owner seja o revisor do arquivo aqui pra gente, legal? Então o que eu vou fazer? Vou salvar essa modificação. Então vamos lá, a gente criou um arquivo .js, que em tese é do Luiz, eu vou aqui criar o meu pull request, o pull request está criado, mas o mais legal de tudo agora galera, é o seguinte, olha só que maneiro, o Luiz automaticamente foi atribuído como o dono desse arquivo e ele está como um revisor automático, poderia ter sido selecionado Wesley Williams 2, mas foi solicitado aqui pro Luiz, e uma coisa interessante é que aqui no Luiz, está vendo que tem um escudinho aqui, esse escudinho quer dizer que o Luiz é um code owner, ou seja, o Luiz é dono desse arquivo de certa forma, então por isso que ele é um revisor, legal?

**[07:32]** Agora vamos fazer diferente, eu vou chegar agora aqui, eu vou adicionar um novo arquivo, eu vou chamar esse arquivo de teste.go, eu vou colocar package main funk main aqui pra mim, legal? E agora eu vou criar esse cara aqui, vou criar uma pull request, e olha só quem caiu pra revisar, o Wesley Williams 2, porque o Wesley Williams 2, o que ele é? Ele é um code owner, ele é dono dos arquivos asterisco.go, então automaticamente esse cara ele vira revisor desse arquivo, mostra aqui que ele é um code owner, então isso aqui galera, é algo assim fantástico, vai te ajudar muito, porque quando você tem muita gente no seu time, você não adianta ter apenas revisão, o seu código ele tem que ser revisado pelas pessoas certas, as pessoas que tem a ver com aqueles tipos de arquivo, não adianta você pegar um cara de gol e pedir pra ele revisar um código react, se ele não tem experiência com react, então nesse caso a parte aqui de code owners, ele vai indicar quem vai ser o melhor revisor aí pelas situações, beleza? Então era isso que eu queria te passar nesse momento, e agora eu quero mostrar pra você uma parada muito louca, que é um plugin do Visual Studio Code, que vai te

**[09:14]** ajudar nos processos aí de code review, beleza? Então vamos lá!

---

← [Protegendo branch para Code Review](../m04-prs-e-code-review/f303-m04-a06-protegendo-branch-para-code-review.md) · [Extensão do Github para o VSCode](../m04-prs-e-code-review/f303-m04-a08-extensao-do-github-para-o-vscode.md) →
