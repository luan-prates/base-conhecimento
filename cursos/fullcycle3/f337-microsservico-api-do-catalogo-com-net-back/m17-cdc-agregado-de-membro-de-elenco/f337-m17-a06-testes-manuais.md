---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "CDC - Agregado de Membro de Elenco"
aula: 6
titulo: "Testes manuais"
duracao: "04:33"
status: transcrita
conteudo_id: 12717
video_id: "cdb9faf0-d1b7-4718-81e7-b41bd007a256"
temas: []
---

# Testes manuais

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [CDC - Agregado de Membro de Elenco](f337-m17-cdc-agregado-de-membro-de-elenco.md)

← [Injeção de dependências](../m17-cdc-agregado-de-membro-de-elenco/f337-m17-a05-injecao-de-dependencias.md) · [Introdução](../m18-agregado-de-video/f337-m18-a01-introducao.md) →

## Transcrição

**[00:00]** Olá, sejam muito bem-vindos a mais uma aula aqui do nosso curso, e para nós finalizarmos esse módulo nós iremos realizar alguns testes manuais, e para isso eu já tenho aqui o meu ambiente sandbox preparado, como você pode observar aqui, a nossa API ela já está rodando, então nós temos aqui alguns logs relacionados aos nossos consumidores, onde nós temos a tentativa de criação de tópicos, mas como nós já temos muitos desses tópicos criados, porque eu já havia executado alguns testes antes, nós fizemos testes nos módulos anteriores, então nós temos esses warnings dizendo que os tópicos já existem, porém isso não é nenhum problema para nós, isso já é um comportamento esperado. Além disso, eu inicializei também os tópicos relacionados ao Elasticsearch, eu inicializei também o, na verdade o distópico, mas seriam os containers, os containers relacionados ao Elasticsearch, eu tenho aqui também o container relacionado ao banco de dados, então nós temos aqui o banco de dados do MySQL já rodando, não inicializei os demais containers, porque nós não precisamos, e eu tenho aqui também os containers relacionados ao Kafka, o Control Center, o Kafka, o Kafka Connect e o Zookeeper, inclusive o Control Center nós poderíamos aqui removê-lo, e o Kibana também tá, mas eu mantive eles aqui até por uma questão de logs, dessa forma a gente pode acompanhar melhor como está funcionando a nossa aplicação, beleza?

**[01:26]** Então, o nosso ambiente já está preparado, além disso eu tenho aqui o meu navegador aberto com o Banana Kickpop, através dele nós conseguimos realizar algumas chamadas na nossa API GraphQL, nós temos aqui um exemplo, um exemplo de Cast Members nesse caso, onde quando nós chamamos aqui o nosso Cast Members, nós recebemos uma resposta dizendo que nós não temos nenhum item cadastrado para Cast Members, caso nós não tivéssemos o índice criado lá no Elasticsearch, esse Toro aqui ele viria como o "-1", tá? Então é dessa forma que nós, inclusive, conseguimos identificar que o índice não foi criado, bom, no meu caso, como eu tinha excluído os volumes anteriormente, eu precisei criar novamente o índice de Cast Members, então eu tenho aqui o script, inclusive o script está lá na nossa pasta sandbox, lá no repositório, então você pode conferir aqui o script do mapeamento, na verdade eu tenho somente o mapeamento, é um arquivo JSON, mas aqui basta nós executarmos o spoot e o nome do índice, que no caso é Cast Members, beleza?

**[02:29]** Então é isso, eu acho que relacionado ao ambiente é isso, nós já conferimos aqui que nós não temos nenhum registro cadastrado, e agora para nós testarmos nós precisamos inserir um registro aqui na tabela Cast Members, no MySQL e verificar se nós receberemos a notificação deste evento, beleza? Eu vou pegar aqui um ID aleatório, um guide aleatório, e eu vou adicionar o nosso primeiro registro, então nós temos esse ID aqui, o nome vai ser test, né, bastante criativo, e nós teremos aqui o type nesse primeiro momento como sendo 1, o createdAt, eu vou manter como sendo a data padrão aqui, que é a data atual, e agora eu farei o insert desse registro, então vou clicar aqui no botão Submit, eu vou voltar até o Rider, vou verificar se nós temos aqui algum log, alguma mensagem, não temos nada neste momento, nós podemos voltar aqui e executar a query do Cast Members, e agora nós já podemos conferir aqui que o registro que nós acabamos de criar foi inserido com sucesso lá no Elasticsearch, e é por isso que nós temos aqui o nosso Cast Member, o membro de elenco que nós cadastramos, tá, nós iremos verificar também se a operação de atualização funciona com sucesso, então eu vou colocar aqui a Nolan como sendo esse diretor que nós cadastramos, eu vou fazer no Submit, vou voltar aqui até o Banana Cake Pop, vou rodar o comando, e nós já temos aqui um nome atualizado, beleza? Agora a última operação que falta nós executarmos é a operação de exclusão, então vou selecionar desse registro, e vou clicar aqui em Delete Row, e vou fazer o commit dessa operação, vou executar o comando, e agora quando

**[04:13]** nós pesquisamos os Cast Members, nós já não temos mais nenhum registro. Então a nossa aplicação está funcionando perfeitamente, como esperado, e conforme os nossos próprios testes end-to-end, testes de integração, e testes unitários nos mostraram. Espero que você tenha gostado deste módulo, e nós nos vemos na nossa próxima aula.

---

← [Injeção de dependências](../m17-cdc-agregado-de-membro-de-elenco/f337-m17-a05-injecao-de-dependencias.md) · [Introdução](../m18-agregado-de-video/f337-m18-a01-introducao.md) →
