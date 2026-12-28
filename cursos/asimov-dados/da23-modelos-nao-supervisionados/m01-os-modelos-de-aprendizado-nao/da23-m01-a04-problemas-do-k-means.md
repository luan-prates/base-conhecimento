---
tipo: aula
curso: "Analista de Dados"
disciplina: "Modelos Não Supervisionados"
modulo: "Os modelos de aprendizado não supervisionado"
aula: 4
titulo: "Problemas do K-Means"
duracao: "02:51"
status: transcrita
conteudo_id: 1990
video_id: "82716f02-12d2-49c7-9f3b-95f2cdaa86a9"
temas: []
---

# Problemas do K-Means

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos Não Supervisionados](../da23-modelos-nao-supervisionados.md) › [Os modelos de aprendizado não supervisionado](da23-m01-os-modelos-de-aprendizado-nao.md)

← [Como o algoritmo de KMeans funciona?](../m01-os-modelos-de-aprendizado-nao/da23-m01-a03-como-o-algoritmo-de-kmeans-funciona.md) · [Elbow Method (O método do cotovelo)](../m01-os-modelos-de-aprendizado-nao/da23-m01-a05-elbow-method-o-metodo-do-cotovelo.md) →

Material: <https://drive.google.com/file/d/1WqC2DVJD1ZEkNE5sDrOrXLQtgDuGKkjF/view?usp=sharing>

## Transcrição

**[00:00]** Nessa aula quero discutir com vocês um pouco dos problemas do modelo de KMeans. Então eu vim aqui no Python e eu coloquei um conjunto de dados de treinamento forjado usando uma função dentro do datasets do Scikit-learn chamado makeclassifications. Não se importem muito com esses parâmetros aqui porque essa não vai ser a essência da aula, mas eu quero mostrar para vocês o mesmo conjunto de dados com o mesmo hiperparâmetro treinado várias vezes, que é o caso do que eu fiz aqui. Se vocês quiserem replicar esse corte vocês podem pausar, copiar, mas a essência deles é eu criei esse conjunto de dados, fiz uma iteração por eles e criei três modelos iguais com o mesmo K e vocês reparem que mesmo com o mesmo parâmetro nesse mesmo conjunto de dados pode acontecer de algumas peculiaridades do conjunto de dados fazer com que o nosso modelo não responda da mesma forma. Então reparem aqui, eu treinei esse mesmo modelo, nesse primeiro valor aqui ele localizou este centroid e todos os pontos roxos estão associados a ele, localizou esse centroid aqui que ele pintou aqui de azul, a cor não quer dizer nada pessoal, o que importa mesmo é só a localização do centroid, a cor só serve para dizer que os pontos pertencem à zona mais próxima dele, ele localizou um centroid aqui e um centroid aqui, só que quando eu rodei de novo o algoritmo ele chegou em outra resposta, ele encontrou esse mesmo centroid, só que esse ponto que antes estava aqui embaixo agora terminou aqui. Isso é um caso relativamente raro de acontecer, é impossível, eu tive que testar várias configurações de parâmetros desse makeclassifications para mostrar para vocês com clareza isso, mas eventualmente isso é o que acontece, ele nem sempre converge para a mesma solução, e o porquê disso? Porque existe uma natureza aleatória na inicialização do método, lembre que a gente disse que escolha um primeiro valor de K, depois a gente vai encontrar aleatoriamente K centroids e a partir dele a gente vai começar o nosso processo de iteração, se o modelo sempre começasse com o mesmo K,

**[02:00]** com o mesmo local, mesmo centroid, a gente chegaria à mesma conclusão, só que não é o caso, porque a gente aleatoriza esse processo de início e pode acabar acontecendo problemas como esse. Um outro problema recorrente nos modelos de K-Means é que obrigatoriamente as classes estão atribuídas a um único ponto, então a gente não tem de nenhuma forma algum grau ou alguma probabilidade de incerteza que a gente pode metrificar em relação a se esse ponto pertence a esse cluster aqui ou a esse cluster aqui, por exemplo, tudo é muito duro aqui dentro, a gente direto já fala esse ponto pertence a isso, esse ponto pertence a isso, e o último problema que esse modelo tem é como definir o valor ideal de K, porque em alguns casos, dependendo do problema, a gente sabe o valor para o counter noise de dados, mas na vida real a gente nem sempre vai ter acesso a esses valores, então é isso que a gente vai discutir na próxima aula.

---

← [Como o algoritmo de KMeans funciona?](../m01-os-modelos-de-aprendizado-nao/da23-m01-a03-como-o-algoritmo-de-kmeans-funciona.md) · [Elbow Method (O método do cotovelo)](../m01-os-modelos-de-aprendizado-nao/da23-m01-a05-elbow-method-o-metodo-do-cotovelo.md) →
