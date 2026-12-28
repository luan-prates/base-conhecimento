---
tipo: aula
curso: "Analista de Dados"
disciplina: "Conceitos de engenharia de dados"
modulo: "Conceitos essenciais"
aula: 1
titulo: "ETL e o pipeline de dados – como os dados chegam até os analistas"
duracao: "04:07"
status: transcrita
conteudo_id: 63881
video_id: "9310827d-0a5a-4751-9312-c98b90147f27"
temas: []
---

# ETL e o pipeline de dados – como os dados chegam até os analistas

[Analista de Dados](../../00-analista-de-dados.md) › [Conceitos de engenharia de dados](../da14-conceitos-de-engenharia-de-dados.md) › [Conceitos essenciais](da14-m02-conceitos-essenciais.md)

← [Quiz – A era dos dados](../m01-a-era-dos-dados/da14-m01-a04-quiz-a-era-dos-dados.md) · [Data Lake ou Data Warehouse? O que empresas usam (e por quê)](../m02-conceitos-essenciais/da14-m02-a02-data-lake-ou-data-warehouse-o-que-empresas-usam-e.md) →

Material: <https://drive.google.com/file/d/1yAIr-tPxsDI3Asu1gOCBNrUB4ivHDV3_/view?usp=drive_link>

## Transcrição

**[00:00]** E aí galera, nessa aula aqui eu vou explicar como é que funciona o pipeline de dados ou encanamento de dados. E é o encanamento de fato, porque ele vai desde o começo na coleta até o uso no momento final. Pensa por exemplo, na água que sai da tua torneira de casa. Ela passa por três processos básicos. Primeiro é a coleta, a captação da água que está lá no rio. Depois tem o tratamento, onde ocorre a limpeza, a purificação dessa água. E depois a entrega, que é quando a água chega na torneira da tua casa. Se alguma dessas etapas falhar, então a água da tua torneira vai chegar suja ou então não vai nem chegar na tua torneira. E com os dados é exatamente a mesma coisa. A gente tem a etapa de coleta, onde os dados são extraídos de sensores, planilhas, APIs na internet.

**[00:46]** A gente tem a etapa de tratamento, onde os dados vão ser limpos, organizados e preparados. E a gente tem a etapa da entrega, onde os dados prontos vão ser consumidos pelos gestores, pelos analistas de dados. E mais uma vez, se qualquer uma dessas etapas falhar, então ou vai chegar os dados incorretos ou os dados nem vão chegar no momento que são necessários. Então de fato, quando a gente fala pipeline, que é encanamento em inglês, a gente tem que ter essa ideia clara de que estão fluindo os dados através de um tubo, um cano imaginário, e que tem cada uma dessas etapas acontecendo de forma automática e integrada uma à outra. Vamos falar brevemente sobre cada uma dessas etapas para vocês terem ideia do que acontece de fato. A primeira etapa, que é a coleta ou extração de dados, é quando os dados são capturados no momento em que são gerados.

**[01:33]** Então pensa, por exemplo, em um aplicativo como o Uber, que registra cada uma das corridas ou cada um dos pedidos que são feitos. Ou então em sites de e-commerce como a Amazon, que registram cada uma das compras, cada uma das páginas que o usuário vai visitando. Ou então um sensor de alguma fábrica que coleta informação sobre alguma máquina. São esses dados que são coletados na etapa de captura, e o importante aqui é que essa captura ocorra de forma automática e contínua, porque se for envolver algum processo manual, em algum momento não vai funcionar. Bom, esses dados foram coletados, mas eles ainda estão brutos. Pode ser que eles estejam num formato incorreto, ou pode ser que eles contenham alguns erros, então eles precisam ser trabalhados, processados. E essa é a etapa de transformação do nosso ETL, e a gente pode pensar que realmente é uma etapa de limpeza. Assim como a água passa pela etapa de tratamento, a gente vai fazer esse tratamento dos dados para que eles fiquem limpos e prontos para serem utilizados.

**[02:25]** E essa transformação pode ser de diferentes tipos. A gente pode remover dados que estão duplicados, remover formatos incorretos, por exemplo, um fuso horário que veio errado em algum dado. A gente pode preencher algum valor que está faltando, ou eliminar algum registro que está incorreto ou incompleto. A gente pode também agrupar categorias parecidas, ou talvez até criar colunas de dados novos, informações novas na nossa tabela, no banco de dados. E aqui é interessante, porque tudo isso pode ser feito com Python. Na verdade, é uma das grandes forças da parte de análise e manipulação de dados com Python. A biblioteca Pandas, que a gente vai aprender aqui nessa trilha também, ajuda muito com isso. E depois que os dados foram coletados e tratados, é hora de guardar eles de uma forma segura. E aqui vai ser necessário utilizar algum tipo de banco de dados para salvar os dados.

**[03:11]** Pode ser um PostgreSQL, MySQL, tem diversos bancos de dados diferentes. A gente pode disponibilizar os dados através de alguma API interna que nós mesmos podemos construir. A gente pode enviar esses dados para algum dashboard interativo, em sistemas como Power BI, Tableau. Enfim, existem infinitas formas de fazer os dados chegarem do jeito certo, na hora certa. Isso vai depender, obviamente, de como a empresa funciona e quais são as necessidades de cada um. Então, quando vocês ouvirem a expressão Pipeline de dados, vocês têm que ter claro na cabeça esses três passos de extração, transformação e carregamento, que forma o ETL. Eu sei que pode parecer meramente teórico, mas no momento em que vocês tiverem problemas com dados, vocês vão conseguir olhar para isso e entender onde pode estar um gargalo ou onde pode ter algum tipo de bug no sistema.

**[03:56]** E lembre-se que todo número que chega lá no dashboard de um analista de dados passou por algum tipo de processamento, por algum tipo de trabalho do engenheiro de dados por debaixo dos panos.

---

← [Quiz – A era dos dados](../m01-a-era-dos-dados/da14-m01-a04-quiz-a-era-dos-dados.md) · [Data Lake ou Data Warehouse? O que empresas usam (e por quê)](../m02-conceitos-essenciais/da14-m02-a02-data-lake-ou-data-warehouse-o-que-empresas-usam-e.md) →
