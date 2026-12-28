---
tipo: aula
curso: "Analista de Dados"
disciplina: "Airflow na prática: ETL profissional com containers no Docker Compose"
modulo: "DAGS do Aeroporto de Schiphol"
aula: 6
titulo: "AircraftTypes: Criando Tabela"
duracao: "04:53"
status: transcrita
conteudo_id: 69813
video_id: "fbdeb918-b7f6-4c30-af28-08fa692e6b07"
temas: []
---

# AircraftTypes: Criando Tabela

[Analista de Dados](../../00-analista-de-dados.md) › [Airflow na prática: ETL profissional com containers no Docker Compose](../da19-airflow-na-pratica-etl-profissional-com.md) › [DAGS do Aeroporto de Schiphol](da19-m03-dags-do-aeroporto-de-schiphol.md)

← [Criando Banco de Dados: Schiphol_DB](../m03-dags-do-aeroporto-de-schiphol/da19-m03-a05-criando-banco-de-dados-schiphol-db.md) · [AircraftTypes: Load](../m03-dags-do-aeroporto-de-schiphol/da19-m03-a07-aircrafttypes-load.md) →

Material: <https://drive.google.com/drive/folders/1hOuKIIMroEWOcZDkQPx88vv60ptwtzTl?usp=sharing>

## Transcrição

**[00:00]** Olá, muito bem-vindos novamente a nossa aula. Na aula passada, a gente conseguiu criar o banco de dados dentro do postgresql para os dados do aeroporto do Esquipul. Então agora, vamos começar fazendo a conexão do Airflow com esse banco de dados, para que em seguida possamos criar tabelas. Tabela do AircraftTypes, que é o primeiro endpoint que a gente está implementando, e em seguida salvar esses dados nessa tabela. Então, entrando aqui no Airflow, só uma dica, não salve essa password e senha, porque quando você for em Administração, Conexões, e você for adicionar uma conexão que tenha password e login, ele fica querendo inserir esse login e senha salvos.

**[00:46]** Então, não salve aqui no Airflow, porque isso gera um bug chato. Então, a gente tinha uma conexão já com o postgresql, só que não era com nenhum banco de dados. Então, vamos olhar aqui como é que era a configuração dela. O host era postgres, que condiz com o serviço que está lá no Docker Compose. A senha e login, Airflow, tudo bem, esse precisa de senha e login, porque o banco de dados lá no Docker Compose tem essa senha. Então, a gente vai copiar a porta. E vamos fazer a nossa conexão aqui. Então, vou colocar aqui o nome da conexão, como sendo skipool, db. O tipo da conexão é com postgresql. Descrição vai ser Banco de Dados do Aeroporto de Skipool.

**[01:34]** O host é postgres, login é Airflow, a senha também é Airflow. Vou colocar logo a porta aqui. Aliás, a senha é Airflow, vou colar aqui. Deixa eu ver se eu copiei e colei certo. E a porta é 5432. 5432. Só que o banco de dados eu tenho que especificar agora que é skipool db. Vamos salvar. Verificar aqui que é postgres, está ok. Só verificar se está tudo certo, parece que sim. E agora a gente vai poder criar tabelas dentro dessa base de dados. E colocar dados também lá dentro.

**[02:20]** Então, vamos lá para o VS Code. Então, a gente vai aqui no VS Code e vamos fazer a reserialização. Mas antes disso, vamos verificar se tem algum problema. A gente criou isso aqui novo, está tudo ok. E o SQL geralmente dá mais problema. Está faltando uma vírgula aqui, sempre falta alguma coisa. E vamos fazer a reserialização dele que vai ser Airflow, DAGs, Reserialize. E parece que ocorreu tudo bem. Vamos no Airflow na parte de DAGs. E colocar aqui skipool. E apareceu Aircraft Types. E vamos executar essa DAG e ver o que acontece. Bom, ocorreu um erro, provavelmente digitação.

**[03:06]** Vou apostar no SQL. Não é apept, é aper. Eu falei aper e digitei apept. Vamos lá. Erro de digitação. Eu erro muito em digitação no SQL. E o pior é que o VS Code ajuda. Mudou de cor. Vamos salvar, reserializar. É coisa de desenvolvimento mesmo. Erra uma vírgula, erra uma palavra. Vamos verificar se ele mudou de versão. Beleza. Eu já tinha apagado essa DAG antes, por isso ele só está na versão 2. A sua pode ser que esteja na 4, 5 ou 6. Vamos executar. Erro de digitação. Vamos ver se aparece outro erro de digitação. Ok, foi o Create Aircraft Type. Ele criou a tabela.

**[03:51]** A gente já sabe que o Extract e o Transformer funcionam corretamente. Agora é saber se a tabela foi criada. Lembre-se, ele não está fazendo load. Não está salvando nada. Vamos lá no BVDB. Clicar aqui na tabelas. Pedi para atualizar. Vamos aqui no banco de dados. Botão direito. Refresh. E apareceu a tabela Aircraft Types. Vamos ver como é que é essa tabela. As colunas dela estão aqui. O ID, como a gente esperava. Serial. E também. Varchar 8. E a descrição. A partir daqui a gente já pode salvar dados nessa tabela. Mas aí a gente continua na próxima aula fazendo isso.

**[04:37]** A gente já para aqui. Já conseguimos criar o nosso banco de dados. Específico para o Aeroporto de Esquipul. Já conseguimos criar tabelas dentro dele. Desse banco de dados. E agora é só colocar os dados que foram feitos. A extração e a transformação. Até a próxima aula. Tchau, tchau.

---

← [Criando Banco de Dados: Schiphol_DB](../m03-dags-do-aeroporto-de-schiphol/da19-m03-a05-criando-banco-de-dados-schiphol-db.md) · [AircraftTypes: Load](../m03-dags-do-aeroporto-de-schiphol/da19-m03-a07-aircrafttypes-load.md) →
