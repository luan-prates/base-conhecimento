---
tipo: aula
curso: "Analista de Dados"
disciplina: "Airflow na prática: ETL profissional com containers no Docker Compose"
modulo: "DAGS e Operadores"
aula: 3
titulo: "BranchPythonOperator: fluxo com IF do Airflow"
duracao: "04:34"
status: transcrita
conteudo_id: 69789
video_id: "c8130009-42e4-4eb0-91a1-b5bc19b58972"
temas: []
---

# BranchPythonOperator: fluxo com IF do Airflow

[Analista de Dados](../../00-analista-de-dados.md) › [Airflow na prática: ETL profissional com containers no Docker Compose](../da19-airflow-na-pratica-etl-profissional-com.md) › [DAGS e Operadores](da19-m02-dags-e-operadores.md)

← [DAG com PythonOperator](../m02-dags-e-operadores/da19-m02-a02-dag-com-pythonoperator.md) · [HttpOperator: Consumindo API](../m02-dags-e-operadores/da19-m02-a04-httpoperator-consumindo-api.md) →

Material: <https://drive.google.com/drive/folders/1hOuKIIMroEWOcZDkQPx88vv60ptwtzTl?usp=sharing>

## Transcrição

**[00:00]** Olá, muito bem-vindos novamente a nossa aula. Agora vamos para o terceiro exemplo. Vamos criar mais um arquivo aqui. No terceiro exemplo, a gente vai usar um operador de branching, que é um operador de decisão. Como esse exemplo é muito simples, eu vou ler o código com vocês e explicar o código direto. Ele é bem rápido, tá? É só a gente apresentar esse operador. Então, você tem esse novo operador chamado Branch Python Operator. Ele também vem lá dos operadores do Python e ele funciona da seguinte forma. Eu vou, antes de explicar o código, eu vou querer fazer uma coisa diferente. Eu vou querer mostrar ele visualmente, que é mais interessante do que ver o código. O código é muito bobo, tá? Não teve nenhum erro de importação pelo que eu tô vendo. Então, vamos logo nas DAGs. Vamos ver ele visualmente.

**[00:46]** Visualmente, olha o que ele tá fazendo. Eu tenho um Branch Python Operator, que eu chamei aqui essa task de decidir fluxo. E tem um fluxo 1 e um fluxo 2. Ou seja, uma tarefa que eu poderia fazer, se uma condição for atingida, eu iria para o fluxo 1. Se outra condição for atingida, eu vou para o fluxo 2. Então, aqui eu tenho um poder de decisão, né? Com esse Branch Python Operator. Agora, vamos olhar o código. Parecido com o exemplo 2, eu tenho um ifdeg e eu tenho esse tal agora de Branch Python Operator. E ele tem uma função chamada decidir caminho, tá? Então, a task também se chama decidir caminho. Essa função é uma função que vai decidir qual fluxo ela vai prosseguir.

**[01:33]** E o fluxo que ela vai prosseguir, no caso, é o nome da próxima task. Eu tenho uma task fluxo 1 e uma task fluxo 2, tá? Então, elas testam bem aqui, ó. Python Operator fluxo 1, Python Operator fluxo 2. Então, ele vai usar o comando choice, que é um comando que se você passa uma lista para ele de qualquer coisa, ele retorna um dos elementos aleatoriamente. No caso, é uma lista que tem duas strings. No caso, as duas strings são os nomes das tasks que eu quero escolher. E eu vou escolher aleatoriamente, tá? Mas poderia ser, por exemplo, eu vou para essa task se o servidor responder corretamente. Eu vou para outra task se o servidor não responder. Ou então, se um arquivo está presente, se um arquivo não está presente.

**[02:19]** Se o banco de dados tem o que eu preciso ou se não tem o que eu preciso e por aí vai. Aí, se o fluxo 1 for retornado, o Airflow vai executar esse fluxo aqui, que é a função fluxo 1, que só vai dizer executando o fluxo 1. Vai aparecer no log. Se for o fluxo 2, vai aparecer executando no log, né? Executando o fluxo 2. Então, é só isso, ó. Branch Operator, né? Que vai decidir de acordo com a função callable decidir caminho que tem que retornar o nome da task que ele deve prosseguir o fluxo. E aí, você tem os fluxos com o fluxo, né? Determinado pelas tasks que o fluxo pode seguir. No caso, fluxo 1 ou fluxo 2. E como é que você declara o fluxo, né? É decidir, é o Branch Operator. Aí, ele diz que ele segue para uma lista de possíveis tasks.

**[03:09]** Então, ou é essa aqui ou é essa daqui. E aí, como é que ele vai escolher uma ou outra? Baseado na função decidir caminho. Então, vamos ver isso executando, tá? Eu acho que eu vou tentar executar assim na parte gráfica para ver se fica mais bonitinho para a gente observar. Tá, então tá enfileirado essa daqui. Aí, ele vai decidir executar uma ou outra. Então, ele decidiu executar a 1. E o que aconteceu com a 2? Apareceu a tag skipped, que significa que ela não foi executada. Só isso, ela não falhou, ela não teve sucesso, ela não está enfileirada, ela só não foi executada. Se eu ficar executando várias vezes, ele vai poder passar para o fluxo 2 ou voltar para o fluxo 1, porque é aleatório. É um aleatório que está pegando só o fluxo 1 por enquanto, né?

**[03:55]** Vamos executar de novo para ver se deu sorte. Ah, agora foi. O fluxo 2 e o fluxo 1 deu skip. Então, esse é o Branch Python Operator, que é um operador de branching. Acho que os outros também tem, se eu não me engano, os outros tipos de operador também podem aparecer branching, tá? Mas o que a gente vai usar mesmo vai ser o do Python, tá? Que é o nosso padrão aqui. Então é isso, a gente fica aqui nessa aula. E na próxima, nós vamos ter o último exemplo antes de entrar na tag do Aeroporto e do SkiPool. E nesse próximo exemplo, a gente vai poder lidar com API, né? Pela primeira vez, hein? Vai apresentar também outro operador do Airflow. Então, até a próxima aula. Tchau, tchau!

---

← [DAG com PythonOperator](../m02-dags-e-operadores/da19-m02-a02-dag-com-pythonoperator.md) · [HttpOperator: Consumindo API](../m02-dags-e-operadores/da19-m02-a04-httpoperator-consumindo-api.md) →
