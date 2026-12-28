---
tipo: aula
curso: "Analista de Dados"
disciplina: "Matemática para Análise de Dados"
modulo: "Probabilidade e estatística"
aula: 10
titulo: "Outros modelos de distribuição"
duracao: "05:06"
status: transcrita
conteudo_id: 1883
video_id: "d601e1ab-5c6f-4cac-bd5e-8b1b324a0c8b"
temas: []
---

# Outros modelos de distribuição

[Analista de Dados](../../00-analista-de-dados.md) › [Matemática para Análise de Dados](../da21-matematica-para-analise-de-dados.md) › [Probabilidade e estatística](da21-m04-probabilidade-e-estatistica.md)

← [Propriedades de uma distribuição gaussiana](../m04-probabilidade-e-estatistica/da21-m04-a09-propriedades-de-uma-distribuicao-gaussiana.md) · [Verossimilhança](../m04-probabilidade-e-estatistica/da21-m04-a11-verossimilhanca.md) →

Material: <https://drive.google.com/file/d/1bdyGk4Urf4sPggfAQa9lGNPPkeUVVqdC/view?usp=sharing>

## Transcrição

**[00:01]** E por mais que a distribuição normal ela seja a mais comum, ela aparece em quase todas as variáveis e atributos que a gente começa a ver da natureza, ela não é a única. Precisaram desenvolver outras formas e outras técnicas para poder comportar histogramas que não seguem uma distribuição normal. E o exemplo mais palpável que a gente tem é renda. Se eu fizesse a mesma entrevista que eu já estou fazendo com as pessoas desde o começo dessa série, perguntando várias informações sobre ela, e dessa vez eu fosse na renda, o histograma da renda ele teria essa cara. Ou seja, qual o salário médio de uma pessoa ou de uma família? Vamos colocar aqui por pessoas. Vocês perceberiam que existiria uma concentração grande de pessoas que ganham relativamente pouco, aqui, e uma concentração pequena de pessoas que podem ganhar infinitas vezes mais do que essas pessoas aqui. Então não faz muito sentido tentar utilizar uma equação normal que só permite criar funções dessa forma, porque a normal, por conta da natureza da função matemática, ela só consegue fazer isso. Eu consigo deslocar ela ou engordar um pouquinho ela, mas eu não consigo fazer com que ela se adeque a dados que não seguem uma normal. Esse caso específico aqui da renda, a gente precisaria de uma função matemática que fizesse alguma coisa como isso, por exemplo, tivesse um perfil certa forma deslocado.

**[01:22]** Ela não poderia ser menos do que zero, mas ela poderia ir até o infinito. Então existem muitas outras funções que foram desenvolvidas ao longo do tempo para tentar representar problemas que não seguem uma normal, e para cada tipo de observação que se fez na natureza, em vários processos, se criou uma função específica. E só um adendo, por que a renda segue esse perfil? Eu sei que não é do cunho aqui do curso falar sobre isso, mas a renda tem essa característica por conta de como ela se dá e como que os juros compostos fazem um efeito na sociedade. Porque em geral, pessoas que estão dispostas aqui, ou eventualmente aconteceram de estar aqui por algum motivo, por exemplo, jogadores de futebol, pessoas que deram sucesso através de alguma coisa na vida por sorte, eu diria, ou talento, claro, não quero colocar aqui, fazer crítica em relação a isso, mas também existem aqui casos de pessoas que a família já é rica e propiciou que ela tivesse boas condições e se mantivesse nesse ciclo. É difícil a pessoa que está aqui conseguir migrar para um ponto tão extremo quanto esse, por conta dessa natureza de como a renda se dá.

**[02:21]** Porque existe um perfil de acumulação, e em geral, se a pessoa costuma ganhar R$4.000,00 por mês e investe, ou aplica esse dinheiro, ou tende a fazer ele aplicar em algum investimento, alguma empresa, por exemplo, se ele conseguir uma aplicação de 1% ao mês, ela vai conseguir andar mais para cá do que uma pessoa que está aqui recebendo essa mesma taxa. E o mesmo vale para a pessoa aqui. A pessoa que está aqui aplicando a essa mesma taxa, por exemplo, o passo que ela dá nessa curva é muito maior nesse sentido. Então, a renda, ela tem esse perfil. As pessoas, elas costumam dar passos cada vez maiores nessa curva em função de quanto mais dinheiro tem, ou através das suas condições iniciais de vida, ou mesmo dos seus méritos e tal. Então, eu não quero fazer nenhuma discussão política aqui sobre o que se deve fazer, o que não deve em relação a isso.

**[03:08]** É um assunto muito longo, eu já cansei de discutir isso aí com muitas outras pessoas. Hoje eu estou mais tranquilo em relação a isso. Mas a renda aqui se comporta dessa forma por conta desse perfil. E existem muitas outras variáveis da natureza que têm perfis diferentes. Por exemplo, eu poderia analisar, eu poderia pegar e dar drogas para alguma pessoa, no caso, drogas eu falo aqui fármacos, algum remédio ou alguma coisa, e tentar monitorar no sangue como é que está a exposição desse fármaco ao longo de uma hora, duas horas, três horas. Vocês vão perceber que existe alguma, que esses dados que a gente for coletando, eles vão se comportar de um outro formato. Então, aqui a gente tem curvas do que a gente chama de estudo de fármacos, que é chamado de meia-vida. Ou seja, o tempo médio que esse fármaco vai se degradando no corpo.

**[03:55]** E isso é proporcional a quanto o fármaco tem, por isso que ele tem esse perfil exponencial aqui de queda. Então, para esse tipo de equação, que é uma equação da renda, ou esse tipo de sistema aqui, a gente precisaria de famílias diferentes de funções. Eu não vou entrar em muitos detalhes sobre todas as famílias de funções para distribuições matemáticas que existem. Eu só quero colocar alguns nomezinhos aqui. Em geral, dá para a gente conseguir modelar isso aqui utilizando uma função chamada logNormal. Daria para a gente conseguir modelar esse tipo de processo utilizando uma função chamada Poisson. Ela vai ter uma outra cara, vão ter alguns outros parâmetros que têm que ser otimizados.

**[04:40]** Quero só deixar para vocês essa mensagem, a intuição da coisa. E que caso vocês sintam necessário, percebam que os dados de vocês na prática não têm a cara de uma normal, que a grande maioria do conjunto de dados vai ter. Mas se não tiver, vocês podem recorrer a outros tipos de distribuição que não sejam essa única que a gente veio estudando até agora.

---

← [Propriedades de uma distribuição gaussiana](../m04-probabilidade-e-estatistica/da21-m04-a09-propriedades-de-uma-distribuicao-gaussiana.md) · [Verossimilhança](../m04-probabilidade-e-estatistica/da21-m04-a11-verossimilhanca.md) →
