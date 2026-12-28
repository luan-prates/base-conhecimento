---
tipo: aula
curso: "Analista de Dados"
disciplina: "Modelos de Classificação e Regressão"
modulo: "Modelos de classificação"
aula: 7
titulo: "Métricas de classificação no Python"
duracao: "07:40"
status: transcrita
conteudo_id: 1418
video_id: "5a7bea18-5cff-43ec-9974-7e1133791f15"
temas: []
---

# Métricas de classificação no Python

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos de Classificação e Regressão](../da22-modelos-de-classificacao-e-regressao.md) › [Modelos de classificação](da22-m01-modelos-de-classificacao.md)

← [Métricas essenciais para modelos de classificação](../m01-modelos-de-classificacao/da22-m01-a06-metricas-essenciais-para-modelos-de-classificacao.md) · [Classificação Multiclasse](../m01-modelos-de-classificacao/da22-m01-a08-classificacao-multiclasse.md) →

Material: <https://drive.google.com/file/d/1pfnDNeOyuB_jqBEdOtAZCezj2LtaSwtt/view?usp=sharing>

## Transcrição

**[00:01]** Agora que eu expliquei um pouquinho do fundamento das métricas, eu vou mostrar como a gente faz aqui no Python para criar elas. Vamos começar com a matriz de confusão. Vocês podem acessá-la através da scikit-learn.metrics import confusion matrix. A importação dela é bem fácil, use-o também. Eu vou simplesmente usar uma funçãozinha, matriz de confusão. Lembrem, só usem isso em modelos de classificação. Eu vou passar o alvo, no caso o ytrain5, que é o que ele deveria ser, e o que o meu modelo achou que era. Eu vou pegar o mesmo valor que a gente usou anteriormente aqui, que seria esse predict. Só que dessa vez eu vou passar o x de train inteiro. Então só tive que tirar aqui o cochetes.

**[00:47]** E aí reparem, aqui a gente tem a nossa matriz de confusão. Lembrem que eu comentei com vocês, as linhas da matriz de confusão são os valores totais, tudo o que deveria ser. Então se eu somar a primeira linha, reparem que a gente tem 42.000 mais 2.500 de números que não são 5. E aqui embaixo a gente tem mais ou menos uns 4.300 de números que são 5. E aqui são as previsões do nosso modelo. Ele disse que desses números aqui, ele fez chutes de 42.000 mais 370, que ele achou que não eram. E ele chutou aqui que 4.000 mais 2.500, 6.000 eram. Então reparem que grande parte da precisão do nosso modelo está pelo fato de que as classes estão desbalanceadas e ele acertou muito os números que não eram.

**[01:35]** Só que aqui a gente não tem uma super precisão. A precisão, na verdade, é até menor na classe 1. Então a acurácia por padrão aqui, seria a acurácia total, que nem eu comentei com vocês, ela não está tão alta. Ela está relativamente baixa. E eu coloquei aqui um outro código bem simples também, com o skkitlearn.metrics, importando agora o precision score e o recall score. E eu só vou criar uma variável a mais aqui, que seria o y="yTrainPads", que vai ser igual à predição do meu modelo. E aqui eu tenho a precisão dele e o recall dele. Então lembrem que a nossa precisão aqui agora está em 60%, porque ele está vendo a classe 1. Então ele acertou aqui 60% desses valores. E o recall total seria de todas as tentativas que o modelo fez, quanto ele acertou.

**[02:25]** Então o nosso modelo não está tão bom do ponto de vista do recall. Tem uma variável, tem uma função aqui do skkitlearn que eu gosto, que ela nos dá, junto com a matriz de confusão, uma visão geral de como se comportou o nosso modelo, que é um compilado de tudo isso que eu comentei com vocês. Seria o classification report. Classification report eu vou importar da mesma forma. Eu vou importar aqui usando skkitlearn.matrix, import classification report, e eu vou usar ele da mesma forma como eu teria usado o meu confusion matrix. Então eu vou pegar aqui o yTrain5 e o meu yPredito. E eu vou dar um print nisso aqui, que ele fica de uma cara ali que ele não fica muito bom se eu só soltar.

