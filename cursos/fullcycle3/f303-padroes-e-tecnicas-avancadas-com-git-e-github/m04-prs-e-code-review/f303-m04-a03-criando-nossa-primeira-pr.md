---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Padrões e técnicas avançadas com Git e Github"
modulo: "PRs e Code Review"
aula: 3
titulo: "Criando nossa primeira PR"
duracao: "09:42"
status: transcrita
conteudo_id: 6764
video_id: "1ca5ca9f-d015-4042-a53a-10754a377500"
temas: []
---

# Criando nossa primeira PR

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Padrões e técnicas avançadas com Git e Github](../f303-padroes-e-tecnicas-avancadas-com-git-e-github.md) › [PRs e Code Review](f303-m04-prs-e-code-review.md)

← [Sobre proteção de branches e organizações](../m04-prs-e-code-review/f303-m04-a02-sobre-protecao-de-branches-e-organizacoes.md) · [Criando template para PRs](../m04-prs-e-code-review/f303-m04-a04-criando-template-para-prs.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora que nós já protegemos o nosso branch, nós vamos começar a trabalhar com o conceito aqui de pull request. Talvez você já saiba como que funciona todo o processo de pull request, mas eu quero revisar isso porque a gente vai utilizar pull request para trabalhar também com o code review, legal? Então vamos falar rapidamente aqui de pull request, somente para você entender a ideia. A ideia de uma pull request basicamente é ao invés de eu fazer um push diretamente num branch principal ali, é a gente solicitar para o administrador ou para os revisores ou para alguém verificar como está o nosso código e se tiver tudo ok ali dentro de um padrão, o que a gente vai fazer? Simplesmente nós vamos aprovar e daí essa pull request vai ser realizada, vai dar um merge para o nosso branch principal. Então vamos fazer aqui um exemplo de pull request e a gente vai avançando porque tem alguns casos aqui que eu quero te mostrar, legal? Então vamos lá. Seguinte pessoal, eu vou chegar agora aqui no meu código, eu vou criar um novo branch chamado aqui git checkout-b feature e vou chamar aqui de contact aqui pra mim, beleza? Agora eu vou criar aqui um arquivo de contact.html

**[01:43]** eu vou colocar aqui contact, vou salvar, vou dar um git add ponto, git commit-m add contact, ele aqui está pedindo eu assinar por algum motivo, porque eu reiniciei meu agente, beleza? E agora eu vou dar um git push origin-feature-contact Legal? Então estou subindo isso aqui lá no meu GitHub, maravilha. E agora o que que nós vamos fazer? Se eu chegar agora aqui, olha só que interessante, ele falou que a gente subiu um novo branch, é chamado feature-contact e que eu tenho uma opção de comparar esse branch com outros branches aqui e realizar até mesmo um pull request. Então eu posso ou ir aqui em pull request e criar uma nova pull request, ou eu posso usar esse atalhozinho que ele criou.

**[02:47]** Vamos aqui nesse nosso atalho, então vou dar um clique aqui pra gente e olha só o que ele está falando, olha, do jeito que está aqui essa parada, o que acontece? Você pode solicitar uma pull request para ir para o branch develop, se nós não tivéssemos mudado o branch develop como padrão, pro padrão ia estar aqui o branch main, tá? Mas como nós mudamos o branch padrão para develop, ele vai pedir aqui para o nosso develop. Agora uma coisa que você vai perceber é que todas as vezes que a gente criar uma pull request, a gente tem que detalhar e falar essa pull request, porque que ela está e os detalhes e falar um monte de coisa aqui em relação à parte de pull request, tá? Eu vou colocar aqui, detalhamento da PR.

**[03:44]** Legal? No momento, aqui, eu só coloquei isso aqui como exemplo e etc aqui pra mim. Então agora eu vou dar um create pull request. Maravilha! A partir de agora eu tenho a minha pull request número um, legal? Assinado, aqui tudo bonitinho, eu consigo verificar que foi o Wesley realmente que colocou e agora o que eu posso fazer? Qualquer pessoa que bater o olho nessa pull request, essa pessoa ela vai poder dar um check out, ou até mesmo ela pode chegar aqui no meu commit e ver quais são os commits baseados nessa pull request ou ver aqui quais são os arquivos que foram modificados.

**[04:34]** Vamos imaginar que alguém chegou e falou o seguinte, olha, eu quero colocar uma observação aqui que não ficou muito legal. Então eu posso falar o seguinte, vamos mudar para super contact. O que acha? Legal? Eu posso fazer um comentário aqui ou simplesmente eu posso adicionar um comentário ou posso começar uma revisão. Eu não quero falar sobre revisão ainda, tá? Então vou adicionar um simples comentário aqui e agora o que vai acontecer? Essa linha aqui especificamente ela vai estar aberta para a conversação e as pessoas vão poder aqui simplesmente brincar com tudo o que está acontecendo, legal?

**[05:27]** Às vezes também nós aqui temos muitos commits realizados nesse pull request. Às vezes um pull request tem mais de um commit, então nesse nosso caso aqui a gente pode aqui verificar os commits e etc. E uma coisa super interessante é ver que a gente já marcou esse arquivo como built, então se tiver outros arquivos aqui a gente consegue separar pra gente ter um controle do que a gente já viu. Isso aqui eu estou falando inclusive em relação à pessoa que, por exemplo, vai tomar a decisão entre aprovar essa pull request ou não.

**[06:12]** Então isso aqui são recursos que o GitHub tem, obviamente que outras ferramentas como GitLab e o Bitbucket tem coisas similares, mas o nosso grande ponto aqui é que nós temos todos esses detalhes, ou eu vou aqui pra Conversation, aqui na nossa pull request, vejo tudo isso. E você vai perceber que um comentário foi adicionado nessa linha 1 e está aqui explicitado a conversação que eu iniciei, várias pessoas podem comentar aqui antes de a gente aprovar essa pull request. De qualquer forma você vai perceber que nesse caso eu posso dar um merge nessa minha pull request, porque não tem nada impedindo, não tem nenhum conflito. E quando acontece dessa forma, simplesmente eu posso realizar esse tipo de processo aqui de merge pra gente.

**[07:12]** Outro ponto importantíssimo aqui sobre pull request, sem falar nessa parte de reviewers, a gente não vai falar ainda sobre review, a gente pode atribuir essa pull request para mais pessoas. Então o Luiz, por exemplo, ele está na minha organização, então eu posso selecionar ele aqui e falar ó Luiz, dá uma olhada nessa minha pull request, essa pull request vai estar atribuída pra ele. Eu posso até adicionar até 10 pessoas aqui para uma pull request. Nesse meu caso agora, que está tudo ok, o que eu vou fazer, eu vou dar um merge nessa minha pull request, ele vai falar, ele vai gerar um commit, falando que ele está dando um merge nessa pull request, com o meu branch develop. Então vou dar um confirm merge, ele vai dar aqui que foi mergeado, ok? E ele já vai sugerir que nós deletemos aqui o nosso branch chamado feature-contact, uma vez que esse branch já está mergeado aqui no nosso develop. Eu vou clicar aqui que eu quero deletar realmente, então vou deletar. Maravilha, aqui pra mim está deletado esse meu branch.

**[08:32]** Obviamente que eu vou ter que chegar aqui na minha máquina, vou dar aqui um git checkout develop, git pull origin develop, e você vai ver agora aqui que ele pegou essa minha alteração do meu contato, e agora eu posso dar um git branch-de-feature-contact para remover o meu branch-contact. E então nós realizamos a nossa primeira pull request e demos ali um merge na nossa pull request também. Maravilha? Então no próximo vídeo a gente vai falar como que a gente pode facilitar o processo da criação de pull request, trabalhando com templates para já ter tudo bonitinho como que a gente vai trabalhar. Maravilha?

**[09:31]** É isso aí, um grande abraço e vamos nessa!

---

← [Sobre proteção de branches e organizações](../m04-prs-e-code-review/f303-m04-a02-sobre-protecao-de-branches-e-organizacoes.md) · [Criando template para PRs](../m04-prs-e-code-review/f303-m04-a04-criando-template-para-prs.md) →
