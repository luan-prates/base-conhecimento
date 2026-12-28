---
tipo: aula
curso: "Analista de Dados"
disciplina: "Conceitos de engenharia de dados"
modulo: "Conceitos essenciais"
aula: 3
titulo: "As ferramentas dos engenheiros de dados que você também pode aprender"
duracao: "05:46"
status: transcrita
conteudo_id: 63883
video_id: "c593f731-248f-4a64-b6d6-d90ac6421caa"
temas: []
---

# As ferramentas dos engenheiros de dados que você também pode aprender

[Analista de Dados](../../00-analista-de-dados.md) › [Conceitos de engenharia de dados](../da14-conceitos-de-engenharia-de-dados.md) › [Conceitos essenciais](da14-m02-conceitos-essenciais.md)

← [Data Lake ou Data Warehouse? O que empresas usam (e por quê)](../m02-conceitos-essenciais/da14-m02-a02-data-lake-ou-data-warehouse-o-que-empresas-usam-e.md) · [Quiz – Conceitos essenciais](../m02-conceitos-essenciais/da14-m02-a04-quiz-conceitos-essenciais.md) →

Material: <https://drive.google.com/file/d/1yAIr-tPxsDI3Asu1gOCBNrUB4ivHDV3_/view?usp=drive_link>

## Transcrição

**[00:00]** Nessa aula aqui, eu vou te mostrar as principais ferramentas utilizadas pelos engenheiros de dados no seu dia a dia, nas suas rotinas. Vou começar falando sobre as ferramentas que são utilizadas de forma offline, localmente ou dentro de algum servidor a que você tem acesso. O primeiro tipo de ferramenta são os bancos de dados. Eles são a forma mais tradicional, mais canônica para se armazenar um grande volume de dados. E tem dois principais sub-tipos de bancos de dados. Os bancos de dados relacionais, também conhecidos como SQL, e os bancos de dados não relacionais, também conhecidos como NoSQL. Qual é a diferença? Os bancos de dados relacionais possuem uma estrutura rígida, então eles já tem, por exemplo, nomes de colunas pré-definidos. Se tiver um campo para nome e um campo para sobrenome, então todos os itens que forem armazenados nesse banco vão ter que possuir nome e sobrenome, mesmo que seja um valor nulo.

**[00:54]** Um banco de dados NoSQL é muito mais flexível, os dados podem estar armazenados essencialmente de qualquer forma, não importa se um dado é de um jeito, se o outro é do outro, a gente consegue jogar os dados lá dentro. Isso é mais flexível, é um pouco mais fácil de trabalhar, mas por outro lado, a gente tem o problema de que pode ficar difícil organizar os dados lá dentro, justamente porque eles não têm uma organização intrínseca, por assim dizer. E dependendo do nível dessa desorganização, isso pode levar a uma menor performance na hora de fazer uma busca nesse banco de dados. Alguns bancos de dados muito comuns, que vocês vão ver aqui ao longo da trilha, é o PostgreSQL e o SQLite. E um outro banco NoSQL, que é muito utilizado, principalmente para armazenar dados na internet, é o MongoDB. Em seguida, a gente tem algumas tecnologias que ajudam no processamento dos dados.

**[01:43]** Aqui a gente pode mencionar o Apache Airflow, que consegue fazer uma coordenação de fluxos de dados. Em outras palavras, ele define o que vai rodar e quando vai rodar, quando vai ser feita uma atualização, quando um dado vai ser limpo, quando um dado vai ser baixado de algum lugar e assim por diante. Isso garante que todos os dados vão ser capturados e processados na ordem certa e no momento certo. A gente tem também o Apache Spark, que é uma ferramenta com foco em processamento de grandes volumes de dados e tem uma ótima integração com o Python. E a gente pode mencionar também o Apache Hadoop, que é uma outra ferramenta de Big Data, provavelmente a mais antiga delas e que ainda continua bastante relevante. Bom, quando a gente fala de linguagens de programação, tem duas que se destacam. Em primeiro lugar, a gente tem o Python, que é o nosso queridinho aqui das Imóveis Academy.

