---
tipo: aula
curso: "Analista de Dados"
disciplina: "Dashboards com Dash"
modulo: "Asimov Associates – WebApp para gestão de escritório de advocacia"
aula: 8
titulo: "Novos Processos"
duracao: "05:09"
status: transcrita
conteudo_id: 1641
video_id: "ddd21f58-6f46-4e54-b19d-4755728cc8d5"
temas: []
---

# Novos Processos

[Analista de Dados](../../00-analista-de-dados.md) › [Dashboards com Dash](../da29-dashboards-com-dash.md) › [Asimov Associates – WebApp para gestão de escritório de advocacia](da29-m10-asimov-associates-webapp-para-gestao-de.md)

← [Modal novo Processo](../m10-asimov-associates-webapp-para-gestao-de/da29-m10-a07-modal-novo-processo.md) · [Card de Filtros](../m10-asimov-associates-webapp-para-gestao-de/da29-m10-a09-card-de-filtros.md) →

Material: <https://drive.google.com/file/d/1H3sGGjNUM-ASXB7fCuibI9gUohxcEA54/view?usp=sharing>

## Transcrição

**[00:00]** Olá pessoal, sejam bem-vindos a mais uma aula. Nesta aula, cortando um pouco para a tela, nós vamos inserir os nossos dois campos de input que faltam. Como o nosso projeto original sugere, nós temos o campo de local de arquivo e o campo de número de processo. Voltando para o código, nós vamos ter que criar uma linha nova. Eu vou copiar e colar e vou explicando para vocês. Para criar uma linha nova, dentro dessa linha, nós vamos ter duas colunas. Na primeira, nós temos um drop-down. Vocês já sabem que o drop-down tem um ID. Ele não é clearable. A gente vai botar uma class name dele para ele herdar os nossos temas e botar um placeholder para que o usuário possa saber o que está sendo feito lá dentro. E a gente vai criar as options aqui de maneira bem manual. E são opções criadas por mim, tá? O armário principal, o armário 17, a gaveta 2.

**[00:47]** São valores bem arbitrários. Eu defini que essa coluna vai ocupar no mobile tudo. E numa tela média ou larga, vai ocupar 5 de 12 avos do tamanho das colunas dentro dessa row. Também vou botar um padding de 15 pixels para ele ficar um pouquinho mais enxuto dentro dessa coluna, assim como eu apliquei nos componentes anteriores ali assim. Na segunda coluna, eu vou botar um input de texto, como vocês também já conhecem. A gente vai dar um ID para poder manipular ele mais tarde pelos callbacks. Ele tem um placeholder para o usuário. Ele é do tipo de número, afinal, a gente está definindo o número do processo e ele não está desabilitado. Mais para frente, eu vou explicar para vocês o porquê que eu disse aqui que ele não está desabilitado. Numa tela pequena, ou seja, no mobile, ele ocupa tudo.

**[01:35]** E numa tela média ou grande, ele ocupa 7 de 12 avos, beleza? E ele tem um estilo também aqui de padding de 15 pixels. Essa nossa row, ela vai ter uma margem em relação à row de cima de 15 pixels para a gente poder fazer essa separação de leve. Então, vou salvar. Vamos ver como é que está ficando aqui no nosso projeto. Está assim. Agora, a única diferença que tem desse nosso modal para esse modal aqui é esse footer com dois botões. Ah, e também tem essa nossa div aqui, que é o que a gente chama de div de erro, que ele avisa o que está acontecendo dentro desse modal. Então, vamos adicionar div de erro e, na sequência, adicionar o footer. Aqui embaixo, a gente é simplesmente adicionar dentro dessa row mesmo, não tem nenhum problema, vamos adicionar um HTML.h5 e vamos chamar de ID div erro.

**[02:22]** E está feita a nossa div de erro, depois a gente vai alterar a children dela, na verdade, por callbacks, para que a gente possa se comunicar. Aqui abaixo do nosso DBC modal body, que é o que representa esse parênteses, essa chave, a gente vai criar o nosso footer, beleza? E dentro desse nosso footer, a gente tem dois botões. A gente tem o botão de salvar e o botão de cancelar os processos. A gente deu um ID para a gente poder manipular, inseriu a cor de danger e de success, que é vermelha e verde. Vamos salvar, vamos ver como é que está ficando, carregar a página e aqui a gente tem os nossos botões, aqui abaixo do nosso modal, beleza, pessoal? Então, basicamente, esse é o nosso modal de adicionar um processo, só que agora a gente vai ter que adicionar alguns callbacks que ativam esse nosso modal, beleza?

**[03:08]** Como vocês podem ver aqui no código, eu já deixei mais ou menos preparado para vocês que vão fazer junto comigo, a gente tem alguns comentários aqui sobre quais os callbacks que a gente tem. Os callbacks para abrir o modal, como eu tinha explicado anteriormente, o callback para crude de processos, eles vão ter como input o botão de editar. Então, para a gente ter esse botão de editar, a gente vai ter que fazer a geração dos cards lá no arquivo de home, ou seja, no arquivo que é basicamente o arquivo principal, o arquivo que faz todo o programa para a gente. Então, eu só vou fazer esse callback aqui embaixo e mais tarde a gente vai voltar para fazer esses outros dois callbacks que vão ser basicamente os callbacks mais complexos, digamos assim, desse programa. E o que é esse callback aqui de baixo? Esse callback aqui de baixo é um callback para atualizar o drop-down de advogados, afinal, toda vez que a gente adicionar um advogado no nosso sistema, aquele drop-down que ele automaticamente nos dá aos advogados, a gente tem que adicionar esses novos advogados, os valores desses novos advogados para o drop-down.

**[04:04]** Então, o output dele é o advogados envolvidos, que é o drop-down, e as opções dele. E o input é toda vez que o storeADV for alterado, o data do storeADV for alterado, ou seja, o store dos advogados, a gente ativa essa função, que ele transforma o store em um data frame e ele retorna essa iteração de dicionários dos valores de dentro do data frame advogado, da coluna advogado. Voltando aqui para o nosso projeto, a priori não muda nada, mas se a gente adicionar um advogado aqui, a gente vai ter que esse drop-down aqui vai ser atualizado, beleza? Bom, então, pessoal, essa foi a aula. A gente vai ter que voltar nesses callbacks de abrir modal, fechar modal, sobre a questão dos processos lá mais tarde, mas nas próximas aulas, a gente vai fazer o layout da parte principal do nosso programa, que é a tela que fica à direita da sidebar, e lá a gente vai definir quais vão ser os nossos filtros a partir da criação de novos processos, quais vão ser os cards, como eles vão surgir ali na nossa tela e como a gente vai criar isso de maneira iterativa para que a gente tenha um programa bem montado, digamos assim.

**[05:06]** Beleza? Então, vejo vocês na próxima aula e até lá.

---

← [Modal novo Processo](../m10-asimov-associates-webapp-para-gestao-de/da29-m10-a07-modal-novo-processo.md) · [Card de Filtros](../m10-asimov-associates-webapp-para-gestao-de/da29-m10-a09-card-de-filtros.md) →
