---
tipo: aula
curso: "Analista de Dados"
disciplina: "Prevendo risco de doenças cardíacas com Machine Learning (projeto)"
modulo: "Módulo 1"
aula: 1
titulo: "Apresentação do projeto"
duracao: "03:35"
status: transcrita
conteudo_id: 1677
video_id: "79414531-9e1c-42b4-baeb-64618a44f075"
temas: []
---

# Apresentação do projeto

[Analista de Dados](../../00-analista-de-dados.md) › [Prevendo risco de doenças cardíacas com Machine Learning (projeto)](../da25-prevendo-risco-de-doencas-cardiacas-com.md) › [Módulo 1](da25-m01-modulo-1.md)

[Análise exploratória dos dados](../m01-modulo-1/da25-m01-a02-analise-exploratoria-dos-dados.md) →

Material: <https://drive.google.com/file/d/1op_cxT3qAE_Zqj8QaNrtY5-TqWphKRtM/view?usp=sharing>

## Transcrição

**[00:00]** Fala, pessoal! Seja bem-vindo a mais um dos nossos projetos de Data Science e Machine Learning. Nesse projeto aqui, a gente vai estar trabalhando com um conjunto de dados de pacientes que tinham problemas cardíacos e o foco daqui vai ser tentar utilizar Machine Learning para tentar entender quais são as principais variáveis de risco desses pacientes. E depois de ter feito os projetos aqui, vocês vão ter uma boa visão sobre como o Machine Learning pode e está transformando a medicina e os impactos que esse tipo de projeto, que eu que nem sou médico aqui, só utilizando um conjunto de dados de exames relativamente simples posso tirar conclusões sobre pacientes de uma forma muito otimizada. Então, vamos para o Jupyter. Abrindo o Jupyter e as apostilas dessa aula, como sempre, vocês vão ter três arquivos aqui. Um contendo o conjunto de dados, um contendo a solução que eu desenvolvi e um que eu suponho que é o que vocês trabalhem.

**[00:48]** Então, nesse projeto aqui, eu gostaria que pelo menos vocês já tivessem avançado um pouco no curso de Machine Learning para tentar trabalhar aqui, porque esse vai ser o grande foco. Vocês poderiam chegar às conclusões que eu vou pedir sem utilizar Machine Learning, mas eu acho que a ideia central aqui é entender como técnicas como essa de inteligência artificial podem nos dar insights super bons sobre a saúde de certos pacientes. Então, o que a gente vai ter para trabalhar? Aqui eu tenho um conjunto de dados, que é o DF Cardio. É um estudo feito com 70 mil pacientes e a gente tem uma série de informações sobre cada um deles. Então, cada linha aqui representa um paciente e aqui embaixo a gente tem uma explicação sobre o que é cada uma dessas colunas. Então, por exemplo, a gente tem aqui a coluna Age. Seria a idade do paciente em dias.

**[01:35]** Por isso que a gente tem uma informação aqui, 18 mil, 20 mil. Gênero, a gente tem 1 ou 2, referente a homem e mulher. Homem é 1, mulher é 2, se eu não me engano. Altura em centímetros, peso em quilos, APIHI e APLO. São duas informações de pressões sanguíneas, a sistólica e a diastólica. Então, a gente tem informação coletada. Colesterol da pessoa, foi feito aqui três classes referentes a níveis de colesterol. Vocês podem ver na tabelinha aqui. 1 é normal, 2 um pouquinho acima do normal e 3 acima do normal. Nível de glicose, se a pessoa é fumante, se ela é alcoólatra, se ela é ativa e se ela tem ou não tem algum problema cardíaco detectado. Então, qual vai ser o grande objetivo? A gente tentar, obviamente, prever se a pessoa tem ou não tem problema cardíaco, simplesmente analisando essas informações aqui do lado.

**[02:26]** Então, peguem essa postila. Eu já deixei uma estrutura relativamente básica para trabalhar em cima dela. Contém aqui análise de dados, para que vocês comecem a, pelo menos, ver a qualidade dos dados, se eles estão bons, se o Python carregou da forma que precisaria, se vai ser necessário algum tipo de tratamento deles. Uma segunda etapa seria uma análise exploratória dos dados. E aí, por fim, a gente teria um treinamento de um modelo de Machine Learning com preparação, treinamento do modelo. Aqui é um modelo de classificação, tá? A avaliação da qualidade do modelo e tentar entender o que o modelo aprendeu, o que, de fato, tem dentro dele, o que ele pode nos ensinar. E, por fim, a gente tecer as nossas conclusões. Então, peguem esse conjunto de dados, revisem aí, se precisar, curso de Pandas, curso de Matplotlib e os primeiros cursos da série de Machine Learning, pelo menos até a parte de modelos de classificação, para que vocês tenham alguma bagagem.

**[03:19]** Eu indico que tenham assistido também o curso de Random Forest. Eu vou utilizar um Random Forest Classifier aqui, que é um dos modelos que eu acho dos melhores possíveis. Então, essa é a dica que eu deixo, mas fiquem à vontade para, de repente, explorar qualquer outro que vocês preferirem. Então, bom trabalho!

---

[Análise exploratória dos dados](../m01-modulo-1/da25-m01-a02-analise-exploratoria-dos-dados.md) →
