---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Camada de aplicação categorias"
aula: 2
titulo: "Criar a camada de aplicação usecase"
duracao: "04:27"
status: parcial
conteudo_id: 7518
video_id: "af50c37b-88e9-4021-98f1-8c54bcad177d"
temas: []
---

# Criar a camada de aplicação usecase

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Camada de aplicação categorias](f338-m04-camada-de-aplicacao-categorias.md)

← [A camada de aplicação na arquitetura limpa](../m04-camada-de-aplicacao-categorias/f338-m04-a01-a-camada-de-aplicacao-na-arquitetura-limpa.md) · [Criar teste de unidade do usecase de criação de categoria](../m04-camada-de-aplicacao-categorias/f338-m04-a03-criar-teste-de-unidade-do-usecase-de-criacao-de.md) →

## Transcrição

> A legenda da plataforma termina em 03:45 de 04:27. O restante está pendente.

**[00:00]** agora a gente vai trabalhar na prática na nossa camada de application que não necessariamente precisa ter o nome de application no meu caso aqui eu vou chamar ela de use case, que é um padrão muito comum mas o importante não é o nome do diretório, da pasta, enfim o importante é que você sempre respeite os limites arquiteturais é isso que a gente tem que pregar aqui, é isso que a gente tem que ter em mente então aqui vamos trabalhar justamente nessa camada na prática e o ponto dela é importante porque como essa camada agora de certa forma ela está ligada diretamente com o repositório o nosso repositorio está na camada de baixo então a gente tem que fazer essa comunicação sempre através de interface ou seja, sempre que eu precisar de fazer chamada de algum recurso que está na camada de baixo, que é justamente o nosso repositório que é a minha camada de infra, estou falando de repositório, mas é a camada de infra pedição e-mail, pode ser qualquer coisa porque quando é repositório a gente se lembra mais questões de banco de dados, etc por exemplo, se eu precisar de alguma coisa da camada de baixo a gente sempre faz através de uma implementação, é assim que tem que ser então não tem que ter conhecimento da camada de baixo a gente começou com o conteúdo de cima, que é o nosso domínio a corrente para o nosso application para depois trabalhar a nossa camada de infra que ali pode ser tudo que é relacionado a, por exemplo, banco de dados, e-mails e essas implementações que são, entre aspas, mais irrelevantes ou seja, conteúdos que a gente pode mudar sem quebrar o contorno do nosso projeto então agora, o que a gente vai fazer?

**[01:19]** trabalhar aqui na prática, nessa camada que eu vou chamar de use case, mas pode ser application ela sim pode utilizar recursos do domínio, que é a nossa camada de cima mas ela não pode utilizar diretamente o recurso da camada de baixo vamos embora aqui na prática e ver como funciona então aqui vamos clicar aqui dentro de source, core um dos diretórios, pode ser application ou use case ou outro nome veja que remeta bem a ideia aqui vamos deixar use case aqui dentro de use case vou subdividir porque a gente vai ter vários use case até agora e aqui dentro a gente vai começar a implementar justamente, lembra aquela interface que a gente criou aqui? veja que ela tem esses, ou seja, essas assinaturas de métodos aqui então eu vou ter um use case para cada assinatura de método então eu vou ter um use case aqui, por exemplo, para inserir um registro outro para recuperar um registro ou seja, recuperar uma categoria um outro para deletar, um outro para retornar para atualizar, para paginar, enfim então vamos trabalhar neste daqui então aqui dentro eu vou criar aqui um chamado, por exemplo create até agora use case.php e qual que é a minha ideia inicial?

**[02:51]** eu vou simplesmente criar aqui o esqueleto dessa classe não vou ter nenhuma lógica nela para que a gente consiga fazer o nosso teste primeiro a gente vai fazer o teste para depois a gente fizesse realmente essa implementação para fazer a implementação passar pelo nosso teste mas sempre levando em consideração esses pontos que eu falei justamente respeitar sempre os limites arquiteturais ... pronto, a gente veja que nós temos aqui a nossa classe e a parte dela, ou seja, a assinatura dela ...

---

← [A camada de aplicação na arquitetura limpa](../m04-camada-de-aplicacao-categorias/f338-m04-a01-a-camada-de-aplicacao-na-arquitetura-limpa.md) · [Criar teste de unidade do usecase de criação de categoria](../m04-camada-de-aplicacao-categorias/f338-m04-a03-criar-teste-de-unidade-do-usecase-de-criacao-de.md) →
