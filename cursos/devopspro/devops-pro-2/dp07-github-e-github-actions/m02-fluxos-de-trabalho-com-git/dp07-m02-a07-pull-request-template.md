---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Fluxos de Trabalho com Git"
aula: 7
titulo: "Pull Request Template"
duracao: "08:30"
status: transcrita
conteudo_id: 886
video_id: "aa6cff85-317a-4292-8d18-b00900c50631"
temas: []
---

# Pull Request Template

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Fluxos de Trabalho com Git](dp07-m02-fluxos-de-trabalho-com-git.md)

← [GitHub Flow na prática](../m02-fluxos-de-trabalho-com-git/dp07-m02-a06-github-flow-na-pratica.md) · [Introdução](../m03-automacao-e-ci-cd/dp07-m03-a01-introducao.md) →

## Conteúdo

Markdown de Exemplo:

```text
## Descrição
<!--
Por favor, não deixe isso em branco
Este PR [adiciona/remove/corrige/substitui] a [funcionalidade/bug/etc].
-->
## Documentos Relacionados
<!-- Adicione os documentos relacionados ao PR -->
## Capturas de tela/Gravações
<!-- Mudanças visuais exigem capturas de tela -->
## Passos para QA
<!--
Forneça alguns passos para o revisor testar sua alteração. Se você escreveu testes, pode mencioná-los aqui.
1. Clique em um link
2. Faça essa ação
3. Valide se você vê a ação funcionando
-->
```

## Transcrição

**[00:00]** Então agora você já entendeu como é que funciona aqui o processo de pull request utilizando o GitHub Flow e utilizando aqui o GitHub. Mas o que acontece? A gente criou aqui um pull request do zero. A gente criou aqui um pull request. Quando a gente colocou para criar o pull request, ele me deu aqui a edição, me deu aqui a criação do pull request, ele me deu aqui a edição, me deu aqui a criação do pull request mas a gente colocou ali as informações do zero, e cá a gente sabe que não funciona muito assim, normalmente quando a gente cria um pull request tem algumas informações que você tem que colocar, descrição documento passo a passo tem algumas informações que você tem que colocar na descrição é documento é passo a passo de reprodução ali pra você utilizar passo a passo para a equipe de qr tem alguma tem algumas etapas algumas informações você tem que colocar aqui no pull request então quando a gente trabalha com o pull request no GitHub é muito comum a gente ter um pull request template ou seja, a gente tem um template, tem ali uma estrutura inicial para a gente preencher para criar um pull request para não ficar bagunça, seguir uma padronização então aqui eu vou ensinarinar você como criar esse pull request template certo a forma mais simples de você criar um pull request template é você fazer o seguinte aqui galera eu vou comitar direto na main tá eu vou fazer o commit aqui direto na main mas aí você

**[01:41]** pode seguir aqui todo o fluxo como a gente já fez aqui para simplificar eu vou colocar direto na main mas aí você pode seguir aqui todo o fluxo como a gente já fez aqui para simplificar eu vou colocar direto na main mas para criar um pull request template eu tenho algumas formas a primeira forma forma mais simples é criando aqui um arquivo aqui direto no meu repositório e aí eu vou vir aqui direto no github ou eu posso fazer o seguinte tá eu aqui direto no meu repositório eu posso apertar aqui. E aí eu abro um recurso irado do GitHub que é o editor direto no meu repositório aqui ó e pior que agora ficou com a água e pegou aqui o meu tema como escuro mas eu consigo aqui ó direto do meu repositório apertar o ponto e fazer aqui a edição direto com o vs code aqui web vou fazer aqui dessa forma para você ver o recurso depois a gente faz direto lá no GitHub então para criar o meu pull request template eu posso vir aqui direto na raiz do meu repositório e criar o arquivo, pull request template, e esse cara ele é um markdown, então coloco aqui MD, certo?

**[02:58]** E aí eu posso colocar a estrutura inicial do meu pull request no formato markdown eu tenho aqui uma estrutura inicial tá eu vou pegar aqui um texto certo vou colocar aqui beleza esse cara vai estar disponível embaixo na plataforma esse arquivo markdown eu vou colocar embaixo e aí você pode colocar aí você pode copiar e colar também pra você ver aqui. Mas basicamente eu criei aqui uns títulos, né? E os comentários aqui, ó. Por favor, deixe isso aqui em branco, tá? Não deixar em branco, tal. Botar aqui referência de PR. É uma documentação, tem preenche inicial, certo? E aí, o que vai acontecer aqui? Eu vou fechar aqui, certo?

**[03:46]** E aí eu vou fazer aqui um commit. Eu vou botar aqui, ó. Adicionando o pull request template. Certo? E aí, vem aqui, commit and run. Beleza? Aí eu subi aqui, ok? E agora, eu vou fazer o seguinte eu vou ver aqui no menu tá aqui no menu do meu editor web e vou em go to repository eu vi aqui agora eu tenho o pull request template aqui no formato markdown e deixa eu fechar aqui tá e aí caso eu queira também mudar que o meu código na mudar que o meu tempo eu posso poder ver aqui e editar que diretamente no no no kit rádio tal posso fazer dessa forma tanto aqui quanto lá com o vsc Web que o GitHub me dá.

**[04:47]** Mas aqui no caso eu não vou fazer nada. Vou vir aqui. E agora eu vou fazer o seguinte. Eu vou vir aqui no meu código local e eu vou criar uma nova branch. Vou vir aqui, git checkout-b. E aí eu vou botar aqui, vou botar um hotfix. menos B e aí eu vou botar aqui eu vou botar um hotfix vou botar aqui feature barra hotfix ou hotfix colocando lá o nome aí beleza tô aqui na minha nova branch e eu vou fazer aqui na mesma coisa que eu fiz antes vou botar aqui ó hotfix certo? salvo aqui hotfix e aí eu venho aqui e dou um git commit, não, git add, bug certo vem aqui do um commit e faço senha ele vai subir e aí mesma coisa eu ver aqui né ele fez

**[06:32]** aqui ó ajuste XPT ó beleza tá aqui com a gente XPT ó mas agora eu vou fazer aqui o pull request de novo pra juntar, e aí olha só que legal olha lá ele pega aquele meu template e coloca aqui pra mim pra eu preencher olha lá, muito melhor muito mais legal eu já tenho um template aqui eu já tenho o passo a passo que eu tenho que colocar e aí eu boto aqui sei lá é per com... peraí vamos lá esse bug veio do Fabrício aqui ó eu vou botar ó do FSV aula né ainda fui dedo duro aqui não façam isso galera aqui é só um exemplo vocês verem a referência aqui também o referenciando a pessoa e aí eu posso botar aqui documento XP to ou posso subir aqui um arquivo posso colocar aqui captura de tela e tudo mais na botar aqui o passo a passo e aí aqui ó eu crio o pull request e aí ó aqui ó que legal ele referencia aqui a pessoa né ele já olha como é que já muda aqui a estrutura do pull request já tem aqui muito mais informações e aí eu posso fazer aqui a mesma coisa.

**[08:05]** Boto aqui, ok. Squash merge. Confirmar. Aqui no caso eu comento também. E aí eu deleto aqui a branch depois. Certo? Mesma coisa. Aí vem aqui, meu código está aqui. Alteração, cadê? Está aqui, alteração cadeia aqui ó alteração e eu tenho aqui é o meu template

---

← [GitHub Flow na prática](../m02-fluxos-de-trabalho-com-git/dp07-m02-a06-github-flow-na-pratica.md) · [Introdução](../m03-automacao-e-ci-cd/dp07-m03-a01-introducao.md) →
