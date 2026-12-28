---
tipo: aula
curso: "Analista de Dados"
disciplina: "Fundamentos de AI e Machine Learning"
modulo: "Fundamentos de Machine Learning"
aula: 7
titulo: "Regressão x Classificação"
duracao: "03:31"
status: transcrita
conteudo_id: 1943
video_id: "b59a76fd-2e83-4de8-ad65-3fb524931df0"
temas: []
---

# Regressão x Classificação

[Analista de Dados](../../00-analista-de-dados.md) › [Fundamentos de AI e Machine Learning](../da20-fundamentos-de-ai-e-machine-learning.md) › [Fundamentos de Machine Learning](da20-m01-fundamentos-de-machine-learning.md)

← [Tipos de algoritmos de ML](../m01-fundamentos-de-machine-learning/da20-m01-a06-tipos-de-algoritmos-de-ml.md) · [Problemas do ML](../m01-fundamentos-de-machine-learning/da20-m01-a08-problemas-do-ml.md) →

Material: <https://drive.google.com/file/d/1-8weX1aN-ua3VGBGLWjNuFamtkFwv7aK/view?usp=sharing>

## Transcrição

**[00:00]** Então, uma segunda segmentação que a gente pode fazer nos algoritmos de Machine Learning, os algoritmos podem ser de regressão, podem ser de classificação ou podem ser de política de tomada de decisão. Algoritmos de política de tomada de decisão, como eu comentei anteriormente, o algoritmo mais clássico de todos é o algoritmo de aprendizado por reforço. A gente nem vai discutir muito isso aqui nessa segmentação, porque eu já discuti bastante na última aula. Vamos falar um pouquinho sobre algoritmos de regressão e algoritmos de classificação. Fiz dois desenhinhos aqui para comparar esse problema. Existe um algoritmo bem clássico, que sempre que a gente começa com Machine Learning, a gente tende a utilizar ele, que é o algoritmo de predição de preços de casa. Então, imagina na cidade de vocês, vocês querem conseguir encontrar qual é o preço justo por cada imóvel na cidade de vocês.

**[00:50]** Tem muitas informações que são relevantes para poder determinar o preço do imóvel. Metros quadrados, bairro, quantidade de quartos, se é apartamento ou casa, valor do condomínio, se o bairro tem perigo ou não tem perigo, quantidade de banheiros, posição solar, tem muitas coisas que influem no preço de um imóvel. É difícil a gente saber com precisão, mas a gente poderia montar um algoritmo de Machine Learning que consegue dizer para ele juntar todas essas variáveis, se a gente tivesse acesso a uma base de transações que foram feitas em imóveis e conseguir precificar. Inclusive, existe uma empresa hoje em São Paulo que faz justamente isso, que usa algoritmos de Machine Learning para fazer compras e vendas de apartamentos e tentar ganhar nessa diferença, usando técnicas de Machine Learning para encontrar o valor justo e encontrar quando vale ou não vale a pena comprar algum imóvel em função disso.

**[01:39]** Então, qual é a essência desse modelo? Aqui, a gente usaria um modelo de regressão. O que seria um modelo de regressão? Eu quero passar algumas variáveis para o meu modelo, por exemplo, X. Esse X aqui pode ser X1, X2, X3. No caso, metros quadrados, quantidade de quartos, posição solar, bairro. Tem uma série de informações que eu poderia passar e todas essas informações vão ser necessárias e usadas para o algoritmo encontrar o preço exato da casa. Então, eu passo um conjunto de variáveis para o meu algoritmo. Então, imagine que eu teria aqui, por exemplo, uma caixinha, que seria o meu algoritmo. Eu passo X1, X2, X3 e ele me devolve. Dado isso aqui e dado o que eu já aprendi, o valor da casa é Y.

**[02:27]** Isso seria um algoritmo de regressão. Algoritmo de classificação, eu não estou tentando aprender o valor exato de nada. Eu estou tentando entender classes de coisas. Então, outro algoritmo muito clássico de Machine Learning para predição de classes seria o algoritmo de detecção de tumor. A gente consegue pegar muitas informações sobre câncer do pulmão e detectar se o tumor é benigno ou manigno em função de algumas medidas físicas do próprio tumor. Então, se faz uma biópsia no tumor, você consegue ter uma informação sobre provavelmente se ele é benigno ou se ele é manigno. Então, para isso, um algoritmo de Machine Learning pegaria várias informações, tamanho, talvez algumas medidas de cor, algumas medidas de densidade ou alguma coisa do tipo e classificaria benigno ou manigno.

**[03:12]** Então, percebam, a gente está classificando classes aqui. É sim ou é não. Então, qualquer problema ao nosso redor, qualquer coisa ao nosso redor, a gente pode, na grande maioria das vezes, criar modelos inteligentes que são ou um ou outro. Ou regressão, quero prever o valor exato, ou classificação, quero prever alguma classe de algo.

---

← [Tipos de algoritmos de ML](../m01-fundamentos-de-machine-learning/da20-m01-a06-tipos-de-algoritmos-de-ml.md) · [Problemas do ML](../m01-fundamentos-de-machine-learning/da20-m01-a08-problemas-do-ml.md) →
