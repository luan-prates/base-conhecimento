---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "CLI"
aula: 2
titulo: "Exportar dados do elasticsearch para a base de testes"
duracao: "07:57"
status: transcrita
conteudo_id: 11214
video_id: "285e79a3-ac1a-41f8-bc18-cdc94dbde206"
temas: []
---

# Exportar dados do elasticsearch para a base de testes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [CLI](f339-m12-cli.md)

← [O que vamos fazer neste capítulo](../m12-cli/f339-m12-a01-o-que-vamos-fazer-neste-capitulo.md) · [Mudar a interface do elaticsearch para criar índices](../m12-cli/f339-m12-a03-mudar-a-interface-do-elaticsearch-para-criar.md) →

## Transcrição

**[00:00]** Então o que a gente vai fazer agora? Nós vamos pegar dados do Elasticsearch e importar esses dados pra dentro do nosso projeto, ou seja, a gente quer um arquivo .csv, por exemplo, ou qualquer, tanto faz a extensão pra gente, e salvar esses arquivos dentro do nosso projeto pra que a gente utilize depois esse dump, pra justamente fazer os testes de forma controlada. Então pra fazer isso, primeira coisa, nós vamos criar o nosso comando, ou seja, a gente não tem o nosso comando ainda hoje. Vamos fazer isso. Vamos clicar aqui, PHP item, e tem aqui dois pontos, comand, eu chamo ele de, por exemplo, import data elasticsearch, no caso é export. Beleza, criou aqui pra gente. Então aqui a gente faz a assinatura dele, ele sugere que você coloque o prefixo app, pode ser, ai o nome aqui é jpeg export data elasticsearch, perfeito, pode deixar assim também. Ai eu posso receber aqui, não só posso, como eu vou receber um parâmetro, que é justamente um índice, um argumento, ou seja, qual o índice do elasticsearch que eu quero importar os dados. Vai ser daqueles categorias, vai ser do de produtos, vai ser do de, enfim. Vou receber isso, aqui simplesmente na descrição, bem fácil, é um comando que você vai lá e no Largo, export, e aqui dentro

**[01:41]** de handle, nós escrevemos nossa lógica. Primeira coisa que eu vou fazer, vou pegar o índice, a gente pega a parte do argumento, o nome que a gente colocou ali, índice, índice, e com isso agora a gente consegue trabalhar com a dinâmica, utilizando novamente o elasticsearch. A gente já tem o nosso client, a interface do client do elasticsearch, então se eu criar aqui um constructor que eu consiga importar ela aqui, super importante aqui, dica pra vida, já faz aqui um parent, construct, sem isso daqui vai dar erros, e as vezes a gente fica pensando o que é o erro, e o erro é simples, simplesmente porque não importou o constructor do Python. Enfim, então que eu consigo já injetar aquele nosso client do elasticsearch, a nossa class, o nome dela aqui, o nome da nossa class mesmo, é, Elastic Client Interface, esse cara aqui. Pronto, então a gente já declarou aqui a nossa propriedade, ou seja, a gente já importou, esse cara já faz o bind pra gente tudo certinho, de forma que a gente nem sabe quem está implementando esse drive aqui, a gente simplesmente trabalhou

**[03:22]** com a interface, algo super importante, e agora aqui, a gente vai dis, client, ElasticClient, lá tem um método search, onde a gente passa os parâmetros, que é justamente o índice, e o índice recebe esse índice que a gente recebeu como argumento. Isso daqui devolve um array de dados pra gente, chamado, por exemplo, de, vamos chamar aqui, response, aí você já poderia dar um dd, já viu como trabalha isso, como trabalha essa dinâmica, especialmente em nossos repositórios, então se eu fizer aqui, olha, o response, nós temos os hits, além de hits, temos um array com os hits, ou seja, com todos os dados retornados.

**[04:11]** Eu já tenho essa lógica aqui pronta, e ela já está comentada aqui, basicamente é, a gente faz um loop pra percorrer cada item, aqui a gente simplesmente vai comentar aqui também, a gente faz um HTTP builder carry, simplesmente pra converter esse array em um carry builder, que é, aí você vai debugando aqui, olha, dar um dd nesse content, só pra ver como é que ele funcionou, vamos fazer um rlencode, e aqui depois a gente troca o sinal de igual, por dois pontos, que é simplesmente porque eu trabalhei essa dinâmica dessa forma. Se a gente tiver, por exemplo, uma coluna name, ou uma coluna description, ele coloca coluna, dois pontos, valor, e assim por diante, dessa forma que a gente consegue trabalhar com a dinâmica, onde eu aproveito esse comando aqui, tanto para o nosso índice de categorias, de vídeos, etc.

**[04:58]** Isso é pra finalizar, já que eu vou trabalhar no padrão CSV, eu vou substituir aqui, onde eu tiver isso, por vírgula, que aí é o padrão CSV, você consegue abrir esse arquivo em uma planilha, por exemplo. Beleza? Poderia fazer até tudo dentro aqui, dentro desse mesmo linha. Tá tudo comentado, no final a gente vai salvar esse arquivo, dentro de testes, com o nome de imported, com o nome do índice, no final a gente coloca um PHPEO, simplesmente pra dar aquela quebra de linha, e no final do arquivo. Então pra cada item que ele tiver no Elasticsearch, vai criando uma linha a mais. Existem várias formas de você escrever em arquivos utilizando PHP, mas essa é a mais simples.

**[05:44]** Não tem segredo. E, basicamente, é isso, nosso comando tá pronto. Embora que eu simplifiquei, porque eu trouxe essa lógica pronta, comentada, obviamente, é isso. E agora é testar. Então aqui, só pra gente testar, deixa eu abrir aqui meu Elasticsearch, vamos dar na porta 9200, tem aqui nossos índices, eu vou pegar essas categorias, vamos pegar aqui, e vamos rodar nosso comando. Então o comando aqui vai ser, PHP, artisan, app e o nome do índice. Então, app, export, data, search, Elasticsearch, e seu comando.

**[06:31]** Vamos copiar o nosso comando e vamos testar pra ver se tá tudo certinho. Com o CTRL J aqui, ó, nenhum erro, vamos conferir aqui pra ver se criou certinho. Então, aqui dentro de testes, eu posso, olha só, exective, update, aqui a data, name, e o nome certinho. Olha só que certinho. Ele criou uma primeira linha aqui vazia, eu posso deixar assim mesmo, poderia remover manualmente, mas eu vou deixar assim, que depois a gente criou a lógica, que a gente verifica se a primeira linha estiver vazia, no momento de importar, obviamente, se estiver vazia, a gente vai lá e ignora essa linha. Mas, enfim, já salvou os dados aqui exatamente como a gente precisa. Então, nome da coluna, valor, nome da coluna, valor, key e value.

**[07:17]** Tudo certinho. E esses dados aqui eu posso, inclusive, comitar eles, justamente pra gente conseguir depois fazer nossos testes. Obviamente, eu podia ter aqui, ó, um diretório, chamado, por exemplo, dumps, e eu jogo esse cara pra dentro de dumps. Aqui, ó, vou mudar esse cara aqui, a gente vai jogar pra dentro de testes, dumps. Eu pego o nome do comando de novo. Aqui.

---

← [O que vamos fazer neste capítulo](../m12-cli/f339-m12-a01-o-que-vamos-fazer-neste-capitulo.md) · [Mudar a interface do elaticsearch para criar índices](../m12-cli/f339-m12-a03-mudar-a-interface-do-elaticsearch-para-criar.md) →
