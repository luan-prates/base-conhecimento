---
tipo: aula
curso: "Analista de Dados"
disciplina: "Airflow na prática: ETL profissional com containers no Docker Compose"
modulo: "DAGS do Aeroporto de Schiphol"
aula: 10
titulo: "Destinations: Extract"
duracao: "04:18"
status: transcrita
conteudo_id: 69827
video_id: "9708084f-e787-4be6-83e9-8a7d843a711d"
temas: []
---

# Destinations: Extract

[Analista de Dados](../../00-analista-de-dados.md) › [Airflow na prática: ETL profissional com containers no Docker Compose](../da19-airflow-na-pratica-etl-profissional-com.md) › [DAGS do Aeroporto de Schiphol](da19-m03-dags-do-aeroporto-de-schiphol.md)

← [Airlines: Transform e Load](../m03-dags-do-aeroporto-de-schiphol/da19-m03-a09-airlines-transform-e-load.md) · [Destinations: Transform e Load](../m03-dags-do-aeroporto-de-schiphol/da19-m03-a11-destinations-transform-e-load.md) →

Material: <https://drive.google.com/drive/folders/1hOuKIIMroEWOcZDkQPx88vv60ptwtzTl?usp=sharing>

## Transcrição

**[00:00]** Olá, muito bem-vindos novamente a nossa aula. O que nós vamos fazer agora é a parte de Destinations, então vamos correr aqui logo para criar o arquivo destinations.py e vamos começar com a parte da DAG, então vamos importar a classe DAG, nada muito diferente do que a gente tinha antes, só mudamos aqui o nome da DAG e vamos começar com a parte de criar a tabela. Não diferente do que a gente tinha para os outros dois endpoints, você vai precisar desse operador sql, vai precisar do nome da task, o banco de dados e um arquivo sql. Então vamos pegar isso aqui, criar logo o arquivo sql, esse código segue o que está lá no aeroporto de skipool, tem algum nome, país, cidade, iata, veja só se o iata é maiúsculo. Então aqui no aeroporto de skipool a gente consegue ver que o esquema é cidade, país, iata e um tal de public name. A gente vai fazer uma transformação e pegar só a parte em inglês e chamar de name, como a gente fez lá no ETL básico. Então salvo aqui e vamos em destinations somente importar esse operador, importado o operador vamos importar essa DAG dentro do Airflow, ok, parece que não tem nenhum problema, então no Airflow vamos procurar por destinations, está aqui, eu já tinha feito algumas execuções em algum outro momento com essa DAG, então vamos executar agora, mas eu sei que não tem a tabela que eu apaguei em algum momento, vamos verificar aqui, a tabela não tem, só tem aircraft types e airlines, vamos executar, ela deve criar a tabela né, executou normalmente e agora vamos atualizar e apareceu a tabela destinations, tá ok. Então criada a tabela

**[01:45]** agora nós podemos fazer a parte de extração dos dados, a parte de extração dos dados é muito parecido com o que a gente tinha antes tá, então fica um pouco repetido, por isso que eu estou colando o código, a gente vai passar os dias e dias digitando. Então basicamente é um operador HTTP Operator, a testa de extract, a conexão com o API do aeroporto Skipool, o endpoint é destinations, o método GET, o método de paginação e eu quero logar os resultados para ver lá dentro do Airflow, nos logs. Vamos fazer as importações primeiro do HTTP Operator, as importações que a gente já fez mil vezes né, então está aqui a importação do HTTP Operator e vamos fazer a importação do next page, parecido com o que tinha aqui em airlines, então ad airlines, então vou copiar daqui, tem que ser depois do sys né, então colando aqui né, só falta importar o sys e os, ok, tendo feito isso nós já podemos importar para dentro do Airflow a DAG com Airflow DAG Reset Airlines, vamos lá no Airflow, apareceu o extract né, vamos executar, ah, tá faltando uma ligação ó, você vê que no desenho não tem ligação né, vamos aqui de novo e colocar create table e aí eu vou executar depois o extract, aí sim, quando não tem nenhuma né, ele pega a primeira task que ele vê e executa, mas a partir de duas eu tenho que colocar a relação entre elas, para poder dar sequência né, o fluxo da DAG, então reimportando, vamos lá no Airflow e recarregar isso aqui, dar

**[03:28]** uma atualização na página, vai aparecer agora a linha dizendo que elas se conectam, essas tasks, vamos executar, a gente já criou a tabela, então ela vai, passa rápido e agora a parte de extração, vamos ver o log, não aqui, dentro da task, tá extraindo as páginas, vai demorar um pouquinho só, bom, como você pode observar ó, ele demorou um bocado tá, para terminar o extract, mas eu tenho aqui 480 alguma coisa, páginas, bastante coisa, vamos ver aqui no Xcom, Return Valley, tá ok, tá aqui 487 itens tá, então a gente fica por aqui, na próxima aula vamos fazer a parte de transformação desses dados e salvar os dados finalmente na base de dados, no post que eles querem, então até a próxima aula, tchau tchau.

---

← [Airlines: Transform e Load](../m03-dags-do-aeroporto-de-schiphol/da19-m03-a09-airlines-transform-e-load.md) · [Destinations: Transform e Load](../m03-dags-do-aeroporto-de-schiphol/da19-m03-a11-destinations-transform-e-load.md) →
