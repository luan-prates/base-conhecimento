---
tipo: aula
curso: "Analista de Dados"
disciplina: "Modelos Não Supervisionados"
modulo: "Os modelos de aprendizado não supervisionado"
aula: 7
titulo: "Definição matemática dos mixture models"
duracao: "06:35"
status: transcrita
conteudo_id: 1987
video_id: "0bd7c445-1392-4927-ac05-5b251a05d63a"
temas: []
---

# Definição matemática dos mixture models

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos Não Supervisionados](../da23-modelos-nao-supervisionados.md) › [Os modelos de aprendizado não supervisionado](da23-m01-os-modelos-de-aprendizado-nao.md)

← [Mixture Models](../m01-os-modelos-de-aprendizado-nao/da23-m01-a06-mixture-models.md) · [Gaussian Mixture Models](../m01-os-modelos-de-aprendizado-nao/da23-m01-a08-gaussian-mixture-models.md) →

Material: <https://drive.google.com/file/d/1WqC2DVJD1ZEkNE5sDrOrXLQtgDuGKkjF/view?usp=sharing>

## Transcrição

**[00:00]** Para introduzir vocês nos assuntos do Gaussian Mixture Models, vamos começar pensando em um problema bem simples. Imagina que vocês foram contratados como cientista de dados para trabalhar para um banco e vocês querem criar um algoritmo de detecção de compras que não são verossímiles. Compras fraudulentas num cartão de crédito, por exemplo. E a gente tem lá uma série de transações que esse usuário, porventura, vai fazer. Hora do dia, valor que ele costuma comprar, sites que ele compra, produtos que ele compra. Todas essas variáveis poderiam ser utilizadas para um modelo de Machine Learning nosso, mas a gente vai começar montando um modelinho bem simples, usando apenas hora do dia, por exemplo. Para simplificar aqui em fins de didática, mas a gente vai expandir depois, pensar em outras variáveis, mas vamos começar com o mais simples. Então, o que vocês fariam? A gente pegaria cada transação e colocaria num eixo de uma só dimensão.

**[00:49]** Então, seria um XI aqui, que seria a nossa hora do dia e a gente vai colocar nesse eixo aqui os valores onde as transações acontecem. Então, eu teria aqui, por exemplo, meia-noite e aqui no fim eu poderia ter vinte e três e cinquenta e nove. Então, eu acredito que seja muito mais normal a pessoa, talvez, fazer compras ao longo de um ano, por exemplo, em horários como, por exemplo, sei lá, oito da manhã, nove da manhã. Depois tem um período, se a pessoa trabalha, por exemplo, talvez ela não costuma comprar das dez ao meio-dia, porque está trabalhando, mas ali por volta do meio-dia, talvez ela compre alguma coisa na hora do almoço, treze horas. Talvez no fim do dia, ou às vezes no meio do dia, ela pode fazer uma compra pela internet. Então, em geral, existe uma certa distribuição ao longo desse eixo, de onde essas transações acontecem.

**[01:38]** Se a gente montasse um histograma disso, ele teria, muito provavelmente, a seguinte cara. Eu teria o meu eixo x aqui com a variável hora, o meu eixo y de percentual, ou seja, de contagem, de densidade de eventos naquele intervalo. E eu poderia ter aqui, entre nove da manhã e meio-dia, talvez uma distribuição como essa. Eu talvez tenha algumas transações aqui, e talvez depois, lá pelas dezoito horas, eu costume ter outros tipos de transações. Isso aqui poderia ser um perfil de compra de alguma pessoa. Se vocês lembrarem do estudo das gaussianas, que a gente fez no curso de matemática, vocês podem ver que a gente provavelmente tem uma gaussiana se comportando aqui, ou seja, as transações que se concentram naquele ponto, e talvez a gente tenha uma outra gaussiana se comportando aqui.

