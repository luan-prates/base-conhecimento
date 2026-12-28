---
tipo: aula
curso: "Analista de Dados"
disciplina: "Matemática para Análise de Dados"
modulo: "Probabilidade e estatística"
aula: 5
titulo: "Independência de eventos e probabilidade condicional"
duracao: "05:00"
status: transcrita
conteudo_id: 1888
video_id: "fc4674d8-8b0a-4f25-9035-a402607fb47c"
temas: []
---

# Independência de eventos e probabilidade condicional

[Analista de Dados](../../00-analista-de-dados.md) › [Matemática para Análise de Dados](../da21-matematica-para-analise-de-dados.md) › [Probabilidade e estatística](da21-m04-probabilidade-e-estatistica.md)

← [Distribuições de probabilidade](../m04-probabilidade-e-estatistica/da21-m04-a04-distribuicoes-de-probabilidade.md) · [Esperança de um processo aleatório](../m04-probabilidade-e-estatistica/da21-m04-a06-esperanca-de-um-processo-aleatorio.md) →

Material: <https://drive.google.com/file/d/1bdyGk4Urf4sPggfAQa9lGNPPkeUVVqdC/view?usp=sharing>

## Transcrição

**[00:01]** Os próximos dois conselhos que eu quero que vocês compreendam é independência entre eventos e probabilidade condicional. Vamos começar aqui com independência entre eventos. A gente diz que dois eventos, por exemplo, o evento A e o evento B, eles são independentes quando eu conhecer uma probabilidade ou eu conhecer o resultado de um não influi em um resultado de outro. Por exemplo, uma ideia muito comum que muitas pessoas confundem é qual a probabilidade de eu ficar jogando moedas e obter uma sequência de cinco moedas cara. Esse tipo de evento tem um cálculo que a gente faz para obter, mas basicamente ele vai ser 0.5 elevado a 5. Seriam todas aquelas vezes 0.5 vezes 0.5 vezes 0.5. Eu teria que repetir a probabilidade de cada um desses eventos. Agora pergunto qual que é a probabilidade de eu tirar cara dado que eu tirei cinco caras em sequência. Vocês acham que o fato de eu ter tirado cinco caras em sequência muda a probabilidade da próxima cara? E a grande verdade é que não. Não tem nenhuma influência porque cada evento desses não tem relação com outro. A gente pode dizer que tirar uma moeda depois de ter tirado várias vezes uma moeda cara não influencia o fato de ela ser cara ou ser coroa. Então aqui está a essência de eventos independentes. E a gente pode dizer que quando há independência entre eventos, a probabilidade de eu tirar A e B é exatamente igual a probabilidade de eu tirar A vezes a probabilidade de eu tirar B. Esse é um conceitinho bem simples, bem intuitivo até eu diria, que funciona única e exclusivamente para eventos que não têm dependência entre si, que são independentes.

**[01:43]** Um exemplo de evento que não é independente é perguntar para vocês qual a probabilidade de eu ganhar uma partida dado que eu já estou ganhando ela. Estou jogando futebol, por exemplo, meu time está no 30 do segundo tempo e já está 3x0. A gente sabe que o evento de estar 3x0 influi na probabilidade de eu vencer a partida. Então esses eventos aqui não são independentes entre si. Mas os eventos, por exemplo, de eu tirar cara e depois jogar um dado e observar algum valor específico no dado, não tem relação com o valor que eu tirei na cara. Então independência de eventos seriam isso. E permite que a gente faça multiplicação de eventos para poder saber a probabilidade da combinação dos dois. Inclusive se vocês quiserem se adentrar mais nessa relação entre eventos, como estimar probabilidades diferentes, tem uma área da probabilidade estatística que acaba usando bastante de teorias de conjuntos.

**[02:38]** Vocês visualizam as probabilidades de um evento, se pensam se existe alguma interconexão entre os dois, vão analisar esses gráficos de forma separadas para poder chegar nessas operações. Mas daqui eu só quero que vocês tirem a intuição. Próximo conceito é a probabilidade condicional. Aqui tem um paralelo bem grande com o que a gente acabou de estudar aqui na independência de eventos. E a probabilidade condicional é qual a probabilidade de eu tirar um valor do evento A, dado que o evento B já aconteceu. E para isso a gente usa essa anotação matemática aqui, essa barrinha vertical, e se lê dessa forma. Probabilidade de eu tirar A, do evento A, dado que o evento B já aconteceu.

**[03:28]** Tem um estudo interessante que eu acho que pode trazer esse conceito para vocês. É um estudo que falava sobre qual a probabilidade de adolescentes fazerem a faculdade. E ele dizia que lá em média, nos Estados Unidos, eram 56%. Só que quando a gente analisava o estudante em relação ao seu pai, se o pai dele já foi graduado, a probabilidade dos adolescentes mudava muito. Então a gente poderia dizer que a probabilidade do evento A, no caso aqui seria o adolescente fazer a universidade, era influenciado pela probabilidade do evento B. E a gente calcularia essa probabilidade aqui de A em função de B, quando não há interdependência, seguindo a seguinte forma. A probabilidade de A, dado B, vai ser igual à probabilidade de A e B, dividido pela probabilidade de B. Então qual a probabilidade, a proporção de eventos que eu teria de observar os dois, dividido pela proporção de vezes que eu observei o B. Ou seja, qual a combinação entre pais e filhos com graduação, dividido pela proporção de pais com graduação. Isso aqui é uma outra técnica que eu quero que vocês compreendam, que é em relação à probabilidade condicional. Entender esse conceito aqui, porque também vai ajudar vocês a se tornar melhores cientistas de dados, quando conseguirem olhar para os problemas de vocês e terem essa reflexão clara sobre quando uma coisa está acontecendo condicionada a outra, ou que tipo de hipótese eu posso montar, levando em consideração esses dois conceitos.

---

← [Distribuições de probabilidade](../m04-probabilidade-e-estatistica/da21-m04-a04-distribuicoes-de-probabilidade.md) · [Esperança de um processo aleatório](../m04-probabilidade-e-estatistica/da21-m04-a06-esperanca-de-um-processo-aleatorio.md) →
