---
tipo: aula
curso: "Analista de Dados"
disciplina: "Modelos de Classificação e Regressão"
modulo: "Regressão Linear em dados de E-commerce"
aula: 1
titulo: "Apresentação do projeto – Regressão linear"
duracao: "03:07"
status: transcrita
conteudo_id: 1441
video_id: "dfca5101-df9c-4e64-b990-e7085f24e924"
temas: []
---

# Apresentação do projeto – Regressão linear

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos de Classificação e Regressão](../da22-modelos-de-classificacao-e-regressao.md) › [Regressão Linear em dados de E-commerce](da22-m03-regressao-linear-em-dados-de-e-commerce.md)

← [Quiz – Conceitos Avançados](../m02-como-os-modelos-de-machine-learning/da22-m02-a22-quiz-conceitos-avancados.md) · [Análise exploratória dos dados de Ecommerce](../m03-regressao-linear-em-dados-de-e-commerce/da22-m03-a02-analise-exploratoria-dos-dados-de-ecommerce.md) →

Material: <https://drive.google.com/file/d/1pfnDNeOyuB_jqBEdOtAZCezj2LtaSwtt/view?usp=sharing>

## Transcrição

**[00:00]** Fala, pessoal. Eu quero apresentar para vocês o primeiro de alguns projetos que vocês ainda vão ver ao longo do curso, onde eu tento trazer um conjunto de dados real com um problema real, ou seja, para simular o que vocês vão encarar quando tentarem utilizar Python, Ciência de Dados e Machine Learning para resolver problemas do dia a dia. E todas essas apostilas e projetos, elas são orientadas ao longo de modelos de Machine Learning. Então, a apostila vai ser bem clara, dizendo cara, eu quero que você resolva esse problema utilizando esse modelo. Essa estrutura de projetos vai aparecer bastante ao longo do curso, mas vocês vão ver que no futuro nós também vamos adicionar outros projetos que não necessariamente vai deixar claro que modelo utilizar vocês. Vai caber vocês, como na vida real, pegar o conjunto de dados, entender modelo a modelo e avaliar as diferenças entre eles e pensar o que cabe para cada cenário.

**[00:54]** Nesse caso aqui, eu vou deixar bem claro para vocês que eu quero que vocês resolvam problemas utilizando regressão linear e em outros projetos que vão aparecer ao longo do curso também. Vão estar bem claros. Então, quando vocês virem projetos que não têm essa clareza sobre o modelo, cabe a vocês decidir. Esse projeto aqui em específico, eu coloquei, todos os projetos também, eu coloquei dois arquivos. O primeiro arquivo, ele vai ser a explicação do projeto com o passo a passo do que vocês vão ter que fazer. Está tudo bem claro, bem discriminado. Pessoal, vocês vão conseguir entender bastante utilizando as ferramentas que vocês viram no curso, tentar analisar os dados e montar modelos em cima. E a essência desse problema é, existe uma empresa de comércio eletrônico com sede em Nova York que vende roupas online. E essa empresa, como está descrito aqui, ela dá consultorias presenciais, mas ela também está investindo no site ou no aplicativo.

**[01:47]** E elas contrataram vocês, ou você, para que você ajude ela a entender o que ela deve fazer. Focar mais em aplicativo web ou aplicativo nativo do celular, o site, por exemplo. Então, vocês vão pegar o conjunto de dados, vão tentar entender o perfil de venda, quando ela vende mais, quais são as variáveis que ela tem que melhor explicam quanto dinheiro a pessoa vai gastar, e se a iteração da pessoa com o aplicativo tende a ser uma boa variável preditora de quanto a pessoa vai gastar, ou se o uso do site tem esse poder de indicação. O conjunto de dados aqui também está explicado, já deixei ele carregado, ele tem essa estrutura aqui. Então, tem 500 entradas, que seriam 500 usuários fictícios, essa empresa não existe. E aqui tem algumas informações, como, por exemplo, o tempo médio que a pessoa fica na sessão, na loja, o tempo médio no aplicativo, tempo médio no website, aqui em cima ele tem as respectivas unidades de medida, o tempo na qual a pessoa é membra desse sistema de membership que essa empresa tem, e quanto a pessoa costuma gastar por ano nessa empresa.

**[02:53]** Então, vocês vão conseguir entender, ler os processos, passo a passo, o que tem que fazer. Sugiro de novo que vocês tentem fazer esse projeto sem antes ver a próxima aula, onde eu vou explicar a solução. Boa sorte, bons estudos.

---

← [Quiz – Conceitos Avançados](../m02-como-os-modelos-de-machine-learning/da22-m02-a22-quiz-conceitos-avancados.md) · [Análise exploratória dos dados de Ecommerce](../m03-regressao-linear-em-dados-de-e-commerce/da22-m03-a02-analise-exploratoria-dos-dados-de-ecommerce.md) →
