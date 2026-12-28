---
tipo: aula
curso: "Analista de Dados"
disciplina: "ETL básico: acessando API de aeroporto com Python e Postman (projeto)"
modulo: "Explorando a API do Aeroporto de Amsterdam: Schiphol"
aula: 3
titulo: "Acesso a API e Identificando APP_ID e APP_KEY"
duracao: "08:38"
status: transcrita
conteudo_id: 63785
video_id: "edd8bd21-1cc9-4ec6-b88d-5f5e659794ae"
temas: []
---

# Acesso a API e Identificando APP_ID e APP_KEY

[Analista de Dados](../../00-analista-de-dados.md) › [ETL básico: acessando API de aeroporto com Python e Postman (projeto)](../da17-etl-basico-acessando-api-de-aeroporto-com.md) › [Explorando a API do Aeroporto de Amsterdam: Schiphol](da17-m01-explorando-a-api-do-aeroporto-de.md)

← [Apresentação do Projeto](../m01-explorando-a-api-do-aeroporto-de/da17-m01-a02-apresentacao-do-projeto.md) · [Explorando Documentação e Testando API](../m01-explorando-a-api-do-aeroporto-de/da17-m01-a04-explorando-documentacao-e-testando-api.md) →

Material: <https://drive.google.com/file/d/1vdcCv42q-pzq2yWdyehLqfu3ljxE0VYt/view?usp=sharing>

## Transcrição

**[00:00]** Olá pessoal, bem-vindos novamente a mais um vídeo aqui do nosso projeto de ETL do nosso querido aeroporto de Schipul. Estamos aqui no site do aeroporto de Schipul, novamente nós estamos aqui no Developers Center, o Centro Desenvolvedor. E o objetivo dessa aula é nós obtermos a chave de acesso, a API e navegar um pouquinho no dashboard do Centro Desenvolvimento aqui do aeroporto de Schipul. Então vamos aqui em Discover Our APIs e a primeira coisa que a gente vai fazer é pegar o acesso à API. Então Get API Access. Está faltando um S aqui no site, mas tudo bem. Então a primeira coisa que você tem que fazer para conseguir o acesso é preencher um cadastro.

**[00:46]** Então nesse cadastro a primeira coisa é o grupo ou organização, pode ser onde você trabalha, pode ser uma escola que você estudou, faculdade ou curso técnico. Pode ser até o que é das MOV, pode ser aluno das MOV. E aqui é o para que você vai utilizar. Eles preferem que o cadastro seja em inglês, então você pode botar no tradutor do Google para colocar esse uso. Você pode dizer que você está só estudando, ou é curioso sobre a API do aeroporto, ou quer desenvolver um aplicativo, por aí vai. Aqui é a indústria, no caso provavelmente você vai colocar Study e Research, que é estudo e pesquisa. Coloca o seu nome de usuário, e-mail, aqui ele vai verificar se o nome de usuário existe ou não, o seu e-mail e password.

**[01:36]** Aí você tem que concordar com os termos e assinar o SingAp. Aí você vai receber o e-mail, essa parte é importante, senão provavelmente não vai dar certo. Você vai receber o e-mail e lá vai ter um link que você precisa acessar para confirmar a sua inscrição. Bom, aí estando confirmada a inscrição, você vai aqui no site desenvolvedor em SingIn, que é para você fazer o seu login. Eu vou fazer o meu login. Algumas vezes eu tive problemas nessa tela de login, eu não sei se era um bug do site ou alguma incompatibilidade com o navegador que eu estava usando na época. Mas eu tinha que logar duas vezes, então se acontecer com você, de você tentar logar e na primeira vez não dar certo, tente de novo que vai dar certo.

**[02:26]** Bom, quando você faz o login, é apresentado o dashboard. Esse dashboard tem informações sobre estatísticas de uso da API, tem documentação sobre a sua conta e aplicativos que você vai desenvolver com a API do aeroporto de Skipool. Por padrão, ele já criou um aplicativo, então olhando aqui, Your APIs, ele vai dizer aqui que você está usando essa API, que é a Public Flight API na versão 4. Essa API já existe há algum tempo, então ela está na versão 4. Aí eu vou colocar aqui, Show API Keys, para que eu verifique quais chaves que existem para mim. Então, por padrão, ele já cria uma. No caso, tem uma chave da aplicação e um ID da aplicação, são duas coisas que você precisa para acessar a API.

