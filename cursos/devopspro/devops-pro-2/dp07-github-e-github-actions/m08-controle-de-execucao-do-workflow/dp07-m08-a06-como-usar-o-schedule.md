---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Controle de Execução do Workflow"
aula: 6
titulo: "Como usar o schedule"
duracao: "12:00"
status: transcrita
conteudo_id: 916
video_id: "ed8ec14e-404c-4b5d-9dd2-4d80a545b626"
temas: []
---

# Como usar o schedule

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Controle de Execução do Workflow](dp07-m08-controle-de-execucao-do-workflow.md)

← [Como usar o pull_request](../m08-controle-de-execucao-do-workflow/dp07-m08-a05-como-usar-o-pull-request.md) · [Expressões e Operadores](../m08-controle-de-execucao-do-workflow/dp07-m08-a07-expressoes-e-operadores.md) →

## Conteúdo

Sites para ajudar a criar o CronTab:

https://crontab.guru/

https://crontab-generator.org/

## Transcrição

**[00:00]** Bom, legal. Então, você já viu aqui diversas formas de trabalhar com trigger, trabalhar com eventos nos seus workflows no GitHub Actions. Agora, eu quero mostrar um último aqui para você, que é o Schedule, onde nós vamos definir tarefas agendadas. No Linux, a gente utiliza muito o crontab para fazer esse tipo de execução, para executar as nossas tarefas de forma agendada. E eu posso fazer isso no GitHub Actions também utilizando o crontab, ou melhor, utilizando o formato do crontab como recurso de scheduler aqui no GitHub Actions. Então eu quero mostrar esse cara para você. Para fazer isso, deixa eu abrir aqui de novo o meu VS Code, deixa eu compartilhar aqui a tela e para fazer isso, eu vou vir aqui, tá? No GitHub de novo e vou tirar aqui o pull request não vou trabalhar mais com o pull request, agora eu vou trabalhar com o schedule, né? Eu vou trabalhar mais com o request agora eu vou trabalhar com o schedule vou trabalhar com baseado em agendamento e aí pra isso eu venho aqui e defino o schedule e o schedule ele precisa receber aqui um ou mais agendamentos e precisa ter o né? Qual a periodicidade que ele vai ser executado.

**[01:26]** E para isso, eu vou utilizar o cron, que é o mesmo formato do crontab no Linux. Então, eu venho aqui, por exemplo, e coloco aqui, ó, cron, e vou definir aqui a minha regra. Se você não conhece o crontab, se você não conhece o Chrome Tab, se você não conhece essa forma de definir periodicidade do Chrome, tem aqui, eu vou colocar aqui disponível para vocês, aqui na plataforma, aqui embaixo, o link tanto do Chrome Tab Guru quanto o Chrome Tab Generator, que são duas ferramentas utilizadas para você gerar essa periodicidade gerar esse agendamento utilizando o padrão do crom mas basicamente como é que funciona eu vou receber aqui é cinco valores certo um seguido do outro onde o primeiro valor aqui ele representa o minuto a periodicidade de minuto e aí aqui eu posso colocar qualquer valor eu posso colocar uma lista de valores deixa eu aumentar um pouquinho mais eu posso colocar aqui uma lista de valores um range de valores os espaços de valores e aqui no segundo eu vou botar as horas.

**[02:50]** Aqui minuto, hora, dia da semana, ou melhor, dia do mês. Dia, no caso, o mês. No caso aqui vai ser maio, junho, julho e por aí vai. E aqui o ano. Então aqui, ou melhor, desculpa pessoal. Aqui no caso, deixa eu voltar aqui galera. aqui o primeiro eu vou definir o minuto, o minuto eu posso definir um valor de minuto fixo, ou seja, todo período aqui em que ele bater o minuto 5, ele vai ser executado, eu posso aqui também colocar qualquer valor, eu posso passar uma lista de valores, eu posso passar um range de valores ou alguns steps de valores. Eu posso botar aqui alguns passos de valores. O segundo aqui vai ser a hora, onde eu vou colocar qual vai ser o momento de hora que esse cara vai ser disparado.

**[03:52]** De novo, eu posso botar aqui os mesmos caracteres aqui eu vou representar o dia do mês do dia 1º dia 2 dia 3 dia 4 5 e por aí vai aqui é o dia do mês ou seja é qual vai ser eu vou botar janeiro fevereiro março abril maio junho julho e por aí vai e aqui no caso o dia da semana. Qual dia da semana esse cara vai ser disparado? E aí eu posso botar de 0 a 7, sendo que tanto o 0 quanto o 7, eles representam o domingo. Então eu posso botar aqui 0 domingo, 1 segunda, 2 terça e por aí vai. Aqui, se eu botar, por exemplo, aqui que eu quero executar esse cara de 2 em 2 minutos, eu posso colocar aqui, dessa forma. E aí, ele vai mostrar para mim a cada 2 minutos eu vou executar essa tarefa.

**[04:42]** Eu vou executar ali o comando que eu vou colocar aqui em seguida e aí eu consigo ver aqui ó a periodicidade essa ferramenta que ajuda bastante na hora de montar os seus crons certo então aqui eu posso botar por exemplo que ele vai ser disparado né todo dia é primeiro eu posso botar aqui ó todo dia primeiro certo todo dia primeiro as 12 horas ele vai ser executado e aí vai mostrar aqui ó dia primeiro ou melhor botar aqui todo dia do mês no caso é o primeiro beleza no caso no caso aqui eu vou botar o zero, certo? É isso aqui. Então aqui, todo dia, primeiro ao meio dia, ele vai executar, e aí ele bota aqui, ele vai executar no dia 1 do 6, 1 do 7, 1 do 8, 1 do 9, e por aí vai.

