---
tipo: aula
curso: "Analista de Dados"
disciplina: "Analisando Dados com Pandas & SQL"
modulo: "Análise de dados de obesidade mundial"
aula: 3
titulo: "Análise de dados de obesidade – pt1"
duracao: "10:44"
status: transcrita
conteudo_id: 1583
video_id: "68b907a6-b5a5-4f77-9674-bf1ff57cdf74"
temas: []
---

# Análise de dados de obesidade – pt1

[Analista de Dados](../../00-analista-de-dados.md) › [Analisando Dados com Pandas & SQL](../da08-analisando-dados-com-pandas-sql.md) › [Análise de dados de obesidade mundial](da08-m08-analise-de-dados-de-obesidade-mundial.md)

← [Funções adicionais](../m08-analise-de-dados-de-obesidade-mundial/da08-m08-a02-funcoes-adicionais.md) · [Análise de dados da obesidade – pt2](../m08-analise-de-dados-de-obesidade-mundial/da08-m08-a04-analise-de-dados-da-obesidade-pt2.md) →

Material: <https://drive.google.com/file/d/18emrDlJKMo_zojpm3WCJVFli4cZ1kJdE/view?usp=sharing>

## Transcrição

**[00:00]** Bem-vindos à primeira parte da nossa aula de resolução dos nossos projetos. Então, eu vou começar aqui resolvendo o projeto de obesidade entre adultos nos anos de 1965 e 2016. Então, na última aula eu já tinha feito a leitura desse arquivo, utilizando o nosso pd.read.csv e eu tinha feito a importação para o Colab. Então, lembre-se, se vocês fizerem a importação do arquivo para o Colab, vocês não precisam colocar nenhuma pasta aqui dentro, mas caso o Colab de vocês desligue ou essa sessão aqui se interrompa, o arquivo é deletado, vocês têm que fazer o upload de novo. Então, feito a leitura aqui, a gente vai ter alguns probleminhas nos nossos dados. Primeiro deles, eu vou mostrar para vocês o que acontece em algumas das colunas. Vou colocar aqui year e reparem que a leitura dele foi feita corretamente, o pandas entendeu isso como int64.

**[00:52]** Obesidade, como ele foi todo bagunçado, e obesidade ele é, com esse percentual um pouco complicado aqui, isso até é um ponto importante. Quando a gente tem, aliás, não tem percentual nada. Confundi. Aqui ele diz que ele é um objeto. O que significa ser um objeto? Se eu pegar um valor especificamente e ver o tipo desse cara, muitíssimo provavelmente vai ser ou vai ser uma string, todos vão ser uma string, ou aquela coluna vai ter uma ou outra entrada string. E é importante que a gente manipule isso. Então, eu vou precisar pegar, infelizmente nesse caso, essa informação aqui do intervalo de confiança não me serve, eu preciso trabalhar com o valor médio. Então, eu vou tocar fora essa informação, vou pegar esse 0.5 aqui e vou transformar isso aqui em float para toda a coluna.

**[01:44]** Existem alguns dados que não foram possíveis de terem sido coletados nesse DataFrame, vocês vão reparar que eventualmente vai acontecer da gente ter um no. Então, eu vou pegar esse mesmo DataFrame aqui. Isso eu estou dizendo porque eu já dei uma olhadinha nos dados antes. Acho que é uma das primeiras coisas que eu sempre gosto de fazer é pegar os dados e olhar, coluna por coluna, quais são as descrições dos dados, o que tem ali dentro. Dá essa olhadinha básica nos dados, usando as funções de manipulação que eu mostrei para vocês na primeira aula, para vocês sentirem e verem o que vocês vão ter que fazer para poder começar a trabalhar. Dificilmente os dados vêm muito limpos assim. Nesse caso aqui, eu vou utilizar um ValueCounts. Então, reparem que a gente tem aqui um NoData.

