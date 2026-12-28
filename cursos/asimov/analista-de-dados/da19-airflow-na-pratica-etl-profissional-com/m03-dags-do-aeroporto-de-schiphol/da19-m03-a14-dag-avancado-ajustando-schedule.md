---
tipo: aula
curso: "Analista de Dados"
disciplina: "Airflow na prática: ETL profissional com containers no Docker Compose"
modulo: "DAGS do Aeroporto de Schiphol"
aula: 14
titulo: "DAG Avançado: Ajustando Schedule"
duracao: "04:36"
status: transcrita
conteudo_id: 69831
video_id: "84e4c6b1-40d4-4c46-be06-ce12691c34a2"
temas: []
---

# DAG Avançado: Ajustando Schedule

[Analista de Dados](../../00-analista-de-dados.md) › [Airflow na prática: ETL profissional com containers no Docker Compose](../da19-airflow-na-pratica-etl-profissional-com.md) › [DAGS do Aeroporto de Schiphol](da19-m03-dags-do-aeroporto-de-schiphol.md)

← [Flights: ETL Completo](../m03-dags-do-aeroporto-de-schiphol/da19-m03-a13-flights-etl-completo.md) · [DAG Avançado: Retry e Delay](../m03-dags-do-aeroporto-de-schiphol/da19-m03-a15-dag-avancado-retry-e-delay.md) →

Material: <https://drive.google.com/drive/folders/1hOuKIIMroEWOcZDkQPx88vv60ptwtzTl?usp=sharing>

## Transcrição

**[00:00]** Olá, muito bem-vindos novamente a nossa aula. Como prometido, agora vamos entrar em detalhes da DAG quanto à questão de despertador, despertar sozinha sem você ter que executar manualmente. Quando você coloca o seu mouse aqui em cima da palavra DAG, aparecem os vários parâmetros que ela tem. Ela tem, por exemplo, o parâmetro startDate, que diz a partir de que data essa regra vai estar valendo. Então, para isso, a gente vai usar o dateTime. Então, vamos importar de uma biblioteca chamada Pendulum, que já está presente aqui no Airflow. Vamos importar o dateTime. E aí eu posso dizer que ela vai valer a partir de hoje, essa regra. dateTime hoje, no meu calendário aqui, é 13 de novembro de 2025. Aí você pode adaptar de acordo com a sua necessidade e sua data de execução.

**[00:49]** Então, o ano, year, 2025, month, mês, 11, e day, dia, né? 13. Vou colocar aqui a vírgula. Só que eu vou querer o Schedule Interval, ou melhor, Schedule, né? Que é um intervalo em que eu quero que as coisas aconteçam. Então, eu quero que aconteça, por exemplo, agora são 15 horas e 52 minutos. Eu quero que aconteça todo dia às 15 horas e 50 e alguma coisa minutos. Então, vamos fazer isso. Vamos aqui num site chamado CronTab Guru, para gerar uma regra parecida com aquele esquema lá do CronTab, tá? Então, vai ser aqui tudo asterisco primeiro, 5 asteriscos. Aí aqui é minuto e aqui é hora. Então, se fosse todo minuto passado das 15 horas seria assim, e assim seria 15 horas exatas, né?

**[01:40]** No caso, eu vou querer colocar 15 horas e 55 minutos, que já está bem pertinho desse horário. Então, vou copiar isso, vou colocar aqui no meu Schedule, às 15 horas e 55 minutos. Eu vou lá no Airflow e vou apagar o Skip Aircraft Types, só para garantir que as configurações vão estar todas zeradas. E vou fazer ele ler a partir do Airflow Decks Racer Allies, ok? Ele leu. Se eu colocar aqui, então, Aircraft. Ele está dizendo aqui que é às 12h55. Então, tem alguma coisa errada, porque eu quis colocar 15 horas, mas ele está dizendo aqui às 12h55. Isso acontece porque o tempo que eu estou utilizando é diferente do tempo que o Airflow está utilizando.

**[02:27]** O Airflow está utilizando provavelmente o TC e eu estou usando a minha hora local. Então, o que a gente vai fazer? Lá no terminal, eu vou colocar Date, para saber que horas são. Apesar daqui do meu relógio dizer 15h54, no dele aqui é 18h54. Então, se eu quisesse que fosse às 15 horas e 55 minutos, eu teria que adiantar 3 horas. Então, ele teria que ser 18 horas e 55 minutos. Eu vou botar 56, porque está bem perto. Então, tem esse problema de fuso horário. Tudo funciona no Airflow como o TC, que é o horário padrão. Que é 3 horas à frente do nosso horário. Aqui é 15, lá é 18. Ok, carreguei novamente. Vou fazer um recarregamento aqui também.

**[03:12]** Aí, ele está dizendo agora que é às 15h56. Falta menos de 2 minutos. Mas aqui, no agendamento, eu coloquei 18h56, porque tem a diferença de 3 horas. Então, vamos clicar aqui na DAG. Ela não tem nenhuma execução. E a gente vai esperar mais um minutinho e vai entrar a execução dela. Então, vamos esperar mais um minuto e vai dar certo. Faltou só uma coisa. Ativar ela aqui. Vamos ativar. Ela deve estar ativada. E já, já ela vai começar a execução. Está faltando menos de um minuto. Bom, mudou para 15h56. E ela sozinha já está fazendo a execução para esse horário. Então, ela tem um agendamento hoje, né? Ela está fazendo o extract, demora um pouquinho.

**[03:57]** Agora está fazendo a transforma, fez o load. Então, ele faz tudo o que a gente esperava. E ela já tem agendamento para o próximo dia, que é 14h às 15h56 para o meu fuso horário. Que eu estou vendo aqui pelo navegador, né? O navegador conserta o fuso horário para o meu fuso horário. Mas, na verdade, em UTC é 18h56. Então, você tem que ter isso em mente quando for fazer esses ajustes. Então, até aqui é como o Chrome. Aí, na próxima aula, a gente vai ver como fazer ele repetir as coisas quando começarem a dar errado. Por exemplo, a internet cair. Que eu vou provocar isso na próxima aula, tá bom? Então, até lá. Tchau, tchau.

---

← [Flights: ETL Completo](../m03-dags-do-aeroporto-de-schiphol/da19-m03-a13-flights-etl-completo.md) · [DAG Avançado: Retry e Delay](../m03-dags-do-aeroporto-de-schiphol/da19-m03-a15-dag-avancado-retry-e-delay.md) →
