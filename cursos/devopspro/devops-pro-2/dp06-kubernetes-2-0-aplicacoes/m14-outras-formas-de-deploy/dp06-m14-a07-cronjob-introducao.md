---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Outras Formas de Deploy"
aula: 7
titulo: "CronJob - Introdução"
duracao: "04:43"
status: transcrita
conteudo_id: 816
video_id: "4a7ee2d3-970b-44b1-90b7-c6c1c8416b67"
temas: []
---

# CronJob - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Outras Formas de Deploy](dp06-m14-outras-formas-de-deploy.md)

← [Job - Prática Parte 02](../m14-outras-formas-de-deploy/dp06-m14-a06-job-pratica-parte-02.md) · [CronJob - Prática](../m14-outras-formas-de-deploy/dp06-m14-a08-cronjob-pratica.md) →

## Conteúdo

O que você pode usar pra ajudar ?

https://crontab.guru/

https://crontab-generator.org/

## Transcrição

**[00:00]** Bom, então você agora já sabe como executar as suas tarefas de forma pontual com o job. Mas como eu já disse, o job é criado e executa os processos no momento em que eu crio. Digamos que eu tenha que executar ele periodicamente, a cada dia, a cada minuto, a cada segundo, a cada mês. Enfim, especificar uma rotina de execução, o job não vai fazer isso para mim. Para isso, eu tenho um outro objeto no Kubernetes que é o cronjob, onde eu consigo definir um job para ser executado em um período determinado de tempo, em um espaçamento de tempo específico. Então, toda vez que eu quero executar rotinas de forma agendada eu vou utilizar o cronjob quer executar pontualmente uma rotina aí eu utilizo o job e para especificar esse período de tempo eu vou utilizar o padrão cron scheduler que funciona mais ou menos dessa forma eu tenho cinco valores que eu vou utilizar e cada valor que eu insiro aqui ele vai representar um determinado período de tempo então por exemplo esse primeiro valor aqui ele determina os minutos esse aqui as horas dia do mês esse aqui ou melhor dias do mês o mês e aqui os dias da semana aí dependendo do valor eu vou conseguir aqui a representação em linha do tempo vamos dizer o seguinte eu quero executar que uma rotina deixa eu botar aqui na outra tela mas vamos dizer que eu quero executar uma rotina toda meia-noite do dia 1º do mês.

**[01:50]** Eu quero executar uma rotina nesse período de tempo. O que eu vou fazer? Eu vou especificar aqui o zero nos minutos. Depois eu vou especificar aqui o zero nas horas. E aqui no caso, no dia dia eu vou colocar dia 1 e vai ser a todo dia da semana ou melhor todo dia do mês e todos os meses e todos os dias da semana não importa e o dia da semana então sempre que for dia primeiro de todo mês é a meia-noite ele vai executar aqui para mim a rotina definindo aqui nesse formato para ficar mais fácil especificar esse tipo de rotina conseguir configurar o cronoscheduler eu tenho aqui dois sites que eu vou deixar aí disponível na plataforma, onde eu consigo configurar de forma mais fácil.

**[02:47]** Eu posso colocar aqui o nosso exemplo aqui, 0.0, aqui no caso 1. Aí vai mostrar para mim toda meia-noite do dia primeiro do mês. E aí eu posso mudar aqui, posso botar, sei lá, dia da semana, no caso, zero, todo domingo. Ou seja, ele vai executar toda meia-noite do primeiro dia do mês e aos sábados. Então, no caso, o zero é o, ou melhor, domingo. O zero aqui é o domingo, sábado, no caso, é seis. E se eu botar aqui o sete, ele também considera o domingo, sábado no caso é 6, né? E se eu botar aqui o 7, ele também considera o domingo, beleza? Então, domingo eu posso botar 0 ou 7. Então, você pode criar a regra por aqui, ou você pode também utilizar o Chrome Tab Generator, onde você configura aqui, ó, que eu vou criar a cada minuto, eu quero todo minuto, todo mês, toda hora, todo dia, e aí eu coloco aqui o comando e eu boto aqui ele para gerar para mim, aí ele vai botar tudo com asterisco.

**[03:56]** Mas, por exemplo, eu quero executar todo domingo às 10 horas da noite, então eu vou colocar aqui, no caso, Sunday e 10 horas da noite então vou colocar aqui no caso é Sunday na e 10 horas da noite colocar aqui dessa forma e aí eu já era aqui coloca o comando né já tá aqui ele vai gerar aqui para mim na o formato aqui no caso botei 10 horas da manhã. Mas no caso aqui, 10 horas da noite, se eu gerar, ele vai botar aqui 22, certo? Então, é dessa forma que eu vou gerar aqui o meu Chrome Scheduler. E aqui eu posso especificar, baseado nisso, o meu Chrome Job. Beleza? Que a gente vai fazer aqui no próximo vídeo.

---

← [Job - Prática Parte 02](../m14-outras-formas-de-deploy/dp06-m14-a06-job-pratica-parte-02.md) · [CronJob - Prática](../m14-outras-formas-de-deploy/dp06-m14-a08-cronjob-pratica.md) →