**[02:29]** Então, além de terem todos os dados, existem 504 ocorrências de países em certos anos que não foram possíveis de serem coletados. A gente vai ter que tocar fora essa informação também, ela vai nos atrapalhar se a gente manter isso. Primeiro ponto. E reparem que a gente tem aqui, nas nossas colunas, a gente tem uma série de coisas. A gente tem Anamid, Country. Isso aqui não me serve, posso tocar fora. Esse percentual aqui eu acho que vai me atrapalhar, vou tocar fora também, vou tentar organizar isso de uma outra forma. E o resto a gente pode trabalhar dessa forma. Então, vamos lá. O que eu faço aqui agora? Vou colocar uma célula. Primeiro ponto. Eu vou começar deletando essa coluna que não me serve, o Anamid, aqui dentro.

**[03:17]** E simples, está deletado. Próximo passo. Eu vou pegar e eu vou criar uma coluna que eu vou chamar simplesmente de obesidade. E o que ela vai ser? Reparem que a gente tem, entre o valor que nos interessa e aquele colchete, a gente tem um espaço. Esse espaço aqui, se eu trabalhasse com o dado nesse formato, eu poderia usar uma função das strings chamada split, que ela pega uma string, quebra em múltiplas ocorrências num ponto de corte e retorna uma lista com pequenas strings dentro dessa lista. O que eu quero dizer com isso? Se eu aplicasse o split aqui dentro e passasse como parâmetro o espaço, ele retornaria uma lista contendo este valor aqui e o valor dentro dos colchetes, eles foram separados naquele ponto de corte que é o espaço.

**[04:14]** Uma vantagem do string, desse método, é que por padrão ele separa em espaços, então não precisaria passar nenhum parâmetro para a função, ele retorna da mesma forma. Então, o que a gente quer fazer? Eu vou pintar o data frame de novo aqui, para que a gente pense junto. A gente tem aqui uma série de no data, que tem os dados nesse mesmo formato. Eu preciso criar uma função que use o conceito do split, que eu mostrei aqui em cima, toque fora o que eu não quero e pegue apenas a parte que me interessa. Eu posso fazer isso de duas formas. Eu posso fazer isso criando uma função que faz isso, ou eu posso simplesmente pegar e usar o método apply, que é isso que eu vou fazer, passando uma função lambda dentro dele.

**[05:05]** Então, o que eu faço aqui? Eu vou copiar essa célula, vou digitar .apply, vou criar uma função lambda x, e o que essa função tem que fazer? Todas elas vão receber uma string uma a uma. O x aqui, cada vez que essa função for aplicada, ele vai receber primeiro esse valor aqui, depois esse valor aqui. Então, eu posso fazer a função aqui dentro, partindo do princípio que eu estou recebendo esse valor dessa forma. 05, espaço, 02, com essas mesmas configurações. O que eu faço aqui vai ser uma string, então. Para isso, eu vou aplicar o método .split e reparem que o método .split retorna uma lista. Eu não quero essa lista, eu quero só o primeiro valor da lista, que é o número de interesse.

**[05:51]** Então, eu posso simplesmente acessar o índice 0 dessa minha lista. Ao executar isso aqui, eu vou mostrar para vocês o resultado, a coluna o best. E a gente tem agora os valores. Porém, os valores estão do tipo objeto, eles não estão do tipo float. Então, o que eu faço? Eu preciso converter isso aqui em float. Porém, se eu der novamente um value counts, vão reparar agora que a gente fez a mesma coisa para o no data, a gente tocou fora o data, porque também tinha um espaço entre os dois. Ficamos só com o no. Então, eu preciso tirar fora esse no aqui. Como é que a gente faz isso? Tem muitas formas. Uma das formas que eu pensei aqui para essa aula, eu vou usar o .loc. O que eu vou usar o .loc?

