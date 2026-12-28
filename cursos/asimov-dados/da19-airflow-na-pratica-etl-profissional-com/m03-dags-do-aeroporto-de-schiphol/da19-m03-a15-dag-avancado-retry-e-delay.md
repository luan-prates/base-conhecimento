---
tipo: aula
curso: "Analista de Dados"
disciplina: "Airflow na prática: ETL profissional com containers no Docker Compose"
modulo: "DAGS do Aeroporto de Schiphol"
aula: 15
titulo: "DAG Avançado: Retry e Delay"
duracao: "06:26"
status: transcrita
conteudo_id: 69832
video_id: "b46769bc-f423-4b5c-b41c-e8892443a8a2"
temas: []
---

# DAG Avançado: Retry e Delay

[Analista de Dados](../../00-analista-de-dados.md) › [Airflow na prática: ETL profissional com containers no Docker Compose](../da19-airflow-na-pratica-etl-profissional-com.md) › [DAGS do Aeroporto de Schiphol](da19-m03-dags-do-aeroporto-de-schiphol.md)

← [DAG Avançado: Ajustando Schedule](../m03-dags-do-aeroporto-de-schiphol/da19-m03-a14-dag-avancado-ajustando-schedule.md)

Material: <https://drive.google.com/drive/folders/1hOuKIIMroEWOcZDkQPx88vv60ptwtzTl?usp=sharing>

## Transcrição

**[00:00]** Olá, muito bem-vindos novamente a nossa aula e agora vamos fazer a parte de que a DEG vai poder retentar as suas tasks. Para isso, você vai colocar aqui default args, aí o número de tentativas é um dicionário, então o número de tentativas 3 e o delay entre as tentativas eu vou fazer com uma duração de 60 segundos. Para isso, eu preciso importar esse duration aqui do Pendulum, e agora o que vai acontecer é quando executar essa DEG, se ela for interrompida, alguma task dela, na verdade foi interrompida, ela vai poder tentar essa task 3 vezes. Então, eles são parâmetros passados para todas as tasks, 3 vezes e entre as tentativas vai demorar aí uns 60 segundos.

**[00:45]** Então, a gente vai fazer o seguinte para simular isso, eu vou primeiro deletar o AircraftTypes para zerar tudo, vou mudar a data baseada na data atual, vou botar aqui date para a gente ver no horário UTC 19h27, então vou colocar aqui 19h29 para começar para dar tempo, vou salvar, vou carregar, ok, tudo carregado. Vou lá no Airflow, no AircraftTypes, eu vou verificar como é que ele está, ele já rodou algumas vezes, então eu não vou deletar ele não, eu vou deixar ele assim mesmo, ele já sabe que rodou duas vezes, eu estava fazendo alguns experimentos com ele, rodou duas vezes, então ele vai rodar agora a próxima vez às 16h29 no meu horário, que são agora 16h28, então é só a gente esperar um pouquinho e ele vai começar a rodar.

**[01:35]** Só que para isso eu vou já eliminar a conexão de internet da minha máquina virtual, é lá embaixo na janela da máquina virtual uma janelinha que parece dois monitores um do lado do outro, acabou a internet. Então quando ele começar a execução eu vou logo no extract e observar o log, a gente vai observar os logs e vai ver que ele vai tentar carregar e não vai conseguir, e aí ele vai para a próxima tentativa e para a próxima tentativa, ele tem algumas tentativas, aí a gente reativa a internet e vê que ele completa com sucesso. O Create Aircraft Table, que é a primeira task, vai completar sem nenhum problema, mas as outras não. Bom, já deu o horário, 16h29, eu dei um atualizado aqui para ele poder me mostrar, ele não estava mostrando, deixa eu dar um F5. Vamos aqui em extract, instâncias, é a última que está rodando aí em execução, e já deu um warning aqui que alguma coisa falhou, já deu um warning, aí o que eu vou fazer?

