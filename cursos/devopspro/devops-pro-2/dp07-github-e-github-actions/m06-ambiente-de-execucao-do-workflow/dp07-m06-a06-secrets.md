---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Ambiente de Execução do Workflow"
aula: 6
titulo: "Secrets"
duracao: "06:37"
status: transcrita
conteudo_id: 905
video_id: "35271e6b-3b88-49f9-92da-1b639d251607"
temas: []
---

# Secrets

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Ambiente de Execução do Workflow](dp07-m06-ambiente-de-execucao-do-workflow.md)

← [Variáveis](../m06-ambiente-de-execucao-do-workflow/dp07-m06-a05-variaveis.md) · [Introdução](../m07-input-output-e-artefatos-no-workflow/dp07-m07-a01-introducao.md) →

## Transcrição

**[00:00]** Quando a gente quer trabalhar com informações que são sensíveis, que são expostas como nome de usuário, como senha, connection string, token de API, dados sensíveis que não podem ser exibidos aqui na hora de executar a nossa pipeline, como a gente fez na criação da nossa primeira pipeline de CICD, eu não vou utilizar as variables eu vou utilizar um outro recurso do GitHub Action que são as secrets quando a gente trabalha com secret todas as informações elas são armazenadas mas elas não são expostas elas só são utilizadas na hora de executar a nossa pipeline e aqui de novo eu posso criar as minhas ficas a nível de repositório a nível de organização e também eu posso colocar nível de ambiente que a gente vai ver mais na frente quando falar sobre ambiente então aqui eu vou mostrar como fazer que o armazenamento da Secret eu vou ver, deixa eu voltar aqui para mostrar o caminho completo.

**[01:08]** Vou vir aqui no repositório de novo. Vira aqui em Settings. Vira aqui em Security, Secrets and Variables. Vira aqui em Actions. E aqui, do lado de Variables, que a gente já tinha visto vindo aqui eu tenho as secrets, as secrets inclusive vem por default, vem por padrão então eu posso vir aqui adicionar uma secret e aí eu coloco aqui ó secret underscore, vou botar aqui secret, underscore context, certo dessa forma aqui e aí eu vou configurar opa, aqui não, fiz errado pera aí, volta volta novamente, secrets and variables aí eu tenho aqui, ó, eu botei aqui em environment, mas na verdade eu ouvi a nível de repositório vou vir aqui, e aí eu vou botar secrets underscore context faz certo, dá certo, né? aqui e aí eu vou botar secrets underscore context faz certo, dá certo, né?

**[02:08]** valor xpto e aí eu adiciono aqui a secret aí diferente, ó, do que aconteceu antes, ao invés de ele me mostrar aqui o valor, ele só me mostra o nome, e aí eu posso deletar ou atualizar essas informações informações elas não ficam aqui expostas elas são armazenadas mas elas não estão expostas caso eu queira colocar nível de organização mesma coisa eu vou ver aqui ó séries na minha organização ou ver aqui em ciclo de samba e bônus actions e eu posso colocar aqui ó a nível de variável. E também posso colocar a Secret. E você percebe, até aqui uma dica, por exemplo, se eu quiser ter as credenciais de acesso de um repositório de imagens, de um Docker REST da vida, eu posso criar uma Secret a nível de organização, certo?

**[03:05]** E eu pego essas informações em todos os repositórios. Eu não preciso ficar ali cadastrando em cada repositório as minhas credenciais. Eu posso botar a nível de organização e sempre que for preciso eu pego de lá, certo? Então informações que estão a nível de organização você pode colocar aqui. E aí agora para utilizar a gente vai fazer aqui a mesma coisa só que a gente vai ver aqui a diferença que é em relação a variables. Eu vou pegar aqui, vou mudar aqui, mesma coisa vou copiar aqui esse bloco e eu vou fazer o seguinte eu vou colocar agora aqui contexto é simples eu vou botar aqui é variável Certo? Dessa forma aqui.

**[04:06]** E aqui eu vou mudar o meu secret. Calma aí. Deixa eu botar ele para cá. Aqui no caso, deixa eu pegar aqui o valor que eu coloquei. Secrets variables. Secrets context. Aqui no caso eu boto assim. Aqui no caso eu vou botar... Opa! Aqui no caso eu vou trocar. E aqui eu vou botar secrets. Que é onde eu vou pegar aqui as minhas secrets. Aqui eu vou botar... Ah! Faz certo, dá certo, né? secrets beleza? dessa forma aqui e agora deixa eu só conferir aqui aqui no caso eu só vou mudar de vars para secrets aqui também certo? e agora eu vou fazer aqui o commit, certo?

**[05:12]** Vou adicionar aqui, vou fazer o commit e a gente vai executar esse cara aqui na mão. E aí a gente vai ver aqui as informações de Secrets. Executo. Vamos lá. vamos ver aqui que vai fazer aqui ó ele está aqui com o contexto de variáveis executando vamos lá cadê aqui ó Aqui, ó, terminou. Ele tem aqui, ó, o comando de vars, certo? Aqui, ó, o valor XPTO que eu botei de vars. E olha só que interessante o contexto de secrets. Olha só que legal, cara. Mesmo que eu tente pegar a secret aqui no meu output, ele não mostra pra mim.

**[06:03]** Então, são dados realmente confiáveis, que eu não vou ter ali a exposição dessas informações. Então, eu posso pegar e colocar aqui as credenciais sem problema nenhum. Certo? Ele pega aqui o valor, ele não mostra a informação. Então, quando eu quero trabalhar com dados que podem ser expostos, vou utilizar a variable. Se eu quiser trabalhar com dados que eu quero proteger, que são dados ser expostos vou utilizar variables se eu quiser trabalhar com dados que eu quero proteger que são dados sensíveis eu vou utilizar e-Circles e eu posso colocar a nível de repositório de organização e de ambiente que a gente vai ver mais para frente beleza

---

← [Variáveis](../m06-ambiente-de-execucao-do-workflow/dp07-m06-a05-variaveis.md) · [Introdução](../m07-input-output-e-artefatos-no-workflow/dp07-m07-a01-introducao.md) →