**[02:29]** Só que, na verdade, esse nosso modelo probabilístico que a gente quer montar para conseguir entender esses clusters, aonde as transações estão, ele não é nem um verde e nem um vermelho. Ele é a soma dos dois. Eu quero um modelo que ele consiga comprimir este valor e este valor junto. Então, se eu vir aqui no canto e eu definir como se comporta a curva vermelha, matematicamente a gente pode dizer que ela é uma curva de probabilidade distribuída ao longo do eixo x, que ela vai se comportar como uma normal com média mi1. Nesse caso, o mi1 está por aqui. Esse aqui é o mi1. E desvio padrão aqui, vamos colocar um sigma1. Então, ele vai ter mais ou menos aqui esta largura, que é isso que mais ou menos o sigma da equação do desvio padrão vai nos dar.

**[03:18]** Da mesma forma, eu poderia pegar a curva verde, p2 aqui, x. Ela também seria uma normal aproximada aqui por um mi2, que seria esse ponto aqui. Aqui está o meu mi2. E o sigma2, mais ou menos, é essa largura aqui. Quanto mais gorda for a curva, mais maior esse sigma2. O modelo que a gente está buscando, ele é um modelo chamado modelo misturado. Por isso que a gente usa o termo mixture models. Eles são uma conjunção de dois modelos probabilísticos diferentes. Então, meu p, que eu vou chamar aqui de p3, ou posso chamar de p mixture com m, que depende de x, ele vai ser o somatório da minha curva p1 com a minha curva verde p2.

**[04:10]** Só tem um porém. Na matemática, quando a gente quer criar uma função distribuição de probabilidade, ela necessariamente precisa somar um. Todos os valores, a probabilidade, todos os pontos precisam somar um. E este valor aqui, se a gente pegasse e fizesse a integral desse valor, provavelmente aqui já somaria um, porque isto aqui, por si só, já é uma curva de distribuição de probabilidade. E o p2 também somaria um, da mesma forma. Então, por isso que nos modelos de mistura, a gente vai sempre trabalhar com o que a gente chama de um fator de correção π. Este π vai ser um fator que diz quanto daquela curva, no caso, quanto da curva p1 o meu modelo final usa, e quanto da curva p2 o meu modelo final usa. Neste modelo aqui, vocês podem ver que tanto a curva verde quanto a curva vermelha têm mais ou menos o mesmo tamanho.

**[05:01]** Então, a gente pode dizer que para os dois casos aqui, o p1 e o p2 são iguais. p1 igual a p2, que é igual a 0.5. Mas, se eu estivesse montando uma função de distribuição de probabilidade misturado, que tivesse uma cara como essa, provavelmente, eu poderia resumir isso aqui, a soma desta curva com esta curva, mas o p2 seria, sei lá, 0,7, e este valor aqui seria 0,3. Então, em geral, um modelo misturado de probabilidade, ele vai ser um somatório ou uma junção de múltiplos modelos. E se vocês lembrarem do nosso estudo de probabilidade estatística, existem muitos modelos diferentes, com muitas formas diferentes.

**[05:47]** Neste caso aqui, eu dei um exemplo mais simples, que é um exemplo gaussiano, porque é o que a gente vai estudar nesse módulo, como é que a gente faz um modelo de clusterização que vai ser utilizado para as três tarefas que eu comentei anteriormente, que são comuns aos modelos de classificação não-suprevisionado, que seria clusterização, detecção de anomalias e estimação de função probabilidade. Este modelo aqui consegue desempenhar bem as três tarefas, coisa que o K-means e outros modelos da classe do K-means não conseguem. Então, esta aqui vai ser a essência, esta é a lógica do modelo aplicado a uma dimensão. Na próxima aula, eu quero estender um pouquinho o estudo da matemática desse conceito e explicar para vocês como a gente faz para sair da ideia de uma dimensão para múltiplas dimensões.

---

← [Mixture Models](../m01-os-modelos-de-aprendizado-nao/da23-m01-a06-mixture-models.md) · [Gaussian Mixture Models](../m01-os-modelos-de-aprendizado-nao/da23-m01-a08-gaussian-mixture-models.md) →
