---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Nivelamento: Claude Code"
modulo: "Colocando em prática"
aula: 3
titulo: "Restaurando alterações"
duracao: "04:02"
status: transcrita
conteudo_id: 18395
video_id: "b5c7756b-413f-4ce8-98a7-c2aa95b858be"
temas: []
---

# Restaurando alterações

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Nivelamento: Claude Code](../fc19-nivelamento-claude-code.md) › [Colocando em prática](fc19-m02-colocando-em-pratica.md)

← [Plan mode](../m02-colocando-em-pratica/fc19-m02-a02-plan-mode.md) · [Fork de contexto](../m02-colocando-em-pratica/fc19-m02-a04-fork-de-contexto.md) →

## Transcrição

**[00:00]** Bom pessoal, então vamos lá. Agora a gente vai falar sobre um comando disponível no Cloud Code que vai te ajudar muito nos momentos que você está trabalhando aí, principalmente quando você está trabalhando dentro de uma feature e por algum motivo aquilo que você planejou, aquilo que você implementou não saiu conforme o esperado, tá? E o nome desse comando é Rewind. Então se a gente vir no Cloud Code, fazer um /Rewind, ele vai te permitir fazer um ponto de... Esse ponto de restauração pode ser a nível de conversa ou também a nível de código. E aqui que mora a sacada. Imagina que você está ali trabalhando, executou várias alterações e tudo mais, mas percebeu que em dado momento, por falta de contexto ou coisas relacionadas, o modelo não conseguiu acompanhar e fez algo que não estava mapeado.

**[00:53]** O que você pode fazer? Você pode utilizar o Rewind para que você consiga, ir até aquele ponto de falha, voltar de lá e, a partir disso, replanejar a sua rota. Então, o que a gente vai fazer aqui? Eu vou dar um clear nessa minha sessão para a gente recomeçar novamente. E aí, a gente vai fazer o seguinte. Altere o valor na página. Deixa eu só pegar aqui o que está escrito. Vamos olhar aqui no nosso Envivar. Ok, vou pedir para ele alterar esse carinha aqui. Valor na página, modificando o valor da env var para full cycle. E aí vamos fazer essa alteração, tá?

**[01:45]** E vamos ver aí o que vai acontecer. De bola, percebemos aqui que ele está alterando e pronto, beleza. No caso, não vai refletir aqui, por quê? Porque é uma variável de ambiente, então se eu quero que reflita, eu tenho que reexecutar novamente o npm run dev. para que a gente consiga ver o resultado. Então, vou pedir para ele fazer aqui um kill na porta 4000, só para a gente rodar via npm run dev. Aqui a gente conseguiu ver qual foi o resultado. Vamos lá e está aqui, prontinho. Beleza. Agora, vamos supor que eu me arrependi desse tipo de decisão, desse tipo de implementação. O que eu quero fazer agora?

**[02:34]** Venho aqui no meu Cloud Code, digito Rewind. E aqui, olha só, eu tenho a lista de alterações que foram feitas nessa sessão. Então, eu venho aqui e agora eu vou dizer que eu quero restaurar aquele valor que foi alterado na minha Envivar. E eu tenho as opções aqui de restaurar somente o código, somente a conversa ou ambos. No meu caso, vou restaurar os dois. E aí, o que vai acontecer? Ele vai me retornar como se fosse uma página de histórico, né? Ele vai retornar lá em cima, permitindo com que eu faça novamente a alteração. E se você reparar, vou até rodar novamente aqui, ele Voltou o meu Cloud Code. Então, vamos fazer aqui Full Cycle 2.

**[03:28]** Vamos ver o que vai acontecer. Então, agora ele vai alterar novamente. De bola, vamos voltar aqui de novo. E eu tenho o meu resultado. Então, este comando vai te salvar bastante em momentos onde você conseguiu implementar alguma coisa, mas porventura algo ocorreu ali e não ficou do seu agrado, você consegue voltar como se fosse um histórico e a partir desse histórico remanejar o seu planejamento, remanejar a sua implementação. Fechado?

---

← [Plan mode](../m02-colocando-em-pratica/fc19-m02-a02-plan-mode.md) · [Fork de contexto](../m02-colocando-em-pratica/fc19-m02-a04-fork-de-contexto.md) →
