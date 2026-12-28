---
tipo: aula
curso: "Analista de Dados"
disciplina: "Estatística para iniciantes - aprenda a pensar como um analista"
modulo: "Introdução à estatística"
aula: 5
titulo: "Parâmetros, Estatísticas e Intervalo de Confiança"
duracao: "05:15"
status: transcrita
conteudo_id: 71489
video_id: "cee5cacc-dd04-4a75-8f9e-c4558596e54a"
temas: []
---

# Parâmetros, Estatísticas e Intervalo de Confiança

[Analista de Dados](../../00-analista-de-dados.md) › [Estatística para iniciantes - aprenda a pensar como um analista](../da11-estatistica-para-iniciantes-aprenda-a-pensar.md) › [Introdução à estatística](da11-m01-introducao-a-estatistica.md)

← [População vs. Amostra](../m01-introducao-a-estatistica/da11-m01-a04-populacao-vs-amostra.md) · [Estatística descritiva vs inferencial](../m01-introducao-a-estatistica/da11-m01-a06-estatistica-descritiva-vs-inferencial.md) →

Material: <https://drive.google.com/file/d/1H0YGtej01-XPKnGZt8DFZ7jtWqGGgV3l/view?usp=sharing>

## Transcrição

**[00:00]** Fala, pessoal. Bem-vindos de volta. Agora para a gente falar um pouquinho sobre as diferenças entre parâmetro, estatísticas e intervalo de confiança, conceitos que estão super relacionados com os de população e de amostra que a gente viu na última aula. Começando, então, pelo parâmetro. O parâmetro é uma medida, um valor, que vai resumir uma informação relativa a uma população. Esse parâmetro pode ser uma média, pode ser um desvio padrão, pode ser uma porcentagem, qualquer tipo de valor que seja referente a uma característica de interesse que você esteja investigando, mas que é relativa à população, ou seja, ao conjunto total de indivíduos que a gente quer estudar baseado na nossa pergunta de pesquisa. Quanto à terminologia, eles normalmente são representados por letras gregas, então a gente pode ter, por exemplo, o µ, que seria a média populacional, ou então o σ, que representa o desvio padrão populacional.

**[00:52]** E se a gente fosse pensar em um exemplo de pergunta de pesquisa para extrair um parâmetro de uma população, a gente poderia pensar, vamos supor, no segmento de logística. Poderia ser algo como qual o tempo médio de delivery de comida feito no Brasil por aplicativo? Mas qual seria o problema dessa pergunta, ou de extrair esse parâmetro? É que para a gente conseguir essa informação, a gente teria que ter dados de toda essa população de interesse, ou seja, a gente teria que ter dados de todos os deliveries de comida já feitos no Brasil, o que seria uma coisa muito difícil de conseguir. E justamente por isso, os parâmetros, na grande maioria dos casos das populações que a gente está investigando na estatística, eles são valores que são desconhecidos, justamente por essa dificuldade de se obter essa informação, diferente das estatísticas. Então, estatísticas, além do nome da ciência que a gente está estudando, elas também se referem a esses valores que resumem uma informação de interesse, só que relativa à amostra, ou seja, a um grupo muito menor de indivíduos.

**[01:50]** Normalmente, elas são simbolizadas por letras do alfabeto latino, como X barra para média amostral, ou então S para o desvio padrão amostral. E como as estatísticas são, em muitos casos, extraídas de mais de uma amostra da mesma população, os valores dessas estatísticas vão acabar variando entre si, porque dessa população toda eu vou retirar diferentes amostras, cada uma com os seus próprios indivíduos, que claro, todos vão ter essa mesma característica de interesse, mas cada um deles vai expressar em um nível diferente. Então, voltando para o exemplo anterior de logística, que é o que eu citei, em vez de eu querer obter dados de todos os delíveres de comida feitos por aplicativo no Brasil, eu poderia pegar amostras de cada estado e cada amostra de cada estado que eu calculasse uma média, por exemplo, ia ter uma média diferente por N fatores.

**[02:35]** E o que isso quer dizer? Isso quer dizer que as estatísticas vão ter um certo grau de erro comparado com o valor exato do parâmetro dessa população que a gente está estudando, que é normal da amostragem. Ou seja, as estatísticas vão ser uma espécie de estimativa, uma aproximação do valor do parâmetro, e elas podem até chegar muito perto do valor exato, mas dificilmente elas vão coincidir, porque mesmo as minhas amostras sendo representativas, o tamanho delas em relação a toda a população é muito reduzido. E nisso a gente pega um gancho para o terceiro conceito que eu queria apresentar para vocês, que é o de intervalo de confiança. Então, imagina o seguinte, dessa população de delíveres do Brasil inteiro, eu peguei várias amostras, uma de cada estado, e calculei a média de cada uma delas. Cada amostra vai ter uma média diferente, às vezes elas podem coincidir, mas o interessante de observar nisso é que à medida que eu for calculando as médias dessas amostras, vai acontecer um fenômeno em que elas vão se agrupar, se concentrar dentro de uma faixa de valores.

**[03:35]** E muito provavelmente a média da população, que é o parâmetro que a gente está buscando, por mais que ele seja desconhecido, ele vai estar em algum lugar dentro dessa faixa de valores, onde estão se concentrando as médias. Essa faixa de valores é o que a gente chama de intervalo de confiança. É como se eu estivesse dizendo mais ou menos assim, cara, eu não tenho certeza de quanto é exatamente o tempo médio de entrega de comida no Brasil todo, mas baseado na análise de várias das minhas amostras, eu posso te dizer que eu tenho quase certeza que ela está em algum lugar entre esse e aquele valor. Confia em mim? Tá, e o que seria quase certeza? Bom, traduzindo isso para números, na estatística, normalmente a gente trabalha com valores de 95% ou 99% de certeza de que aquele intervalo contém o nosso parâmetro.

**[04:22]** Como a gente chega, como a gente decide esses valores é algo que a gente vai discutir mais lá para frente. O importante de você entender é que existe um intervalo de confiança em que muito provavelmente está o parâmetro que a gente está procurando, mas que a gente desconhece. E que esse intervalo é definido a partir de estatísticas que são retiradas de várias amostras e que vão acabar naturalmente se concentrando nessa faixa se forem coletadas da forma correta. Nos dando uma margem de confiança de que mesmo que as nossas amostras não acertem exatamente o valor do parâmetro, estatisticamente falando, elas estão muito próximas dele, que é o que a gente realmente quer. Nessa aula, a gente vai encerrar por aqui. Eu espero que você tenha entendido esses conceitos, mas se necessário, você pode assistir de novo ou então manda uma pergunta aqui nos comentários que eu vou tentar te responder da forma mais clara possível.

**[05:08]** E na próxima aula, a gente vai discutir a diferença entre estatística descritiva e estatística inferencial. Um abraço e até breve.

---

← [População vs. Amostra](../m01-introducao-a-estatistica/da11-m01-a04-populacao-vs-amostra.md) · [Estatística descritiva vs inferencial](../m01-introducao-a-estatistica/da11-m01-a06-estatistica-descritiva-vs-inferencial.md) →
