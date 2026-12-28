---
tipo: aula
curso: "Analista de Dados"
disciplina: "Airflow na prática: ETL profissional com containers no Docker Compose"
modulo: "DAGS do Aeroporto de Schiphol"
aula: 8
titulo: "Airlines: Extract"
duracao: "07:16"
status: transcrita
conteudo_id: 69825
video_id: "062474b3-ab0b-4d7e-b61e-c89e15d3cb34"
temas: []
---

# Airlines: Extract

[Analista de Dados](../../00-analista-de-dados.md) › [Airflow na prática: ETL profissional com containers no Docker Compose](../da19-airflow-na-pratica-etl-profissional-com.md) › [DAGS do Aeroporto de Schiphol](da19-m03-dags-do-aeroporto-de-schiphol.md)

← [AircraftTypes: Load](../m03-dags-do-aeroporto-de-schiphol/da19-m03-a07-aircrafttypes-load.md) · [Airlines: Transform e Load](../m03-dags-do-aeroporto-de-schiphol/da19-m03-a09-airlines-transform-e-load.md) →

Material: <https://drive.google.com/drive/folders/1hOuKIIMroEWOcZDkQPx88vv60ptwtzTl?usp=sharing>

## Transcrição

**[00:00]** Olá, muito bem-vindos novamente a nossa aula. Na aula passada a gente conseguiu salvar os dados do Aircraft Types, desse endpoint, e nessa aula vamos aqui no endpoint Airlines, tá certo? Então, aqui no Airlines os dados retornados são esses aqui ó, WIATA, IKO, NVLS e o nome, tá certo? Para a linha aérea, né? Para a linha aérea. Então, nós vamos ter que criar um arquivo novo, né? Chamado Airlines, para esse endpoint, né? Vamos criar uma DAG, então, FROM AIRFLOW IMPORT DAG, então, WITH DAG, com o DAG ID de ESCPOLAIRLINES e o parâmetro padrão, né?

**[00:45]** CACHE UP FALSE, com o DAG, se a gente for utilizar em algum momento. E eu vou fazer o contrário agora, ao invés de começar extraindo os dados, eu vou criar a tabela primeiro. Então, a gente vai ter que importar aquele operador SQL, tá certo? Vamos importar logo esse operador, vai ser FROM AIRFLOW.PROVIDERS.COMMON.SQL.OPERATORS.IMPORT, aliás, OPERATORS SQL IMPORT SQL EXECUTE QUERY OPERATOR, tá? Então, eu vou começar com esse operador para criar a tabela. Vai ser CREATE TABLE, igual a esse operador, vou copiar aqui. E esse operador, eu vou dar uma TASK, né? Para ele, aí o TASK ID para ele, que eu vou chamar de CREATE AIRLINES TABLE, a conexão com o banco de dados, né?

**[01:46]** E o arquivo SQL, que eu ainda vou criar, vai estar dentro da pasta SQL e vai se chamar CREATE TABLE AIRLINES.SQL. Então, eu vou copiar isso aqui e vou, aqui na pasta SQL, criar um novo arquivo SQL. Ok, a gente já sabe quais são os dados, então vamos aqui, né? São 4 dados. Então, a tabela é muito parecida com o que a gente tinha antes. Então, eu vou colar essa tabela aqui, tá? Então, é basicamente o que você tinha antes, ó, CREATE TABLE IF NOT EXISTENT, então cria a tabela se ela não existir. Aí, vai ser a tabela AIRLINES, lá no nosso banco de dados, vai ter que ter um ID primário, os campos que eu preciso, que são caracteres, né? E o nome, que ele chama lá de PUBLIC NAME, mas eu vou transformar pra eles transformarem em NAME. E os parâmetros que tem que ser únicos, combinados, são esses 3 primeiros. E eu vou querer que o IATA e o IKO sejam maiúsculos, tá? Então, é seguindo mais ou menos aquele mesmo esquema.

**[02:48]** É claro, essas coisas, se o parâmetro é único ou não é único, se tem que ser maiúsculo ou não, aí depende de como são os dados. Então, de repente, se eu conversasse com alguém da área, eles, não, esses dados são mais flexíveis e tal, não deveria ser assim, deveria ser assado e tal. Mas aí, por nosso caso, o que a gente vai utilizar vai ser isso. Então, vamos lá no arquivo, AIRLINES, já tá tudo completo. Então, eu acredito que eu possa carregar essa DAG. Então, eu vou puxar a DAG lá para o Airflow, com Airflow DAG SRE Allies. E eu não puxei, ó, salvei só 6. Se não me engano, agora são 7, porque eu não salvei. Olha só que detalhezinho bobo. Mas vamos lá, de novo, deve vir 7, agora 5 e 7, e não 6. Ah, agora sim, 5 e 7.

