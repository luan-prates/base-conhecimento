---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Padrões e técnicas avançadas com Git e Github"
modulo: "SemVer e Conventional Commits"
aula: 3
titulo: "Conventional no VSCode"
duracao: "06:41"
status: transcrita
conteudo_id: 6772
video_id: "2cb31ad4-17f7-4126-9ba8-1db88547e176"
temas: []
---

# Conventional no VSCode

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Padrões e técnicas avançadas com Git e Github](../f303-padroes-e-tecnicas-avancadas-com-git-e-github.md) › [SemVer e Conventional Commits](f303-m05-semver-e-conventional-commits.md)

← [Conventional commits](../m05-semver-e-conventional-commits/f303-m05-a02-conventional-commits.md) · [Trabalhando com commitlint](../m05-semver-e-conventional-commits/f303-m05-a04-trabalhando-com-commitlint.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai chegar com aquela dica que vai te ajudar muito em todo esse processo de Conventional Commits. E a sacada está numa extensão chamada Conventional Commits. Então se você for aqui em Extensions e digitar aqui Conventional Commits, é essa extensão aqui que você instala essa bichinha. O que vai acontecer nessa extensão basicamente? Você vai programar normalmente, vou colocar aqui full cycle, exclamação. Eu criei um branch aqui qualquer CC, não faz sentido nenhum. Você vem aqui, vai adicionar para Stage no seu controle de versão, mas ao invés de você dar um commit normal aqui, você vai clicar nesse cara aqui, Conventional Commits. E agora a brincadeira começa. Olha só que maneiro galera.

**[00:55]** Primeiramente você vai perceber que ele vai mostrar todos os tipos que são suportados aí por padrão no Conventional Commits. Então a gente tem FIT, que é de Features, ele explica cada um deles se você tiver na dúvida. FIX, que é bug fix. DOCS, caso você esteja mexendo em documentação. STYLE, REFACTOR, PERFORMANCE IMPROVEMENT, TESTES, BUILDS, a parte de CI qualquer coisa, e SEARCH é basicamente qualquer coisa que você esteja fazendo que não mexa com testes ou nos arquivos fontes, é um cara meio coringa. E o REVERT aqui. Vamos imaginar que nesse nosso caso aqui a gente esteja fazendo uma nova feature, por exemplo. E aqui eu posso escolher inclusive um novo escopo. O que é o bendito do escopo no final das contas? O escopo é basicamente em qual momento que você está trabalhando naquela aplicação, em qual escopo que você está inserido. Isso aí basicamente é focado na área de administração ou qualquer coisa. Então vou colocar no escopo admin, por exemplo. Vou dar um ENTER aqui. E aqui é muito legal, a gente tem algo que a gente chama de Gitmoji. Esse Gitmoji, o que ele faz aqui? Ele adiciona emojis basicamente nos seus commits, e quando você acessa lá no GitHub você consegue ver esses caras. Então você tem vários aqui, eu vou colocar aqui esse Sparkles que caso a gente esteja botando nova feature. E aqui eu vou colocar aqui add bang on full cycle title. E aqui eu posso prover uma descrição mais

**[02:46]** completa, tá? When you access the index page, you have to see the bang, por exemplo. Uma dica que eu dou pra você galera, e esse papo é muito sério. Eu prefiro muito mais que o meu time escreva em português de uma forma correta, do que em inglês de uma forma bem capenga. É muito comum a gente querer escrever tudo em inglês, etc. Tudo muito bacana, eu também concordo. Mas tem muita gente, muito desenvolvedora ainda, que não manja tão bem de escrever em inglês. E daí de repente escreve algumas paradas que não tem nada a ver, umas palavras fora de contexto ou qualquer coisa desse tipo. Se você vê que isso está sendo recorrente, repense por que não escrever os commits em português?

**[03:47]** Talvez faça até mais sentido pra ficar mais legível aí pra todo mundo. Então estou colocando aqui, e aqui ele está falando o seguinte, olha isso aí tem uma breaking change, ou isso aí resolve uma issue. O que você quer colocar? Isso aqui basicamente ele vai botar lá no footer. Isso aqui é importante pra você colocar. Referente issue 2, por exemplo. Vou dar um enter aqui. E prontinho pessoal, ele já comitou esse cara aqui pra mim. Então se eu começar e for aqui pra ver os logs. Cadê o bendito dos logs? Show git output. Sabe alguma coisa? Git log. Você vai ver agora aqui, que isso aqui acabou virando o meu commit. E esse commit aqui, ele está basicamente seguindo o conventional commit. Então tem a feature, a descrição curta, a descrição mais completa e aqui o rodapé. Se eu chegar agora aqui, dar um git push origin cc, sei lá porque eu criei como cc o nome desse cara. Estou adicionando esse cara aqui. Ele subiu e agora o que acontece? Eu posso acessar esse cara.

**[05:20]** Apareceu uma opção aqui pra eu fazer uma pull request, mas eu nem vou fazer. Eu vou acessar aqui cc e olha só que maneira galera. Está vendo que aqui apareceu um emoji aqui pra mim? Esse emoji que apareceu é exatamente porque eu estou trabalhando com aqueles git emojis. Então olha só a feature aqui e se eu tiver alguma issue, se eu clicar aqui, ele vai mandar para uma issue aqui pra mim. Então essa é a ideia de quando você está trabalhando com conventional commits. É algo extremamente simples, mas acredite, existem diversas ferramentas de automação que olham todo o histórico dos seus commits e geram as versões baseadas no semver. E se você estiver totalmente trabalhando com conventional commits, você vai ver que vai ficar muito mais fácil ele gerar todas essas versões aí pra você. Então não esquece galera, manda vendo esses conventional commits. Eu acho que não tem mais por que não trabalhar dessa forma. Facilita muito a vida e ainda você ganha de brinde a ferramenta de fazer um bump na sua versão. Um grande abraço e é isso aí!

---

← [Conventional commits](../m05-semver-e-conventional-commits/f303-m05-a02-conventional-commits.md) · [Trabalhando com commitlint](../m05-semver-e-conventional-commits/f303-m05-a04-trabalhando-com-commitlint.md) →
