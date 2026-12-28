---
tipo: aula
curso: "Analista de Dados"
disciplina: "Airflow na prática: ETL profissional com containers no Docker Compose"
modulo: "DAGS do Aeroporto de Schiphol"
aula: 1
titulo: "Aeroporto de Schiphol: Revendo Endpoints"
duracao: "05:55"
status: transcrita
conteudo_id: 69792
video_id: "21ec2c28-698f-4631-a477-92df6a7a280e"
temas: []
---

# Aeroporto de Schiphol: Revendo Endpoints

[Analista de Dados](../../00-analista-de-dados.md) › [Airflow na prática: ETL profissional com containers no Docker Compose](../da19-airflow-na-pratica-etl-profissional-com.md) › [DAGS do Aeroporto de Schiphol](da19-m03-dags-do-aeroporto-de-schiphol.md)

← [HttpOperator: Consumindo API](../m02-dags-e-operadores/da19-m02-a04-httpoperator-consumindo-api.md) · [AircraftTypes: Extract e Paginação](../m03-dags-do-aeroporto-de-schiphol/da19-m03-a02-aircrafttypes-extract-e-paginacao.md) →

Material: <https://drive.google.com/drive/folders/1hOuKIIMroEWOcZDkQPx88vv60ptwtzTl?usp=sharing>

## Transcrição

**[00:00]** Olá, muito bem-vindos novamente a nossa aula e comprometido, agora vamos começar a entender como construir um ADEG para o API do aeroporto de Skipool. Eu já estou logado aqui no meu dashboard do aeroporto de Skipool. Se você não lembra como fazer o seu login aqui no dashboard, basta você ir no nosso curso sobre o API do aeroporto de Skipool. Eu já estou aqui no dashboard, a gente tem as nossas chaves de API que a gente vai usar depois, mas eu estou mais interessado agora na documentação, para a gente relembrar os endpoints que a gente tem. Então aqui nós temos endpoints, flights que retornam um voo de acordo com a ID, flights simplesmente que retornam todos os voos, airlines que retornam as linhas aéreas, pode ser linhas aéreas por identificação, aircraft types são os tipos de aeronave, destinations são os destinos.

**[00:59]** Só que eu não estou interessado nesses que precisam de ID, eu vou querer somente para salvar no banco de dados, os voos, as linhas aéreas, os tipos de aviões e aeronaves e os destinos, isso tudo vai ser salvo em um banco de dados SQL, um banco de dados PostgreSQL. E aí a gente vai poder acessar esses dados desse ETL, usando o debiver, então o propósito do projeto de certa forma é você ter uma duplicada dos dados que estão lá na API para acesso local, para que você possa fazer vários acessos e não se preocupar com o tempo de resposta da API. Então vamos pegar aqui por exemplo o airlines e ver qual é a cara dele, então um exemplo do esquema é, a gente espera que venha um Jason, ele tem um campo airlines em uma página, e retorna uma lista de valores, só que cada página é isso daqui, a gente vai ter que entender novamente como é aquele esquema de paginação.

**[02:08]** E então existe a necessidade, se eu quero todas as linhas aéreas, eu juntar todas as listas de todas as páginas, então tem um esquema que eu vou ter que fazer a transformação de dados, como ocorreu lá no curso sobre API do Aeroporto de Esquipul, sobre ETL, e eu vou ter que juntar todas as listas de todas as páginas em um grande listão para poder fazer o processamento e colocar dentro do banco de dados, então é mais ou menos dessa maneira que vai funcionar. E como a gente já fez a maior parte desse código, a gente vai fazer uma adaptação, a gente vai pegar o código que era lá do projeto do Aeroporto de Esquipul, o ETL, e puxar esse código para cá e a gente vai copiar as partes que interessam e fazer as modificações adequadas, por exemplo, todo o problema de paginação a gente vai ter que fazer uma adequação, e também a questão de salvar os dados, a gente salvava os dados antes num arquivo CSV, a gente vai salvar os dados no banco de dados PostgreSQL, então vai ter que ter uma certa adaptação.

**[03:11]** Só para relembrar o esquema de paginação, vamos ver se eu acho aqui na documentação, a paginação ocorre da seguinte forma, dentro dos cabeçalhos da primeira requisição que você faz na API, ela retorna um tal de link, vai ter um campo chamado link, aí esse campo ele vem com links para a próxima página da API, aí tem essa identificação, chama next, a próxima página, e para a última página da API, last, também pode ter os intermediários, que seria, você está no meio do caminho, você já pegou algumas páginas, então ele tem uma referência para a primeira página, que é esse link que vai ter aqui, ele tem uma referência para a página anterior, que é esse link aqui, é previous né, a página anterior, e para a próxima página, next, aí seria essa, e para a última página, e quando você chega na última página, aí você só tem referência para a página anterior e para a primeira página, que é first.

**[04:20]** Então é isso, a gente vai utilizar esse mesmo esquema lá no Airflow, além disso, o cabeçalho deve ter o Accept, a Application JSON, para dizer que você está aceitando um arquivo JSON, o ID do aplicativo que você está desenvolvendo, que está lendo o Aeroporto de Skipool, e a PPKey, que é a chave, e também a versão desse recurso, que é do Aeroporto de Skipool. Você tem que mandar isso aqui em todas as requisições, e a gente vai fazer isso usando aquele esquema de conexões do Airflow, ao invés de eu colocar isso aqui dentro do Python, salvando em variável de ambiente, num arquivo .env, e por aí vai, não, eu vou colocar isso dentro do Airflow, naquela parte administrativa de conexões, tá, e aí tendo esses dados aqui prontos, eu vou usar essa conexão para o Aeroporto de Skipool, essa conexão que vai estar sendo criada lá dentro do Airflow, e aí eu posso usar dentro do meu código Python na minha DAG, tá certo?

**[05:24]** Então vai ser esse o esquema, a gente vai reaproveitar o código, mas as coisas vão ser diferentes, porque a gente está dando um upgrade, né, antes a gente tinha um ETL manual, que não usava uma ferramenta mais moderna como o Airflow, e a gente estava salvando somente num arquivo CSV, e agora a gente vai salvar isso em um banco de dados, tá, um banco de dados PostgreSQL, então a gente fica por aqui nessa aula, e na próxima aula vamos colocar esses dados de cabeçalho e criar a conexão lá no Airflow, até a próxima aula, tchau, tchau!

---

← [HttpOperator: Consumindo API](../m02-dags-e-operadores/da19-m02-a04-httpoperator-consumindo-api.md) · [AircraftTypes: Extract e Paginação](../m03-dags-do-aeroporto-de-schiphol/da19-m03-a02-aircrafttypes-extract-e-paginacao.md) →