**[03:36]** Vamos lá no Airflow. Antes disso, antes do Airflow, vamos olhar aqui quais são as tabelas que eu tenho, né. Eu só tenho uma tabela, vou até dar um F5 aqui, ó, um refresh. Eu só tenho uma tabela que é da Aircraft Types. Então, aqui essa parte da DAG, essa tasca que eu vou fazer, vai ser só criar essa tabela. Então, vamos ver como isso se comporta. Então, eu vou colocar aqui como Skip Pool e aparece aqui Airlines. Vamos executar essa DAG e foi executada com sucesso, ok. Vamos aqui no Debeaver e fazer um F5. Ótimo, ele criou a tabela e tá com os campos que eu esperava, certo, tá tudo indo bem. Então, vamos agora para a parte de extração dos dados. Então, aqui no VS Code, vou chamar de Extract. Como a gente fez antes, é um HTTP Operator. A gente vai colocar aqui o import dele direto, tá. Então, HTTP Operator. E esse HTTP Operator, ele vai ter um Task ID, que vai se chamar somente de Extract dentro dessa nossa DAG.

**[04:41]** Ele vai ter uma conexão HTTP, que a gente fez faz algum tempo já, né. Que é a conexão HTTP com o aeroporto de Skip Pool, que é SkipPoolCon. Deve ter colocado nomes mais significativos, tipo SkipPoolHTTPCon e o outro SkipPoolDatabaseCon. Seria mais interessante, tá. Fica a dica aí. O que realmente dá uma confusão. Eu não sei se eu tô conectando com o HTTP, com o site ou com o banco de dados local, tá. Então, era bom que essas descrições das conexões fossem melhores. O Endpoint que eu vou fazer essa extração de dados é o Airlines. Basicamente, só tô configurando as coisas aqui, né. Não tem muito código. O método é o GET. A função de paginação a gente já tem, que é NextPage. Basta eu fazer a importação como eu fiz aqui no AircraftTypes em NextPage.

**[05:37]** Ah, tem essa parte aqui, né. Porque a NextPage tá em outro arquivo. Então, como tá em outro arquivo, eu tenho que fazer isso aqui antes, né. Anexar o caminho. Então, é só copiar e colar mesmo. Ah, tem ImportSys também. ImportOS. Ok, então NextPage tá configurado. E eu vou querer que ele coloque as respostas do HTTP no log. Então, como agora eu tenho mais de uma task, né. Então, eu vou colocar a relação entre elas. Não precisei, né, com uma só task. Mas agora que eu tenho mais de uma, vai ser primeiro o CREATE, depois o EXTRACT. E vamos carregar novamente. CREATE TABLE, depois EXTRACT. Carregou. Vamos aqui na DAG e recarregar. Vou dar um F5 aqui. Ok, tá uma nova versão. Vou executar novamente.

**[06:24]** Lembrando que as ações que a gente tá fazendo são todas manuais, sem reatentativas. A gente vai ver isso mais na frente, que seria a parte de eu dizer que data vai ser executada, de quanto tempo, quantas tentativas e por aí vai. Mas isso é mais lá na frente. É uma parte de configuração final. Ele criou a tabela. Na verdade, já tá criada, né. Ele pulou e tá executando o EXTRACT. Vamos olhar o que tá acontecendo nos logs. Ele tá passando aqui as páginas, ó. Esse endpoint tem um pouco mais de páginas. Ele fez um PUSH no final, então ele já deve ter terminado. Terminou. Vamos olhar o XCOM. Estão aqui os dados. E o esquema de transformação vai ser muito parecido com o esquema de transformação lá do Warcraft Types. Então a gente fica por aí nessa aula. A gente conseguiu criar a tabela. A gente conseguiu fazer a extração dos dados. O que tá faltando basicamente é a transformação e salvar esses dados no banco de dados. Tá certo? Então até a próxima aula. Tchau, tchau.

---

← [AircraftTypes: Load](../m03-dags-do-aeroporto-de-schiphol/da19-m03-a07-aircrafttypes-load.md) · [Airlines: Transform e Load](../m03-dags-do-aeroporto-de-schiphol/da19-m03-a09-airlines-transform-e-load.md) →
