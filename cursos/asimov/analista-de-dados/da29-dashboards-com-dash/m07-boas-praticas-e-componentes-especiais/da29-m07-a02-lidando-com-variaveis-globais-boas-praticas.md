---
tipo: aula
curso: "Analista de Dados"
disciplina: "Dashboards com Dash"
modulo: "Boas práticas e componentes especiais"
aula: 2
titulo: "Lidando com variáveis globais – Boas práticas"
duracao: "04:59"
status: transcrita
conteudo_id: 1757
video_id: "68c37156-2ef8-4f58-9a75-74a7a16fc06d"
temas: []
---

# Lidando com variáveis globais – Boas práticas

[Analista de Dados](../../00-analista-de-dados.md) › [Dashboards com Dash](../da29-dashboards-com-dash.md) › [Boas práticas e componentes especiais](da29-m07-boas-praticas-e-componentes-especiais.md)

← [Templates especiais para seus projetos](../m07-boas-praticas-e-componentes-especiais/da29-m07-a01-templates-especiais-para-seus-projetos.md) · [Atualizando projetos em tempo real](../m07-boas-praticas-e-componentes-especiais/da29-m07-a03-atualizando-projetos-em-tempo-real.md) →

Material: <https://drive.google.com/file/d/1H3sGGjNUM-ASXB7fCuibI9gUohxcEA54/view?usp=sharing>

## Transcrição

**[00:00]** Pessoal, o restante desse módulo aqui vai ser eu apresentando para vocês alguns detalhes da documentação, tentando reduzir alguns pontos. Eu não vou codificar muito, eu quero só deixar alguns elementos na cabeça, para que não seja novidade quando vocês sentirem algum tipo de problema como esse. Então, eu vou mostrar uma série de componentes, vou mostrar como é que vocês podem utilizar os principais, onde é que vocês podem encontrar auxílio, caso queiram implementar alguma coisa muito específica. A primeira dica que eu vou dar aqui, nessa aula eu vou falar sobre essa parte da documentação do Plotly, que ele fala sobre compartilhamento de dados entre callbacks. E a essência desse artigo, ele até é uma das principais aqui na parte do tutorial da documentação sobre o Plotly, é que ele fala para a gente que é um grande problema a gente tentar trabalhar com variáveis globais.

**[00:48]** O que eu quero dizer com isso? Vamos imaginar que a gente pegou um projeto aqui, como por exemplo o que eu apresentei na última aula, e eu tivesse definido aqui alguma variável, como por exemplo, o global é alguma coisa, por exemplo, pd.readcsv de alguma coisa. Esse tipo de comportamento, ele até é válido quando a gente tem essa variável viva aqui no projeto, só que é muito importante que essa variável global, ela não seja alterada por alguma função e ela fique passeando dentro do nosso projeto, fora do escopo dos callbacks, de forma não original. Ou seja, a gente vai ler ela e garantir uma forma original, ela vai ter uma cara, e se a gente fizer alguma modificação nela aqui, isso pode ser um problema quando a gente coloca esse projeto em produção.

**[01:35]** Por quê? Porque se a gente vir aqui na documentação do Dash, ele fala para a gente que o Dash é uma aplicação que foi feita para conseguir rodar em multiprocessadores. Então, ele diz para a gente que ele é um stateless framework, ou seja, ele não guarda nenhum tipo de variável de estado. E esse tipo de comportamento, de a gente deixar uma variável solta dessa pelo projeto, pode vir a quebrar o projeto quando múltiplos usuários usam ela ao mesmo tempo. Então, uma alternativa que ele dá aqui é o seguinte, nunca tente usar variáveis globais para vocês, por exemplo, fazem um processamento e querem que a variável esteja disponível para outras variáveis. Um exemplo que ele dá aqui nesse caso seria o seguinte, esse tipo de projeto aqui provavelmente não funcionaria. Ele definiu uma variável global aqui, colocou algum app aqui, colocou algum drop-down e ele linkou esse drop-down aqui com esse output dessa div.

**[02:26]** Então, a gente vai ter uma div com um drop-down aqui em cima. Se eu fizer alguma alteração, ele até está dizendo aqui, pegou a variável global, fez uma alteração e retornou alguma coisa. Isso aqui é um problema, porque muitos usuários vindo a usar esse projeto ao mesmo tempo, o computador não vai conseguir dar bem com o fato da variável estar para alguns usuários nesse estado aqui e para outros usuários estar nesse estado aqui, porque alguns usuários vão estar aqui dentro e vai ter alterado essa variável dessa forma e isso aqui pode prejudicar o projeto. Então, uma dica que ele dá, ele criou um componente especial para isso, é o dcc.story. Existem muitas outras formas de a gente fazer isso, o dcc.story é uma que eu acho interessante, que a ideia dela é, vamos supor que a gente carregue uma variável e a gente queira fazer algum tipo de cálculo bem pesado.

**[03:14]** Ele diz para a gente que a gente crie um elemento chamado dcc.story, que vai ser uma caixa invisível, que vai ficar escondida no nosso projeto, lá no canto que ela vai ter um ID. Toda vez que a gente faz algum tipo de operação, a gente até chamou a função arbitrária, que diz load process step, a gente vai pegar esse nosso dado aqui, esse valor, fazer esse cálculo, retornar um data frame limpo e a gente vai transformar esse data frame utilizando true JSON, a gente vai salvar nessa história. Então, essa função aqui, ela vai ser uma função de input, e reparem que o clean data frame, ele não é global, ele só existiu na instância do usuário que está executando ele. Ele vai salvar esse valor aqui, de alguma forma aqui dentro, guarda aqui e quando essa variável for alterada, ela vai servir de input para outros dados.

**[04:07]** Então, um dos exemplos seria o seguinte, a gente carregou algum dado e tem que fazer uma operação que leve muito tempo, toda vez que alguma coisa acontecer. Ao invés do usuário que pediu para aquele cálculo estar sendo feito, alterar a variável global principal, pode ser que outros usuários não queiram isso, ele pode prejudicar o comportamento total. Então, ele sugere usar a Store para vocês pegarem essa variável global, processarem, salvarem na Store. Então, essa aqui é uma estratégia relativamente avançada, eu vou mostrar um exemplo dela quando a gente for desenvolver o aplicativo do Facebook usando o Mei API, e tem outros aplicativos no futuro Movi que também fazem uso disso. Não é a grande maioria dos projetos, a grande maioria dos projetos não vai precisar disso aqui, mas tenham em mente que esse comportamento pode acontecer e tenham medo de variáveis globais, cuidem com elas.

---

← [Templates especiais para seus projetos](../m07-boas-praticas-e-componentes-especiais/da29-m07-a01-templates-especiais-para-seus-projetos.md) · [Atualizando projetos em tempo real](../m07-boas-praticas-e-componentes-especiais/da29-m07-a03-atualizando-projetos-em-tempo-real.md) →
