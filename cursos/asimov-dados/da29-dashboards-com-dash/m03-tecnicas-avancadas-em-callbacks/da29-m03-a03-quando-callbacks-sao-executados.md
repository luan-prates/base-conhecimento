---
tipo: aula
curso: "Analista de Dados"
disciplina: "Dashboards com Dash"
modulo: "Técnicas avançadas em callbacks"
aula: 3
titulo: "Quando callbacks são executados?"
duracao: "03:22"
status: transcrita
conteudo_id: 1859
video_id: "da119b97-d765-42f1-9a66-87b4655d561d"
temas: []
---

# Quando callbacks são executados?

[Analista de Dados](../../00-analista-de-dados.md) › [Dashboards com Dash](../da29-dashboards-com-dash.md) › [Técnicas avançadas em callbacks](da29-m03-tecnicas-avancadas-em-callbacks.md)

← [Callbacks em cadeia](../m03-tecnicas-avancadas-em-callbacks/da29-m03-a02-callbacks-em-cadeia.md) · [Lidando com variáveis globais – Callbacks](../m03-tecnicas-avancadas-em-callbacks/da29-m03-a04-lidando-com-variaveis-globais-callbacks.md) →

Material: <https://drive.google.com/file/d/1H3sGGjNUM-ASXB7fCuibI9gUohxcEA54/view?usp=sharing>

## Transcrição

**[00:00]** Então, agora que vocês chegaram até aqui, eu posso discutir um ponto importante, que é, quais são as regras que determinam o momento no qual os nossos callbacks são executados? Provavelmente, pelo que vocês imaginem até agora, devam estar imaginando, um callback sempre é executado quando a gente altera o input dele. Só que, na verdade, eu quero apresentar aqui que existem quatro regras para que os nossos callbacks sejam executados. E eu vou começar aqui com um projetinho que estava rodando anteriormente, o do state, que é este aqui. Onde a gente tem dois inputs e uma div aqui embaixo, e eu vou atualizar esse meu projeto. Então, ao atualizar, reparem que aqui eu já tenho um texto encaixado na minha div. Só que esse texto aqui, ele não foi definido na minha div, ele foi definido nesse callback aqui embaixo.

**[00:48]** Então, vocês devem estar percebendo, provavelmente, esse callback aqui, ele já foi executado, mesmo que eu não tenha alterado esse cara e esse cara no começo do projeto. E aí vai a nossa primeira regra. Todos os callbacks do nosso projeto são executados na primeira vez que o nosso projeto carrega. Então, reparem que aqui, essa função, ela está preenchida, esse texto está preenchido, porque esse callback aqui foi chamado. Isso é uma regra padrão do projeto do Dash, que é, ele monta o layout, ele monta os callbacks e ele executa todos os callbacks. Muitas vezes, pode acontecer de vocês perceberem que tem umas mensagenzinhas de erro aqui, dizendo que tal NAN type não foi encontrado, alguma coisa com NAN. É que ele saiu executando todos os callbacks, mas nem sempre ele vai ter as informações dos inputs já calculadas.

**[01:36]** Isso é uma coisa importante que o Dash faz e que vocês têm que ter em mente. Essa é uma regra que eu acho que mais gera erro, mais gera confusão. Mas entendendo que todos os callbacks são executados para o primeiro, vocês conseguem lidar com essas questões no futuro. Depois eu até mostro um jeitinho de vocês conseguirem evitar que os callbacks sejam executados. A segunda regra para um callback ser executado é quando a gente sai editando coisas aqui. Por exemplo, eu estou colocando textos aqui e ele está executando a função, porque o meu input está sendo alterado. Então, a segunda regra diz que todos os callbacks são executados por interação direta do usuário. A terceira regra fala que todos os callbacks também são executados por interação indireta do usuário. Ou seja, lembrem que eu estou alterando o Canadá aqui e ele altera esse elemento aqui.

**[02:26]** Só que esse elemento, uma vez que ele é alterado, ele também chama essa função. Então, existe uma relação deste elemento de cima com essa div aqui de baixo, indireta. Porque a relação direta entre este e esse e esse está lincado com esse. Então, operações indiretas também chamam o callback. E a última regra, que é uma regra bem rara, eu só executei até agora na plataforma em um projeto, que é o projeto do calendário, que é quando alguma div nossa, que é quando algum callback nosso cria dinamicamente algum outro elemento. Então, se por ventura eu tivesse um elemento aqui, essa troca aqui fosse criando outros elementos, outras coisinhas aqui. Todos os callbacks que estariam associados a isso seriam executados, porque eu estou criando novos elementos.

**[03:13]** Então, tenha em mente essas quatro regras, elas são bem importantes para que vocês consigam entender na totalidade o projeto de vocês.

---

← [Callbacks em cadeia](../m03-tecnicas-avancadas-em-callbacks/da29-m03-a02-callbacks-em-cadeia.md) · [Lidando com variáveis globais – Callbacks](../m03-tecnicas-avancadas-em-callbacks/da29-m03-a04-lidando-com-variaveis-globais-callbacks.md) →