**[03:22]** Você precisa do ID da sua aplicação e a chave da aplicação. Você pode criar novas, por exemplo, se eu apertar Create New Key, ele vai aparecer aqui para eu criar uma nova chave, apareceu, vou deletar ela que eu não preciso. E você vai observar que a aplicação já aparece aqui, com o nome dela, API DevZap, porque API Dev é o meu login. Eu posso editar isso, posso editar a minha aplicação, eu poderia colocar aqui um nome diferente, mas isso não chega a ser necessário. E aqui em Account você consegue detalhes sobre a sua conta, mas antes eu queria colocar uma coisa em destaque, que é essa API é gratuita, então tem a possibilidade de você dar um upgrade no seu plano.

**[04:13]** Vamos ver aqui como é que é essa história. Vamos aqui em Upgrade Plan e o nosso plano é esse aqui que é gratuito. Aí ele diz quais são os limites que aparecem, que basicamente é 200 hits por minuto no nosso aplicativo. O que é 200 hits por minuto? Nós podemos fazer 200 consultas na API por minuto, tá certo? Esse é muito importante, é uma coisa que a gente vai colocar no nosso backlog, vai ficar guardadinho, porque a gente vai ter que respeitar isso. Eu não sei, tá? Eu não sei pela minha experiência com essa API, se ela força esses 200 hits por minuto ou ela espera que você quebre os 200 hits por minuto para então forçar ou cancelar temporariamente ou permanentemente o seu acesso à API.

**[05:03]** Então, como eu não sei, eu vou mais pra frente com vocês respeitar esse limite de 200 hits por minuto. A gente vai respeitar ele como se fosse um mantra, uma coisa religiosa. E é uma coisa que você tem que fazer em aplicativos em produção, porque mesmo que você pague a API, provavelmente o seu plano tem um limite de quantas vezes você pode consultar aquela API por minuto, por hora, por dia, a quantidade de dados que você pode acessar. E se você quebrar isso, normalmente você pula para um plano pago mais caro. Não é o caso aqui, mas a gente tem que simular um ambiente de produção. Aí tem aqui detalhes da sua conta em account. No caso, eu botei aqui o meu uso, a minha intenção de uso é learning, que é aprendizado.

**[05:51]** E outros detalhes da minha conta. E você tem também estatísticas. Estatísticas? Nossa, quase que não sai. E aqui eu vou conseguir ver, ao longo do tempo, o meu uso da API. Então, aqui são algumas vezes que eu bati na API e as datas que eu bati. Então, dia 27 de fevereiro de 2025, nesse horário, eu bati na API tantas vezes. Nesses pontos aqui. E a última parte aqui do dashboard, que é mais interessante para a gente, é Documentation. Então, a documentação. Como nós temos acesso somente a uma API, que é a API pública, que é gratuita, então a documentação disponível, por enquanto, é só essa. Nos outros planos, você vai ter, provavelmente, acesso a outras documentações.

**[06:42]** Eu não tentei conseguir outros planos, porque, para o nosso propósito, a API pública, Flight API, ela é suficiente. Então, vamos ver aqui a documentação. E nessa documentação, a gente vai ter detalhes sobre os voos, sobre as linhas aéreas, sobre os tipos de aeroplanos, aviões e não sei se helicópteros também, destinos e por aí vai. Mas isso aí a gente vai cobrir em outra aula com mais calma. O importante agora, o que você deve fazer é criar sua conta, verificar o seu e-mail, acessar o link que vai vir no seu e-mail. Depois de fazer isso, você vai novamente no site, faz o login. Se houver algum erro no seu login, não se preocupe, provavelmente algum bug.

**[07:29]** Faz o login de novo e verifica em Dashboard, Show API Keys, você verifica o seu Application ID e o seu Application Keys, a sua chave que já vem por padrão. Importantíssimo, para finalizar esse vídeo, não utilize o meu Application ID e nem o meu Application Key. Por que? Ah, é proibido? Não, você pode usar, só que você vai acabar impondo a limitação para você. Porque se outro estudante ou eu mesmo usarmos essa mesma Application ID e Application Keys, aquele Rate Limit Hits, que era dos, se não me engano, 200 Hits por minuto, vai ser batido mais rapidamente.

**[08:17]** Porque tem duas, três pessoas usando aquela mesma chave e aí você vai começar a ter problemas de carregar os seus dados da API. Então, crie a sua conta porque vai ser um benefício para você, vai facilitar a sua vida. Então, no próximo vídeo a gente vai explorar melhor a documentação e explorar melhor a API. Então, até o próximo vídeo.

---

← [Apresentação do Projeto](../m01-explorando-a-api-do-aeroporto-de/da17-m01-a02-apresentacao-do-projeto.md) · [Explorando Documentação e Testando API](../m01-explorando-a-api-do-aeroporto-de/da17-m01-a04-explorando-documentacao-e-testando-api.md) →