**[02:31]** Além de integrar com todos os bancos de dados e ferramentas que eu mencionei aqui, o Python permite que a gente crie um tipo de cola que consegue unir sistemas diferentes. Então, mesmo que eles não integrem automaticamente um sistema com outro, eu consigo usar Python para fazer o meio campo. E se a gente for pensar lá no nosso pipeline de renda de dados, é como se Python conseguisse remendar e juntar porções diferentes para formar um fluxo único. A gente tem também o SQL, que é uma linguagem de consulta para bancos de dados. Então, se a gente quiser conversar com um banco de dados, fazer algum tipo de consulta ou busca nele, a gente vai precisar saber um pouquinho de SQL. Dito isso, para praticamente todas as coisas que a gente vai ver aqui na trilha, a gente vai conseguir utilizar Python para fazer essa interação diretamente. Bom, tudo isso que eu mencionei até aqui consegue rodar diretamente no teu computador localmente, claro, dado que ele tem um hardware para processar uma grande quantidade de dados, mas tudo pode ser instalado e rodado localmente.

**[03:27]** Agora eu vou mencionar algumas ferramentas e serviços que funcionam exclusivamente pela internet. Utilizar um sistema, um serviço da web, significa que a gente perde menos tempo fazendo uma configuração, e a gente ganha um pouco mais de escalabilidade, porque é só a gente pagar um pouquinho a mais que a gente consegue acesso a mais hardware. Por outro lado, embora esse tipo de serviço possa começar bem barato, ou em alguns casos até de graça, conforme a gente vai crescendo o sistema e começa a crescer a nossa demanda, esses preços podem passar do preço que seria em ter isso tudo rodando localmente. É um velho equilíbrio entre preço e comodidade. Para armazenamento, para ser utilizado como um data lake, eu posso mencionar aqui Amazon S3, Google Cloud Storage e o Azure Blob Storage também. Claro que existem outros, mas esses são alguns dos mais famosos.

**[04:13]** Para a parte de processamento de dados, tem ferramentas como AWS Glue, Google Dataflow e o Azure Data Factory. Todas essas podem ser utilizadas ali para ajudar em alguns processos da parte de ETL automaticamente. Já serviços como o Google BigQuery, Amazon Redshift, Snowflake, podem funcionar muito bem como data warehouse, onde os dados ficam um pouco mais organizados e mais estruturados, permitindo acesso de outras pessoas através do serviço online. E para montar pipelines de dados, para conseguir configurar alguns scripts de Python para rodar em momento certo, por exemplo, a gente pode usar ferramentas como Prefect, Google Cloud Composer ou AWS Step Functions. Mas calma galera, eu sei que eu estou falando aqui um monte de nome para vocês, boa parte deles talvez vocês nunca tenham ouvido falar antes, mas não se assustem.

**[05:01]** Tu não vai precisar, na verdade, tu não deve tentar aprender todas elas de uma vez. A gente vai pegando algumas delas ao longo da trilha, conforme forem necessárias, conforme fizerem sentido dentro da evolução natural dos conhecimentos. O importante aqui, nesse momento, é entender que para cada uma das tarefas, cada uma das etapas de engenharia de dados, a gente vai ter algumas ferramentas para nos ajudar. Algumas delas podem rodar localmente no nosso computador ou no servidor da empresa, algumas delas a gente pode rodar em nuvem e acessar através de um site ou algum tipo de serviço. Então, saber isso, conseguir entender esse conceito, é mais do que o suficiente para esse momento da trilha. E falando na trilha, antes da gente partir para a ação, eu quero ainda explicar um pouquinho como essa trilha aqui está estruturada. Então, vamos lá!

---

← [Data Lake ou Data Warehouse? O que empresas usam (e por quê)](../m02-conceitos-essenciais/da14-m02-a02-data-lake-ou-data-warehouse-o-que-empresas-usam-e.md) · [Quiz – Conceitos essenciais](../m02-conceitos-essenciais/da14-m02-a04-quiz-conceitos-essenciais.md) →