**[06:36]** Lembre que o .loc faz uma seleção em índices, baseados ou numa regra, ou numa lista, numa series de booleanos, e assim por diante. Nesse caso, eu vou passar aqui uma series de booleano, que é isso aqui. Só que eu preciso converter isso aqui em booleano. Isso aqui agora está em string, que nem a gente tinha visto anteriormente. Como é que eu converto isso aqui em booleano de uma forma que me interesse? Para isso, eu vou perguntar, isso aqui é igual a no? Então, ele vai só retornar true nos índices na qual for igual a no. Do contrário, retorna false. E esta seleção aqui só vai voltar, vai ser reduzido, o data frame tem esse tamanho, ele vai passar para um tamanho menor, sempre nos pontos de no.

**[07:23]** O que eu faço com isso agora? Eu pego e acesso a coluna obesity, porque se vocês lembrarem, o .loc permite que a primeira regra dele atue nos índices, e a segunda regra atue nas colunas. E eu vou substituir isso aqui por np.nan. Eu acho que... Ah não, numpy foi importado aqui em cima. Eu vou colocar um nan aqui dentro. E agora eu vou executar essa célula aqui. E por que eu fiz isso? Porque eu vou colocar o np.nan e vou dar um dropnar nele. E aqui no final eu posso simplesmente definir obesidade como sendo obesidade.dropnar. Eu quero tocar fora aqueles valores lá. Então eu redefini a minha coluna. Agora vamos ver a cara final disso aqui. A gente tem os valores.

**[08:09]** Não sei ainda se eles foram convertidos para float, eu acredito que não. Acho que o Colab não faz isso. Está feito, os valores estão aqui. Ainda são object. Só que se eu der um value count, eu não tenho mais no. Então agora se eu tentar aplicar uma transformação disso aqui para float, vai funcionar. Que é o que eu vou fazer agora. Então eu vou colocar aqui obesidade. Vai ser igual a obesidade. Opa. Vai ser igual a obesidade.apply. Lambda x. Float x. E eu vou fazer a mesma coisa para o year. Só que o year eu vou transformar em inteiro.

**[09:02]** Então aí agora a gente tem o year em inteiro, a gente pode manipular esse dado, a gente tem obesidade como número. E ficou essa coluna final aqui que eu vou deixar, não vou trabalhar com ela. A última coisa que eu vou fazer, eu vou definir como index o year. E eu vou colocar um em place true. Isso aqui vai ser útil depois para algumas manipulações que a gente for fazer. Então está limpo nossos dados, agora a gente pode começar a trabalhar e responder as perguntas. Aqui eu acho que eu fiz, eu executei e fiz as respostas antes das perguntas. Eu vou deletar isso aqui. Eu vou mover. Vamos ver como é que move. Vou mover para cá. Perfeito. Então aqui eu posso deletar essa célula.

**[09:48]** Próxima pergunta. Qual o percentual médio de obesidade por sexo no mundo, no ano de 2015? Então essa pergunta aqui, ele quer que a gente faça uma operação bem simples. É uma seleção bem simples. Simples como operação de groupby. Primeira coisa, eu preciso retornar um DataFrame que contenha só informações do ano de 2015. Como é que eu faço isso? Eu abro um rochete, coloco aqui o DataFrame quando o year for igual a 2015. Se eu executar, aqui no caso, a gente definiu o year como índex, então preciso perguntar quando que o meu índex é igual a 2015. Está feito, a gente tem um DataFrame só com 2015 aqui. Agora eu vou agrupar por sexo. Opa. E vou aplicar o método .min. Quero ver a média de obesidade por sexo no ano de 2015.

**[10:36]** Então mulheres, 22%, homens, 15% e ambos os sexos, aproximadamente a média dos dois.

---

← [Funções adicionais](../m08-analise-de-dados-de-obesidade-mundial/da08-m08-a02-funcoes-adicionais.md) · [Análise de dados da obesidade – pt2](../m08-analise-de-dados-de-obesidade-mundial/da08-m08-a04-analise-de-dados-da-obesidade-pt2.md) →
