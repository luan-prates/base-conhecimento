---
tipo: aula
curso: "Analista de Dados"
disciplina: "Matemática para Análise de Dados"
modulo: "Probabilidade e estatística"
aula: 7
titulo: "Variância"
duracao: "03:12"
status: transcrita
conteudo_id: 1886
video_id: "2d9d27e6-c221-40b9-bcdb-6703d57d8652"
temas: []
---

# Variância

[Analista de Dados](../../00-analista-de-dados.md) › [Matemática para Análise de Dados](../da21-matematica-para-analise-de-dados.md) › [Probabilidade e estatística](da21-m04-probabilidade-e-estatistica.md)

← [Esperança de um processo aleatório](../m04-probabilidade-e-estatistica/da21-m04-a06-esperanca-de-um-processo-aleatorio.md) · [Curva de distribuição Gaussiana](../m04-probabilidade-e-estatistica/da21-m04-a08-curva-de-distribuicao-gaussiana.md) →

Material: <https://drive.google.com/file/d/1bdyGk4Urf4sPggfAQa9lGNPPkeUVVqdC/view?usp=sharing>

## Transcrição

**[00:01]** Perfeito, agora a gente já viu o conceito de esperança, que vai nos dar uma medida para a centralidade do nosso processo aleatório. Quero discutir com vocês um outro conceito chamado variância. Vai nos medir qual que é a variabilidade de um certo processo. Ou seja, a média ou a esperança nos daria esse ponto central e a variância nos daria uma medida para poder medir quão disperso está a nossa distribuição. Então existe uma forma que se convencionou no estudo de probabilidade estatística para se fazer isso, que é chamada justamente isso, variância. E a variância, ela se calcula através de analisando cada um dos eventos que a gente tem, menos o seu ponto central e elevando essa distância ao quadrado.

**[00:52]** Então o que a gente faria aqui? A gente pegaria cada um dos nossos x, subtrairia da média, que seria esse ponto central ou a nossa esperança da função que estaria aqui e elevaria ao quadrado. Por que serve esse quadrado? Isso aqui é uma forma que os matemáticos usam para a gente dar um peso maior para pontos que estão muito distantes. Porque se a gente simplesmente fizesse valor menos a média, valores que estão muito distantes da média influenciariam essa variância da mesma forma como valores que estão perto, eles teriam pesos iguais. E esse valor aqui, quando a gente eleva ao quadrado, a gente tende a dar pesos maiores quando existem valores que estão muito longe da média em relação a distribuições que não estão tanto. Então essa é a ideia por trás desse termo quadrado. E quando a gente calcula a média dos desvios médios quadrados, ou seja, fazendo isso aqui sobre n, onde n seria o número de eventos aqui embaixo, a gente teria isso.

**[01:50]** Seria uma média dos desvios quadrados. Isso aqui vai ser muito importante quando a gente começar a estudar Machine Learning, que vocês vão ver que essa mesma técnica aqui aparece em vários outros modelos. E quando a gente tira a raiz da variância, ou seja, raiz quadrada de 1 sobre n vezes o somatório de cada uma dessas distâncias menos a média ao quadrado, isso aqui leva o nome de desvio padrão. Essa definição aqui na matemática também é muito importante. Vai aparecer muitas outras vezes e vai nos dar uma medida bem correta de quão disperso estão as nossas funções. Se eu analisasse, por exemplo, essa distribuição que eu coloquei aqui, que seria uma distribuição tirada ao a gente tentar ficar jogando dados várias vezes.

**[02:38]** A gente tem aqui 16% de chance de tirar o evento 1, 2, 3, 4. A gente poderia calcular essa distribuição, esse desvio padrão fazendo justamente isso. Calculando cada um desses pontos, ou seja, ponto 1 menos o ponto central, nesse caso é 3,5, elevando ao quadrado mais cada um dos outros pontos. Depois a gente dividiria tudo por 6 e tiraria uma raiz quadrada de toda essa soma. Espero que tenha ficado claro o conceito de variância. Eu vou explorar ele um pouquinho mais nas próximas aulas.

---

← [Esperança de um processo aleatório](../m04-probabilidade-e-estatistica/da21-m04-a06-esperanca-de-um-processo-aleatorio.md) · [Curva de distribuição Gaussiana](../m04-probabilidade-e-estatistica/da21-m04-a08-curva-de-distribuicao-gaussiana.md) →
