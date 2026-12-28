---
tipo: material
curso: "Analista de Dados"
disciplina: "Estatística para iniciantes - aprenda a pensar como um analista"
modulo: "Estatística inferencial"
aula: 4
titulo: "Tipos de Amostragem e cálculo amostral"
duracao: ""
status: material
conteudo_id: 71494
video_id: ""
temas: []
---

# Tipos de Amostragem e cálculo amostral

[Analista de Dados](../../00-analista-de-dados.md) › [Estatística para iniciantes - aprenda a pensar como um analista](../da11-estatistica-para-iniciantes-aprenda-a-pensar.md) › [Estatística inferencial](da11-m03-estatistica-inferencial.md)

← [Teorema central do limite](../m03-estatistica-inferencial/da11-m03-a03-teorema-central-do-limite.md) · [Significância estatística](../m03-estatistica-inferencial/da11-m03-a05-significancia-estatistica.md) →

Material: <https://drive.google.com/file/d/1H0YGtej01-XPKnGZt8DFZ7jtWqGGgV3l/view?usp=sharing>

## Conteúdo

##### Revisando: o que é amostragem?

É o processo de selecionar um grupo de indivíduos que seja representativo de uma população, a fim de estudar um fenômeno ou característica de interesse. Em geral, não temos acesso a dados de toda uma população de interesse, por isso recorremos a uma amostra com menos indivíduos.

A vantagem de utilizar uma amostra é a economia de recursos e de tempo na realização desse tipo de estudo/pesquisa, e a manipulação dos dados é mais simples e menos sujeita a erros. No entanto, utilizar amostras nos deixa sujeitos a uma margem de erro. Assim, estamos trocando precisão por um custo e tempo menores.

Por isso, é importante entender os métodos de amostragem para garantir que essa amostra seja o mais representativa possível dessa população, e buscar reduzir ao máximo essa perda de precisão. Uma má seleção da amostra pode afetar e muito os resultados.

Lembrando: o tamanho de uma população é algo relativo, e depende muito de qual é seu “objeto de pesquisa”. Por exemplo: “Qual é a duração média das baterias dos carros elétricos?”. A minha população seria TODOS os carros elétricos, da qual seria inviável extrair todos os dados disponíveis. Neste caso, utilizar a amostragem é indispensável.

Porém, se reformularmos para: “Qual é a duração média das baterias dos carros elétricos em Porto Alegre”. Assim restringimos consideravelmente nossa população, e talvez seja até possível conseguir dados de todos os automóveis.

##### Métodos de Amostragem

Os métodos de amostragem podem ser divididos em dois grupos: amostragem probabilística e não-probabilística.

Métodos de amostragem probabilística incluem:

- Amostragem aleatória simples: selecionamos aleatoriamente membros da população, e todos têm a mesma probabilidade de serem escolhidos.
- Amostragem sistemática: são selecionados representantes seguindo um sistema específico, *e.g.:* de uma lista de 10.000 indivíduos, seleciona-se 1 a cada 10 dentro da lista.
- Amostragem estratificada: a população é dividida em “estratos” ou subgrupos, com base em algum critério (sexo, idade, gênero, grau de instrução, ou qualquer outro). Assim, são selecionados, também de forma aleatória, representantes de cada subgrupo. Existem diferentes formas de selecionar esses representantes: 

   - Uniforme: seleciona-se o mesmo número de representantes de cada subgrupo.
   - Proporcional: seleciona-se um número proporcional de representantes, baseado na parcela da população que aquele subgrupo representa.
   - Ótima: Nesse caso, além de um número proporcional de representantes, considera-se a variabilidade (desvio-padrão) da característica ou fenômeno de interesse dentro daquele subgrupo. Subgrupos com maior variabilidade necessitam de uma amostra maior.
- Amostragem por conglomerados: se a população é organizada por *clusters* ou conglomerados naturalmente (normalmente através do espaço, como bairros numa cidade), pode-se selecionar aleatoriamente conglomerados a serem analisados.

Por outro lado, temos os métodos de amostragem não-probabilística, que são:

- Amostragem por conveniência: é uma seleção não aleatória, onde os indivíduos são selecionados por facilidade de acesso ou disponibilidade imediata.
- Amostragem intencional: são selecionados indivíduos deliberadamente, de acordo com seu julgamento.
- Amostragem por cotas: defini-se previamente cotas para subgrupos da população (ex.: sexo, faixa etária, escolaridade) e os indivíduos são selecionados por conveniência até completar cada cota, **sem sorteio aleatório**.

Métodos **probabilísticos** oferecem maior **validade estatística**, sendo a escolha mais adequada quando o objetivo é **generalizar resultados**, estimar parâmetros populacionais, etc. Exigem mais custo, planejamento e dados estruturados, mas sustentam decisões analíticas de alto impacto.

Métodos **não probabilísticos**, por sua vez, priorizam **agilidade operacional** e **viabilidade prática**. São úteis em **exploração inicial**, prototipagem, estudos pilotos e contextos com restrições severas de tempo ou acesso, porém **limitam inferência estatística** e ampliam o risco de vieses, exigindo cautela na interpretação e comunicação dos resultados.

Com relação ao tamanho ideal de uma amostra: isso depende muito de qual é seu objetivo de estudo. Em estatística aplicada — especialmente no contexto da ciência e análise de dados — o tamanho amostral não é um valor arbitrário, mas uma **decisão técnica** que impacta diretamente a **qualidade das inferências**, a **confiabilidade dos resultados** e o **custo computacional e operacional** das análises.

Em resumo, amostras muito pequenas tendem a gerar **estimativas instáveis**, com baixo poder estatístico e maior risco de conclusões equivocadas. Por outro lado, amostras excessivamente grandes (por exemplo, centenas de milhares de indivíduos) podem resultar em **custo desnecessário**, aumento do tempo de processamento e detecção de efeitos estatisticamente significativos, porém **irrelevantes do ponto de vista prático.** Quando as amostras são grandes demais, qualquer diferença entre os dados pode ser acusada como estatisticamente significativa, mas será que o efeito prático disso é tão impactante assim? Possivelmente não.

Portanto, utilizar um tamanho adequado de amostras é muito importante. Normalmente, em estatística, quando trabalhamos com amostras na casa das centenas até alguns milhares de indivíduos/obervações, já alcançamos um valor excelente de amostra. Especialmente na parte de análise de dados, não é incomum que empresas ou grandes organizações tenham bancos de dados com esse número de linhas de informação. O “tamanho” de uma amostra raramente será um problema, nesse contexto.

---

← [Teorema central do limite](../m03-estatistica-inferencial/da11-m03-a03-teorema-central-do-limite.md) · [Significância estatística](../m03-estatistica-inferencial/da11-m03-a05-significancia-estatistica.md) →
