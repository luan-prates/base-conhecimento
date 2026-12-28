---
tipo: aula
curso: "Analista de Dados"
disciplina: "Dashboards com Dash"
modulo: "Asimov Associates – WebApp para gestão de escritório de advocacia"
aula: 11
titulo: "Ids Dinâmicas"
duracao: "05:37"
status: transcrita
conteudo_id: 1623
video_id: "0eac7c58-0f9c-4574-b30f-d6624a4ebc52"
temas: []
---

# Ids Dinâmicas

[Analista de Dados](../../00-analista-de-dados.md) › [Dashboards com Dash](../da29-dashboards-com-dash.md) › [Asimov Associates – WebApp para gestão de escritório de advocacia](da29-m10-asimov-associates-webapp-para-gestao-de.md)

← [Gerando cards por funções](../m10-asimov-associates-webapp-para-gestao-de/da29-m10-a10-gerando-cards-por-funcoes.md) · [Gerando os cards](../m10-asimov-associates-webapp-para-gestao-de/da29-m10-a12-gerando-os-cards.md) →

Material: <https://drive.google.com/file/d/1H3sGGjNUM-ASXB7fCuibI9gUohxcEA54/view?usp=sharing>

## Transcrição

**[00:00]** Fala pessoal, sejam bem-vindos a mais uma aula do projeto da Asimov Associates. Na aula anterior, eu falei para vocês que a gente ia gerar os botões dos nossos cards, que eles iam pertencer a um grupo de IDEs, desses cards que vão ser gerados por iteração. Então, sem mais delongas, vamos direto para a tela, direto para o código. A gente parou aqui na aula passada. Eu vou copiar e colar o código que tem os nossos botões, porque eu acho que a parte da geração de botões em si, vocês já sabem. Então, eu vou copiar e colar esse código e vou explicando pouco a pouco. Tendo copiado o código aqui, vou dar uma explicada para vocês, vou dar uma separada, até para ver qual o código que a gente colou. Então, a gente criou uma row, uma coluna, como vocês já sabem. Criamos um dbc.button. Na sequência aqui, a gente criou um html.i para botar o nosso ícone. E esse ícone aqui, um fa-pencil, ele é um lapisinho, então ele vai nos referenciar ao modo de edição.

**[00:50]** E fa2x significa que o ícone vai ter o dobro do tamanho. O estilo dele é uma cor preta, o tamanho do botão é pequeno, sm referente a small, e o outline é só o estilo do botão, beleza? E aqui está a parte que a gente quer aprender na linha 118, o id desse nosso botão. Os ids que vocês estão acostumados são os ids mais básicos, que na verdade eles só são uma string, que a gente vai usar essa string para puxar o componente mais tarde por um callback. Mas nesse caso, como vocês podem ver aqui na tela, a gente tem um dicionário dentro desse nosso id. Esse dicionário vem com duas chaves e dois valores. A primeira chave é o tipo dessa nossa id, e a nossa segunda chave é o índex desse nosso id. O tipo, ele é basicamente o grande grupo a que esses botões pertencem.

**[01:36]** Esse nosso primeiro botão, ele pertence ao grupo de editar o processo. E o índex é o que vai nos permitir identificar qual o processo que a gente quer editar. Então, quando a gente estiver fazendo callback e a gente quiser identificar quem chamou esse callback, a gente vai receber, através de uma série de comandos, a gente vai receber um dicionário onde ele nos conta qual é o título desse callback e quem especificamente chamou esse callback. Então, a gente pode receber, por exemplo, type editar processo index 28. Então, a gente sabe que 28 é o número do processo e a partir disso a gente pode ir lá no nosso DataFrame do Pandas e extrair ou editar essas informações. Então, feito isso, a gente especificou que a nossa coluna ocupa 2 de 12 avos em qualquer caso de tela. A gente cria uma segunda coluna, novamente um dbc.button.

**[02:22]** A diferença aqui é que o nosso ícone é um fa-threshold, ou seja, é um lixinho que a gente quer que signifique a remoção de um processo. A cor dele também é preta, o tamanho é pequeno e ele tem o estilo de outline. O id aqui, o nosso grande grupo, é o editar processo e o nosso index também vai ser o número de processo extraído diretamente do DataFrame. Vocês podem estar achando estranho que esses dois valores são iguais de index, aí não teria muita diferenciação, mas o que vocês têm que lembrar é que quando a gente começou a fazer essa função, gerarCardProcesso, a gente pretende chamar essa função de geração de card de processo quando a gente estiver dentro de um callback. Ou seja, o callback vai ser ativado a partir de filtros ou a partir de todos os processos que a gente quer mostrar na tela ou quando recarrega a página, tanto faz.

**[03:07]** E a gente quer que ele itere pelo nosso DataFrame e nos gere cada card para cada processo. Então é por isso que esse valor aqui sempre vai ser único. Ele vai ser sempre o número de processo que a gente estiver passando pelo DataFrame. Vai ser uma iteração. Então, essa aqui também vai ocupar 2 de 12 avos, essa coluna. Eu botei um estilo nessa row. O display dele é flex, ou seja, ele é mais maleável, como eu tinha explicado na aula passada. E eu vou justificar todo esse conteúdo ao final da row. Ou seja, ao invés do conteúdo estar centralizado ou estar à esquerda, que é o default dele, esse nosso conteúdo vai estar lá na direita do card, como vocês podem ver aqui no projeto já concluído. Os ícones estão sempre à direita do nosso card. Feito isso, o que falta a gente aplicar? A gente vem aqui no nosso colchete, nos nossos parênteses, que está instanciado o nosso card.

**[03:59]** Como vocês podem ver, a linha segue até o dbcCard lá em cima. A gente vai vir aqui e a gente vai botar que o style dele é igual a cardStyle, que a gente definiu lá em cima anteriormente. E o className dele vai ser card, padrão. É aqui que a gente está botando esse className para a gente poder atribuir alguns estilos para o CSS mais tarde. Agora a gente vai vir aqui, o que a gente está editando? A gente está editando a row principal desse nosso card. E a gente vai dar um estilo para essa row. Essa row vai ter uma margem superior de 12 pixels, só para separar ali do topo do nosso card. Então, feito isso, o que falta para a nossa função? A gente gerou todo o card como a gente queria, o que falta? Falta a gente retornar esse card, porque a gente botou aqui em cima que o cardProcess é igual a tudo isso aqui.

**[04:48]** Então, a gente vai vir aqui embaixo e vai dar um return cardProcess. Beleza? E está feita a nossa função. É só isso, entre aspas. Mas essa é a nossa função. Então, essa foi a nossa aula sobre os botões com os IDs dinâmicos que vão ser usados posteriormente para ativar os nossos callbacks. E nas próximas aulas a gente vai fazer os callbacks, a gente vai fazer a ingestão de dados, o tratamento de dados. Aí sim a gente vai poder abrir o nosso modal de novo processo, porque até agora a gente não consegue. Afinal, ele só poderia ser aberto se dentro do nosso callback também tivesse o botão de editar processo. Então, vejo vocês na próxima aula. As próximas aulas vão ser mais densas. Eu preciso que vocês prestem bastante atenção. Qualquer dúvida deixa nos comentários ou vai lá no nosso servidor do Discord, que a gente está sempre lá para atender vocês.

**[05:34]** Beleza? Um abraço.

---

← [Gerando cards por funções](../m10-asimov-associates-webapp-para-gestao-de/da29-m10-a10-gerando-cards-por-funcoes.md) · [Gerando os cards](../m10-asimov-associates-webapp-para-gestao-de/da29-m10-a12-gerando-os-cards.md) →