**[03:10]** Então olha ali, agora a gente tem tudo. A gente tem precisão, a gente tem recall, a gente tem F1 score. Então olhem, aqui a vantagem desse classification report é que tem bastante informação. Só para deixar mais claro para vocês, eu vou colocar junto também a minha matriz de confusão aqui. Agora eu tenho a matriz de confusão em cima e o meu classification report. Então saber interpretar esses dois valores aqui, eu digo que é a essência de conhecer e conseguir navegar dentro de um modelo de classificação. Primeiro, aqui no cantinho esquerdo, a gente tem as classes que a gente está tentando prever. Nesse caso, a gente tentou prever false e true. Nosso modelo calculou a precisão por classe, calculou o recall por classe e calculou o F1 score por classe.

**[03:57]** A curácia do modelo nada mais é do que uma média feita dos valores apresentados anteriormente. E aqui a gente tem algumas outras estatísticas que são, na verdade, médias ponderadas que eu particularmente não uso muito. Eu gosto mais de ficar nessas aqui de cima. O que significa isso aqui? Que na classe false ele acertou 99% das vezes. Então vocês podem ver aqui que é a proporção 370 para 42 mil. Ele praticamente não errou em números que não eram 5. Porém, a precisão de quando era 5 caiu bastante. Ele não está tão preciso em encontrar quando eram esses 5. Talvez isso até aconteça porque a gente tem um desbalanceamento de classes. A gente tem muito mais valores que não são 5 do que valores são 5. A gente vai aprender depois para cada modelo que existe uma forma de a gente conseguir balancear, muitas vezes, esse balanceamento natural, esse desbalanceamento natural que às vezes vem junto com alguns problemas.

**[04:51]** Porque na vida real, dificilmente a gente vai ter classes balanceadas. As coisas são desbalanceadas na grande maioria das vezes. Então a gente precisa aprender a navegar nisso. O recall dos dois caras aqui está bom, só que o F1 score desse segundo valor aqui da classe true foi bem penalizado, porque como vocês podem perceber, a gente teve uma precisão muito baixa. Para melhorar agora esse modelo, a gente poderia voltar à nossa tabelinha aquela de navegação em projetos de machine learning e pensar. Como é que um ser humano faria isso? O ser humano é difícil a gente saber como é que ele resolveria esse problema de classificação, porque nem a gente sabe descrever com clareza. A gente é embutido na nossa construção biológica de formas de conseguir detectar padrões. Nós somos máquinas de detecção de padrão, só que a gente não compreende muito bem como a gente faz para detectar isso.

**[05:40]** Mas eu posso garantir para vocês que as features que eu apresentei aqui são todas as features necessárias. Diferente de algum outro problema, por exemplo, como no caso da predição de apartamentos, a gente sabe que se eu passasse outros valores, o modelo naturalmente ficaria melhor se ele tivesse informação da conservação do apartamento, talvez orientação solar, algumas outras informações que nós seres humanos usaríamos na prática. Neste problema em específico aqui, a gente só olhando a imagem, que é o mesmo que o modelo está tendo ali, a gente já consegue prever. E mesmo assim, o nosso modelo tem uma precisão de 62%. Ou seja, se a gente tem consciência que nós conseguiríamos resolver aquilo com aqueles dados e o nosso modelo não conseguiu, muito provavelmente a gente tem que trabalhar no modelo.

**[06:30]** Neste momento agora, a gente não está apto a isso ainda, porque eu não expliquei o detalhe dos modelos, como é que a gente aumentaria a complexidade dele, ou outros modelos. Eu testei esse modelo aqui, que é o Stochastic Gradient Descent. Poderia testar outras centenas de modelos, e vocês vão ver que existem modelos de árvores de decisão, florestas aleatórias, até redes neurais que são muito melhores do que esse aqui. Mas não se estressem com essa precisão aqui não ser perfeita. Isso é normal, é o primeiro modelo que a gente está fazendo. E essa melhoria vai vindo com o tempo, tanto refinando os parâmetros do modelo, quanto procurando para modelos mais adequados. Então, espero que neste momento até agora, vocês tenham entendido as estatísticas, vocês tenham entendido de novo, refixado um pouquinho mais o passo a passo da construção dos modelos, como fazer para construir, inclusive testar a criação desse modelo aí da casa de vocês.

**[07:26]** Próxima aula eu vou falar um pouco sobre modelos que fazem predição de múltiplas classes e como que a gente faz para lidar com isso aqui no Scikit Learn. Forte abraço e até a próxima aula.

---

← [Métricas essenciais para modelos de classificação](../m01-modelos-de-classificacao/da22-m01-a06-metricas-essenciais-para-modelos-de-classificacao.md) · [Classificação Multiclasse](../m01-modelos-de-classificacao/da22-m01-a08-classificacao-multiclasse.md) →
