---
tipo: material
curso: "Analista de Dados"
disciplina: "Modelos de Classificação e Regressão"
modulo: "Modelos de classificação"
aula: 10
titulo: "Quiz – Modelos de Classificação"
duracao: ""
status: material
conteudo_id: 85582
video_id: ""
temas: []
---

# Quiz – Modelos de Classificação

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos de Classificação e Regressão](../da22-modelos-de-classificacao-e-regressao.md) › [Modelos de classificação](da22-m01-modelos-de-classificacao.md)

← [Classificação Multilabel](../m01-modelos-de-classificacao/da22-m01-a09-classificacao-multilabel.md) · [Apresentação do módulo](../m02-como-os-modelos-de-machine-learning/da22-m02-a01-apresentacao-do-modulo.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Indique as afirmações como falsas ou verdadeiras I. Na classificação multilabel, um modelo pode prever múltiplas características para a mesma instância simultaneamente. II. O exemplo apresentado usou um modelo para prever se um número é ímpar E se é maior que 7.**

- I – Falsa; II – Falsa
- I – Falsa; II – Verdadeira
- I – Verdadeira; II – Verdadeira
- I – Verdadeira; II – Falsa

**2. No dataset MNIST, cada imagem é representada como um vetor de ________ features, que corresponde a ________ pixels organizados em uma matriz de 28×28.**

- 1024, 1024
- 784, 784
- 512, 512
- 256, 256

**3. Observe o código abaixo usado para transformar o problema de classificação multiclasse em binário: y_train_5 = (y_train == 5) O que este código faz?**

- Cria um array booleano onde True indica que o dígito é 5
- Filtra apenas os exemplos da classe 5
- Remove todos os dígitos 5 do dataset
- Conta quantos dígitos 5 existem no dataset

**4. Na matriz de confusão para classificação binária, o que representam os “falsos positivos”?**

- Casos onde o modelo achou que era negativo, mas na verdade era positivo
- Casos onde o modelo achou que era positivo e realmente era
- Casos onde o modelo achou que era negativo e realmente era
- Casos onde o modelo achou que era positivo, mas na verdade era negativo

**5. O F1 score é calculado como ________ vezes a precisão vezes o recall dividido pela ________ da precisão e recall.**

- três, multiplicação
- cinco, divisão
- quatro, subtração
- duas, soma

**6. Indique as afirmações como falsas ou verdadeiras I. Um classificador binário pode apenas distinguir entre duas classes (verdadeiro ou falso). II. No exemplo apresentado, o modelo foi treinado para identificar se um dígito é 5 ou não é 5.**

- I – Falsa; II – Verdadeira
- I – Verdadeira; II – Verdadeira
- I – Falsa; II – Falsa
- I – Verdadeira; II – Falsa

**7. Qual é a principal diferença entre precisão e recall?**

- Precisão mede a velocidade do modelo; recall mede a acurácia
- Precisão e recall são exatamente a mesma métrica
- Precisão é usada apenas para classificação binária; recall para multiclasse
- Precisão mede quantos acertos o modelo fez do total de tentativas; recall mede quantos positivos corretos foram encontrados do total de positivos reais

**8. O dataset MNIST é composto por imagens de dígitos escritos à mão. Qual é a dimensão de cada imagem no dataset?**

- 64×64 pixels
- 28×28 pixels
- 32×32 pixels
- 16×16 pixels

**9. Na classificação multiclasse do dataset MNIST, quantas classes diferentes de dígitos o modelo deve distinguir?**

- 10 classes (0-9)
- 11 classes (0-10)
- 8 classes (0-7)
- 9 classes (1-9)

**10. No código para verificar se um número é ímpar: y_train_odd = (y_train % 2 == 1) Por que usamos % 2 == 1 em vez de % 2 == 0?**

- Porque queremos identificar números pares
- Ambas as expressões produzem o mesmo resultado
- Porque o resto da divisão por 2 de um número ímpar é sempre 1
- Porque é uma convenção do Python

---

← [Classificação Multilabel](../m01-modelos-de-classificacao/da22-m01-a09-classificacao-multilabel.md) · [Apresentação do módulo](../m02-como-os-modelos-de-machine-learning/da22-m02-a01-apresentacao-do-modulo.md) →
