---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Input, Output e artefatos no Workflow"
aula: 1
titulo: "Introdução"
duracao: "03:03"
status: transcrita
conteudo_id: 906
video_id: "4201507f-69eb-43e0-a2dc-ae241018f0b0"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Input, Output e artefatos no Workflow](dp07-m07-input-output-e-artefatos-no-workflow.md)

← [Secrets](../m06-ambiente-de-execucao-do-workflow/dp07-m06-a06-secrets.md) · [Gerenciamento de Input](../m07-input-output-e-artefatos-no-workflow/dp07-m07-a02-gerenciamento-de-input.md) →

## Transcrição

**[00:00]** Fala aí galera, beleza? Seja bem-vindo, seja bem-vindo a mais um capítulo do nosso curso de GitHub e GitHub Actions. Aqui nesse capítulo, o objetivo é ensinar você mais sobre input, output de dados e também sobre a transferência de artefatos em workflows no GitHub Actions. Basicamente a gente vai aprender mais sobre gerenciamento dos dados no GitHub Actions, gerenciamento de dados no GitHub Actions. Então aqui eu vou falar com você mais sobre input, output e artefatos no GitHub Actions. Mas antes, para a gente deixar aqui já o ambiente preparado, começar aqui as nossas aulas aqui nesse capítulo, eu vou criar aqui um repositório específico para esse capítulo aqui.

**[00:55]** Se você quiser, você pode utilizar o repositório que você está estudando aqui, que você está utilizando para estudar, ou você pode utilizar qualquer outro repositório. O importante é que você tenha um repositório vazio não precisa ter nenhum código nele porque a gente vai trabalhar aqui só com automação introduzir os conceitos para depois a gente fazer um projeto real importante aqui é você entender a função de cada um e ver eles funcionando certo então vamos lá deixa eu compartilhar aqui a minha tela. Eu vou entrar aqui na minha conta do GitHub, minha conta de aula para vocês do GitHub, e eu vou criar aqui um novo repositório. Lembrando, aqui é minha tela inicial, na minha conta Fabrício Aula, tem que botar aqui uma imagenzinha mais legal, mais camarada, mas tudo bem.

**[01:44]** Eu vou vir aqui aqui vou criar o repositório e eu vou botar aqui repo input eu vou botar aqui repo é dados de GitHub certo para trabalhar aqui com dados beleza então eu vou deixar ele aqui como público não tem problema vou deixar ele ou melhor vou deixar ele aqui como priv, não tem problema, vou deixar ele, ou melhor, vou deixar ele aqui como privado, certo? Você pode colocar como público não tem problema nenhum, e vou criar aqui o meu repositório certo? Vamos lá, beleza ele já tá aqui criado e pra facilitar aqui um pouquinho eu vou vir aqui em código, deixa eu vir aqui, e, ah tá aqui e vou criar aqui o arquivo readme, porque como eu não vou fazer um clone dele aqui para minha máquina, nada disso, eu vou trabalhar aqui direto no navegador, direto no browser, eu vou fazer aqui o commit do arquivo readme, para a gente ter aqui um arquivo e abrir o nosso VS code web aqui no próprio GitHub. Então beleza é isso aqui que a gente vai precisar um repositório vazio só com o README aqui para ter um arquivo inicial e agora a gente vai para nossas aulas aqui para entender mais como gerenciar os dados no Git e no GitHub no GitHub Actions

---

← [Secrets](../m06-ambiente-de-execucao-do-workflow/dp07-m06-a06-secrets.md) · [Gerenciamento de Input](../m07-input-output-e-artefatos-no-workflow/dp07-m07-a02-gerenciamento-de-input.md) →
