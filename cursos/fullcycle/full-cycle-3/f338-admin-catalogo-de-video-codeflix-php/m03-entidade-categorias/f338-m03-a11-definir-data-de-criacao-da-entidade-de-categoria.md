---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Entidade categorias"
aula: 11
titulo: "Definir data de criação da entidade de categoria"
duracao: "07:56"
status: transcrita
conteudo_id: 7660
video_id: "9cf3be86-022b-4b0a-8a46-360fc25e861c"
temas: []
---

# Definir data de criação da entidade de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Entidade categorias](f338-m03-entidade-categorias.md)

← [Criar a interface de comunicação da entidade de categoria](../m03-entidade-categorias/f338-m03-a10-criar-a-interface-de-comunicacao-da-entidade-de.md) · [A camada de aplicação na arquitetura limpa](../m04-camada-de-aplicacao-categorias/f338-m04-a01-a-camada-de-aplicacao-na-arquitetura-limpa.md) →

## Transcrição

**[00:00]** Falta mais um ponto aqui para a gente terminar a nossa entidade de categoria, que é o seguinte, vamos abrir ela aqui, deixa eu dar um ctrl p, já tem aqui o nosso id, do tipo id, perfeito, tá bem rico os tipos da nossa entidade, que é assim que tem que ser, temos o name, temos a description, fiz aqui, ok, mas, como a lógica anela, ou seja, quando a gente pensa ela aqui mais ou menos, é basicamente as dadas que a gente vai prestar no banco, embora a gente não tenha que prestar em banco ainda, de certa forma, é importante você ter essa ideia para conseguir então chegar nesses conceitos, chegar na forma correta de trabalhar, então o que está faltando aqui de dados que eu preciso depois para prestar no banco, é a data de criação, então como que a gente pode fazer isso, para lidar com a data de criação, o conceito é semelhante a esse daqui, porque, eu vou, quando criar uma new categoria, se fosse um new categoria, a única coisa que precisa passar é o name, passar o nome da categoria, tudo certo, ok, beleza, ele vai me devolver o id, e ele tem que devolver também a data de criação, então como que a gente pode fazer isso, é bem sendo identificado aqui como diz, usando protected, ele vai ser do tipo dateTime, veja que o PHP tem tipo para trabalhar com isso, se não tivesse, eu poderia criar um objeto de valor, assim como a gente já fez, com dateTime, vou chamar ele aqui de createdAt, e o tratamento pode ser diferente, exatamente como a gente fez aqui, como eu já expliquei isso antes, então

**[01:42]** fica mais fácil a gente fazer agora, beleza, vou montar aqui, então a lógica é a mesma, vamos pegar o nosso createdAt, e eu vou falar o seguinte, quando já existiu alguma coisa, ou seja, eu estou editando, no editar eu vou receber um string com a data que esse dado foi persistido, ou seja, eu não estou criando uma nova data, a data que foi persistida, eu já tenho essa data no banco, então eu preciso converter essa data do string para o tipo dateTime, então eu vou colocar aqui, se diz, dateTime, createdAt, eu vou fazer uma coisa, caso contrário, eu vou criar uma nova data, vou só colocar um string aqui, então eu vou criar um new dateTime, e nesse dateTime eu posso passar o timeZone, várias coisas, o timeZone pega o now, ou seja, agora, vai criar uma data para agora, exatamente como eu quero, exatamente como eu preciso, vai criar isso para mim, não tem problema a gente fazer esse new aqui, já que ele está criando essa data aqui nesse momento, não está acoplando, a gente não está criando aqui mais acoplamento, por incidência de existir, eu tenho que converter isso para o tipo dateTime, como que a gente vai fazer isso?

**[03:07]** Então o que é que a gente vai fazer? Para converter a data do string para esse formato dateTime, basta simplesmente passar essa data no construtor, se eu não passar nada, ele pega o now, ou seja, a data de agora, o currentTime, então eu pego aqui, se o valor for de brand vazio, que o valor é de flúor, ele vai criar uma data já com essa data aqui, perfeito, caso contrário, eu crio um new dateTime, e agora, o que é que muda aqui? Eu posso criar aqui um get, porque quando o return pega o nosso dateTime, ele é um tipo dateTime, ou seja, eu pego o nosso currentTime, ele é um tipo dateTime, beleza, vai funcionar certinho, mas aí lá no, por exemplo, lá no nosso, quando eu fosse utilizar essa categoria aqui, se eu fosse pegar a data, por exemplo, o que que eu precisaria fazer?

**[03:57]** Eu precisaria, neste caso, fazer um formato, então, por exemplo, veja a categoria de repost que a gente fez aqui, eu preciso fazer, nós temos o nosso createAt, que é do tipo dateTime, se não for do tipo dateTime, eu converte para esse tipo de dateTime, e eu preciso fazer isso aqui, em format, e falar que eu quero no formato, ano, mês, dia, hora, minuto, segundo, e isso é o que a gente pode fazer, eu posso utilizar um get para fazer isso, então perceba que a gente tem essas opções, então para fazer isso, a gente pode pôr o nosso próprio atr8, porque eu consigo utilizar isso nos outros lugares também, falar que getDateTime, ou seja, getCreateAt, vai retornar isso aqui, e agora o que que eu pego, retorna aqui, o nosso createAt, põe, vou retornar esse cara aqui, o número de dateTime, posso utilizar o format, para formatar ele para o formato que eu quero, inclusive eu podia perceber aqui o formato, eu quero ir no formato, ano, mês, dia, você coloca os trocinhos, ano, mês, dia, hora, minuto, segundo, legal, e para validar isso, primeiramente eu vou

**[05:37]** dar os testes, esse aqui é o Brunardo, sempre importante dar o teste, ver se continua tudo ok, ou que hora a gente pode dar o nosso teste, inclusive, e validar esses valores, a gente fabrica o nosso teste de categoria, vamos abrir, vamos aqui no nosso teste dos atributos, ele já tem que devolver a data de criação, ele também não pode ser vazio, tem o nosso createAt, volta o teste novo, para ver se continua passando, continua passando, e se você quiser ver esses valores, hoje daqui não vai dar, se algo não ficou claro, sempre importante dar no guardante, para esclarecer, vamos expandir esse terminal, abrir de novo, aqui os dados, veja aqui o nosso createAt, observe, o nosso createAt é justamente um tipo date, temos aqui a data atual, ou seja, o current time, perfeito, e se eu quisesse pegar, por exemplo, a própria data em si, eu posso pegar assim, o createAt, e formatá-lo para o formato que eu quero, é o formato XYZ, então veja que você tem a sua liberdade de fazer isso também, por isso eu preciso fazer mais alguma modificação, no geral não, e aqui no update, no update eu vou passar essa data, ou seja, uma data que já existe, para ver se continuou certo, no teste update, quando eu vou atualizar um registro, eu já

**[07:19]** tenho um ID, e eu já tenho a data que ele foi persistido, então eu vou passar uma data, ou seja, um createAt, vou falar que esse registro foi inserido, um string, exatamente como está no banco, por exemplo, lá no banco vai dar 2023, por exemplo, mês 01, dia 1, hora 12, 12 horas e 2 segundos, perfeito, comprou J, e continua da mesma forma, perfeito.

---

← [Criar a interface de comunicação da entidade de categoria](../m03-entidade-categorias/f338-m03-a10-criar-a-interface-de-comunicacao-da-entidade-de.md) · [A camada de aplicação na arquitetura limpa](../m04-camada-de-aplicacao-categorias/f338-m04-a01-a-camada-de-aplicacao-na-arquitetura-limpa.md) →