**[05:41]** Então é assim que eu coloco a periodicidade aqui, e você pode utilizar essa ferramenta que como consulta e você pode utilizar aqui também o crontab generator onde você pode definir a regra com uma interface mais amigável certo você pode colocar aqui é todo minuto toda hora então por exemplo vou repetir aqui a minha regra. Todo minuto aqui zero. Botar aqui meio dia. Certo? Cadê aqui? Meio dia, meio dia. Está aqui. Meio dia. Botar aqui todo dia primeiro. Certo? Todos os meses, todos os dias da semana. E aí eu boto aqui o comando. Comando XPTO. E aí eu boto aqui o comando comando XPTO e aí eu coloco aqui para ele gerar ele vai gerar aqui pra mim a mesma estrutura que eu fiz antes então você pode utilizar essas duas ferramentas é não é tão intuitivo assim você vê que putz eu confundo aqui até eu confundo aqui de vez em quando então é legal você ir exercitando aqui e utilizar bastante essa essas duas ferramentas aqui porque às vezes a gente acaba simbolando e é normal que acontece mas isso aqui vai ajudar bastante certo então eu vou fazer o seguinte eu vou usar aqui no caso para ele disparar uma regra a cada, sei lá, dois minutos.

**[07:07]** E aí eu vou colocar aqui, beleza? Vou botar aqui, a cada dois minutos. E aí eu vou copiar esse cara e vou colocar aqui na minha declaração aqui ó dessa forma aqui e aí ele vai executar a cada dois minutos vou colocar aqui também uma outra regra vou botar aquela regra que eu fiz antes aqui todo dia é meio dia todo dia primeiro aqui ao meio dia copiar aqui e aí eu coloco aqui o crom como dessa forma. Todo dia primeiro, ao meio dia, ele vai executar aqui. workflow workflow workflow baseado em crontab dessa forma aqui, e aí eu subo dou um commit e aí se eu vir aqui agora em actions, olha lá ele não disparou, e aí o que vai acontecer a cada dois minutos ele vai executar aqui essa automação e vai executar ali o workflow para mim inclusive ele vai executar aqui no card deixa eu até tirar removendo a alteração de cards beleza comentar aqui e aí ok só que que que acontece como eu coloquei aqui um período

**[08:54]** muito pequeno botei aqui de dois em dois minutos ele não é tão preciso tá eu já fiz aqui alguns testes e quando eu boto um período muito curto ele não vai executar exatamente em dois minutos porque eu tenho tempo para ele criar aí o meu runner para criar aqui o meu ambiente de execução e aí ele acaba tendo ali um intervalo maior mas dificilmente também você vai colocar de dois em dois minutos onde é que você pode utilizar essa automação aqui baseada em schedule sempre que você quiser executar algo de forma agendada então por exemplo eu quero rodar uma automação ali a cada x período de tempo a cada dia você pode utilizar esse cara. Algo em relação a Finops, quando a gente fala em economia de recursos de nuvem, o que você pode fazer aqui é criar uma tarefa, criar uma automação que a cada dia, no fim do expediente, você desligue ali o seu ambiente de desenvolvimento, de teste, de homologação. E aí você religue ele a cada dia, sei lá, 8 horas da manhã.

**[10:10]** Fim de expediente, 7 horas da noite, desliga tudo. Ele vai lá e desliga todos os seus recursos no Cloud Provider. Puts, bateu lá, dia da semana, 8 horas da manhã vai lá e liga tudo novamente aí você consegue economizar recurso de nuvem dessa forma eu por exemplo eu tenho uma automação dessa eu tenho um workflow desse aqui onde todo dia duas horas da manhã ele remove todos os recursos da minha conta de estudo nos cloud providers, na AWS, no Azure, no Google e por aí vai. Por quê? Porque pode acontecer de eu ter estudado ali no meu dia, estou lá estudando, fazendo aqui um laboratório, fazendo uma live, fazendo uma aula aqui com vocês e de repente esqueci ali um recurso ligado.

**[11:04]** Eu tenho automação que vai lá e desliga para mim. É importante o seguinte. A sua conta de estudo não pode ser a mesma que você utiliza para algo produtivo. Para a conta da empresa. Porque aí você vai estar deletando tudo de uma vez. E vai gerar problema para você. Mas você pode fazer isso nas suas contas pessoais para você não receber aquele boleto no final do mês, porque você esqueceu algo ligado, isso aqui ajuda bastante como eu disse, é bom você entender a estrutura do Chrome Tab do Linux, não é algo tão simples, como eu disse você confunde ali, é normal. Mas essas duas ferramentas, eu vou colocar aí embaixo na plataforma, vão te ajudar bastante em relação a isso. Então, pegue aqui esses eventos, pegue aqui as triggers e exercita também no seu dia a dia.

---

← [Como usar o pull_request](../m08-controle-de-execucao-do-workflow/dp07-m08-a05-como-usar-o-pull-request.md) · [Expressões e Operadores](../m08-controle-de-execucao-do-workflow/dp07-m08-a07-expressoes-e-operadores.md) →
