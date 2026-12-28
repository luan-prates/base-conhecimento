---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Padrões e técnicas avançadas com Git e Github"
modulo: "PRs e Code Review"
aula: 6
titulo: "Protegendo branch para Code Review"
duracao: "06:40"
status: transcrita
conteudo_id: 6767
video_id: "5c488b0e-ffca-4982-a56c-bb6ebe5551bc"
temas: []
---

# Protegendo branch para Code Review

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Padrões e técnicas avançadas com Git e Github](../f303-padroes-e-tecnicas-avancadas-com-git-e-github.md) › [PRs e Code Review](f303-m04-prs-e-code-review.md)

← [Iniciando com Code Review](../m04-prs-e-code-review/f303-m04-a05-iniciando-com-code-review.md) · [Trabalhando com CODEOWNERS](../m04-prs-e-code-review/f303-m04-a07-trabalhando-com-codeowners.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai falar um pouco mais de proteção em relação aos nossos branches quando a gente está trabalhando com pull requests, ok? Então vamos fazer o seguinte agora. Eu vou criar um novo branch aqui somente para a gente brincar, então vou dar um git checkout menos B, a feature feature-hypercontact, legal? Não vou nem criar um commit em cima dele, vou dar um git push feature-hypercontact, git push a origin Maravilha! Então estou aqui e eu tenho um novo branch criado aqui pra mim, legal?

**[00:55]** Mas o que acontece pessoal, quando eu vou trabalhar aqui com uma pull request eu estou trabalhando com pull request, estou indo naquele Wesley 2 aqui somente pra você saber, eu vou chegar agora aqui, vou fazer aquela minha alteração, vou dar um editar aqui e eu vou mudar isso aqui pra hypercontact somente pra gente tá como exemplo, vou criar minhas changes, legal? E agora o que que eu vou fazer? Eu vou chegar aqui, vou criar minha pull request, vai mandar a minha pull request para o develop, vou criar uma pull request, pull request está aqui, tá? E de cara que por padrão eu já não posso dar um merge nessa pull request porque eu não estou como usuário autorizado, legal? Mas o que acontece aqui galera, existem outros casos que outros usuários inclusive têm mais permissões e conseguem fazer isso, mas olha só que maneiro, se eu chegar aqui em settings, eu consigo chegar aqui na parte de branches e você vai perceber, vamos editar aqui no develop, que agora eu vou obrigar, tá? Que eu tenha review, code review pra toda pull request antes de eu

**[02:36]** poder dar um merge, legal? Então o que eu vou fazer? Eu vou dar um require aqui pra mim e aqui eu vou escolher quantas pessoas eu preciso que revisem o meu código pra eu poder trabalhar, legal? Então isso aqui é um ponto assim extremamente importante para trabalhar, então vou colocar aqui, eu vou escolher quantas pessoas eu quero, eu vou colocar apenas uma aqui pra mim, eu poderia colocar duas porque tem três usuários, né? O Luiz, eu e o eu fake, né? Pra gente conseguir trabalhar, então isso aí é um ponto super importante pra gente trabalhar. Aqui a gente tem outras opções que eu quero, vamos dizer, eu posso dar um dismiss na minha pull request, tá? Quando novos commits são colocados, ou seja, porque a minha pull request é atualizada a todo momento, mas de qualquer forma, isso aqui que a gente tem que se preocupar nesse ponto aqui pra gente trabalhar, legal? Então vamos lá galera, vamos entender como isso aqui funciona, depois, mais tarde, em algum momento, a gente vai falar sobre esse segundo cara aqui no status check, legal? Mas eu estou exigindo aqui esse cara aqui, então eu vou dar um save changes aqui pra mim, e se eu for aqui na minha pull request agora aqui, olha só a mensagem que apareceu aqui pra mim, tá? Deixa eu até subir isso

**[04:25]** aqui, pelo menos eu preciso de uma aprovação, pelo menos um review, pra eu conseguir dar um merge nessa pull request. Se eu não tiver essa review, o que vai acontecer simplesmente, eu não vou conseguir dar um merge, tá? Então aqui, primeiramente, o meu usuário não consegue dar merge por padrão, porque eu proibir o usuário comum aqui da merge, eu vou centralizar somente num administrador ou qualquer coisa desse tipo. E aqui, eu posso falar o seguinte, eu preciso que tenha pelo menos uma revisão aqui pra eu poder trabalhar. Agora um ponto importante aqui pra gente se ligar é, deixa o Wesley fazer essa review, então vou chegar agora aqui, vou dar um atualizar, tá? Aqui tá um outro cara, eu vou solicitar pro Wesley, você vai ver que tem esses dois bloqueios, eu vou falar, Wesley faz a review pra mim, estou solicitando, tá? Se o Wesley colocar aqui, estava sugerido, mas agora já aparece aqui, Wesley Williams 2 pediu pra você fazer a revisão, vou adicionar minha revisão, eu vou falar que está aprovado. Quando eu aprovar aqui, o que vai acontecer? Ele já libera aquela parte e agora eu já posso dar um merge no meu pull request, porque já tem pelo menos uma nova

**[06:10]** revisão. Então isso aqui é uma das coisas mais importantes que nós temos para garantir que um pull request só vai ser mergeado depois de algumas revisões, fechou? E depois desse vídeo aqui, a gente vai ver como que a gente trabalha com um camarada chamado de Codeowners, legal? Então, vamos que vamos!

---

← [Iniciando com Code Review](../m04-prs-e-code-review/f303-m04-a05-iniciando-com-code-review.md) · [Trabalhando com CODEOWNERS](../m04-prs-e-code-review/f303-m04-a07-trabalhando-com-codeowners.md) →