**[02:28]** Vou conectar a internet de novo, vai aparecer conexão e ele está dizendo aqui pronto para tentar novamente, ele espera entre as tentativas, está aqui tentativas 1 e 2, ele já vai para a tentativa 3, reconectou a internet, é uma coisa que tem que ser rápido, ou então botar de uma maneira que a gente não tem que esperar muito. Mas aí já foram duas tentativas, quando ele está amarelinho, ele está esperando para a próxima tentativa, e aqui já está, erro, ele quebra a task, agora a task vai retentar de acordo com aqueles parâmetros padrões que a gente passou, delay de 60 segundos e 3 tentativas, vamos esperar um pouquinho que já começa. Bom, ele começou a executar a nova tentativa, a número 3, e ele está seguindo as páginas, são só 16 páginas, então é rapidinho, pronto, ele terminou as 16 páginas, deu um ok na terceira tentativa, e aí terminou toda a execução.

**[03:20]** Aí lembrando que isso é legal para caramba, ele pode tentar mesmo se falhar a conexão, e isso não dava certo no Chrome, a gente teria que fazer isso no Python puro para tentar dar certo. Só que esses parâmetros aqui pessoal, eles são para todas as tasks, então algumas tasks não vão retentar, como por exemplo criar uma tabela, ou cria ou não cria, retentar não vai adiantar. Agora, operador HTTP, aí pode ser, só que o operador HTTP, se você olhar na documentação, tem coisas que você pode refinar, como timeout, ele tem também os parâmetros dele de retentar, só ele, você pode ter esses parâmetros de tentativa também para os operadores individualmente, mas como as DAGs geralmente engasgam nos operadores HTTP, se você passar como parâmetro default para a DAG em si, quem vai engasgar vai ser o operador HTTP sempre, muito difícil de ser, se a DAG já funcionou alguma vez, muito difícil de ser alguma coisa relacionada ao SQL, ou criação de arquivos, ou coisa desse tipo, mas o HTTP é uma coisa muito fácil de acontecer, porque a internet pode dar um soluço.

**[04:28]** Então a gente fica por aí no nosso curso, a gente conseguiu ver desde o começo como o Airflow funciona, a gente conseguiu ver como criar DAGs simples, com exemplos, depois passar tudo que a gente tinha lá do aeroporto de Schipul nas DAGs básicas para essa DAG com o Airflow, a gente entendeu o mecanismo como o Docker Compose está trabalhando para levantar todos os serviços para a gente, e também agora a gente viu as vantagens, algumas delas tem outras vantagens do Airflow, porque você pode tentar as coisas mais vezes, você pode ter um controle maior, você pode ter um log, e ainda tem coisas mais avançadas como por exemplo, que usuários tem permissão para executar, que usuários não tem permissão para executar e coisas do tipo.

**[05:13]** Como eu disse lá nas primeiras aulas, o Airflow é um mundo, então eu sugiro que você explore o manual e tente outros exemplos, e onde que você carrega os exemplos? Eu prometi isso em alguma aula, vamos aqui rapidinho, aqui no DiveContainer, vamos abrir localmente e vamos aqui no Compose, lá no começo das configurações eu coloquei como false para carregar os exemplos, está bem aqui, Airflow, Core, Load, Exemplos, eu coloquei false. Se você quiser explorar os exemplos, basta colocar isso aqui como True, entre aspas simples, e baixar os serviços com Docker Compose Down, e depois levantar os serviços com Docker Compose Up, espaço menos D, e aí vai carregar todos os exemplos, a desvantagem é que vai ficar misturado com as DAGs que você tem, as 4 exemplos e as dos 4 endpoints que a gente implementou.

**[06:03]** Espero que você tenha gostado aqui do projeto, foi um tanto longo, eu sei, mas um projeto desse nível, ele é um tanto complexo, e eu tive que quebrar os detalhes em pequenas partes, e você progredita aos poucos, então acabou tendo um número de aulas um pouco mais extenso do que seria em um projeto, então a gente fica por aí, e até o próximo projeto ou o próximo curso, tchau, tchau.

---

← [DAG Avançado: Ajustando Schedule](../m03-dags-do-aeroporto-de-schiphol/da19-m03-a14-dag-avancado-ajustando-schedule.md)
