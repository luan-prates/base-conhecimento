---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "DDD e Arquitetura baseda em eventos"
modulo: "Lock pessimista e otimista"
aula: 3
titulo: "Lock pessimista"
duracao: "07:12"
status: transcrita
conteudo_id: 17842
video_id: "b3620a67-91a7-433f-b1bf-df706b6dcafd"
temas: []
---

# Lock pessimista

[Full Cycle 4.0](../../00-full-cycle-4.md) › [DDD e Arquitetura baseda em eventos](../f420-ddd-e-arquitetura-baseda-em-eventos.md) › [Lock pessimista e otimista](f420-m04-lock-pessimista-e-otimista.md)

← [Identificando race conditions](../m04-lock-pessimista-e-otimista/f420-m04-a02-identificando-race-conditions.md) · [Lock pessimista vs lock otimista](../m04-lock-pessimista-e-otimista/f420-m04-a04-lock-pessimista-vs-lock-otimista.md) →

## Transcrição

**[00:00]** Pessoal, a forma mais simples, mais óbvia aqui de resolver esse problema é através do lock pessimista. Então, com o lock pessimista, nós vamos bloquear os registros de disponibilidade até que a transação seja... Com esse bloqueio, nenhuma outra transação, nenhuma outra thread, nenhuma outra requisição vai conseguir acessar os mesmos registros até que seja feito o commit ou o rollback da transação em andamento. Certo? Dessa forma nós garantimos que nós não vamos ter problemas. Por quê? A primeira requisição obteve aqui as linhas de disponibilidade, ela pode acessar essas linhas, ela sabe que esses registros não serão alterados enquanto ela estiver processando aqui essa transação, Ela comitou, beleza, esses registros serão atualizados e aí a próxima requisição vai ser liberada para acessar esses registros, porém eles já terão o valor atualizado, beleza? Então eu garanto, eu sincronizo o acesso, eu garanto que somente uma transação acesse aquele recurso por vez.

**[01:10]** É claro que aí você já pode pensar em problemas de performance, nesses bloqueios de recursos, porém... É um trade-off, né? Nós precisamos balancear ali os prós e os contras de cada abordagem. Então, vamos lá. Para que a gente consiga implementar isso, nós precisamos trabalhar dentro da camada de infraestrutura, tá? Eu preciso colocar um lock nesses registros. Então, trabalhando com um banco de dados relacional, como o Postgres, isso é bem tranquilo de ser feito. Cada banco de dados tem a sua maneira de implementar isso, porém, aqui no Postgres, basta nós colocarmos um FOR UPDATE. quando nós fizermos a consulta daqueles registros. Dessa forma, nós dizemos para o banco quais são os registros que devem ser bloqueados. Afinal de contas, pode ser que eu não queira bloquear tudo que eu estou consultando.

**[01:57]** Às vezes eu vou querer bloquear algum registro específico, mas eu posso fazer um outro SELECT em outra tabela sem bloquear aqueles registros. Bom, utilizando o ORM, utilizando o Entity Framework nesse cenário, eu não consigo colocar um lock, tá? Então, ele não tem isso de forma nativa. Portanto, eu vou precisar utilizar uma query SQL pura, porém isso daqui não é um problema. Nós faremos o seguinte, nós vamos precisar aqui fazer um join de todas essas datas, concatenando elas em uma única string separada por vírgula, e nós vamos ter aqui o nosso script SQL, tá? Então deixa eu colocá-lo aqui para que vocês entendam. Nós estamos fazendo um SELECT, projetando todas as colunas da tabela run_type_inventory, ID do hotel, ID do tipo do quarto e para esse período específico.

**[02:49]** E nós então colocamos o FOR UPDATE. Dessa forma garantindo que esses recursos serão ou esses registros serão lockados. Às vezes você pode passar um parâmetro aqui para esse método para indicar se você quer ou não esse forUpdate. Aqui eu vou colocar sempre que eu quero fazer o bloqueio desses registros. Agora... Eu preciso alterar aqui a forma como eu estou consultando, porque eu não preciso mais desse where aqui. Basta eu fazer a consulta a partir de um SQL raw, passando os dois parâmetros, né? Tanto o ID do hotel como o ID do tipo do quarto. E aqui eu chamo o toList assim, mas antes eu vou colocar esse tracking para dizer que eu vou rastrear aqui as alterações desses registros, desses registros, melhor dizendo, afinal de contas eu quero atualizá-los depois.

**[03:37]** E bom, basicamente é isso, tá? Eu estou agora fazendo o lock desses registros dentro da transação. Porém, quando executar os testes, vocês verão que nós não vamos solucionar o problema. Então, deixa eu só executar aqui para que vocês vejam que nós ainda teremos o mesmo erro. Bom, o teste foi executado e continua falhando, tá? Inclusive, o erro é exatamente o mesmo. Bom, isso acontece pelo seguinte. Como eu mostrei para vocês, implementando aqui o Unit of Work, nós fazemos... o commit da transação somente no saveChanges. Porém, o que o ORM, o que o Entity Framework faz é deixar para executar todos os comandos de insert, de update e de delete de uma única vez.

**[04:23]** E quando ele faz isso aqui no saveChanges, é então que ele vai abrir a transação. Então, para as operações de leitura, para o select que nós fizemos, ele não tinha aberto uma transação, ele fez aquilo fora de qualquer transação. Somente quando chegou aqui no SaveChanges, que ele tinha aquela lista de objetos alterados em memória, é que ele então abriu a transação, executou os comandos e fez o commit. Agora nós precisamos que até mesmo os selects estejam incluídos dentro da mesma transação. Para isso, eu vou adotar aqui uma solução mais simples, mas você também pode customizar da forma como você preferir. Eu vou criar aqui uma transação, no momento em que esse Unit of Work for inicializado. E eu sei que esse Unit of Work é inicializado uma vez para cada requisição.

**[05:13]** Beleza, nesse caso aqui, ele vai me atender. Então, quando se inicia, quando eu recebo uma requisição, o próprio .NET, o container de injeção de dependências, de inversão de controle, ele mesmo cria um novo escopo que nós chamamos... E aí, quando ele precisar aqui de um Unit of Work, quando houver a necessidade de um Unit of Work, ele cria essa instância. Nesse momento, nós iremos criar a transação de forma transparente para quem quer que esteja utilizando esse Unit of Work. E quando esse escopo for finalizado, ou seja, quando a requisição for finalizada, O escopo é destruído e, portanto, nós temos o dispose desses objetos, beleza? É uma forma aqui de simplificar, mas se você quiser implementar um método beginTransaction aqui, para que a camada de aplicação tenha a possibilidade de iniciar a transação no momento em que ela quiser, você pode fazer isso também, mas eu estou simplificando.

**[06:13]** Agora, basta nós fazermos o seguinte, nós criamos aqui o saveChanges, nós ainda vamos chamar o saveChanges, porém nós vamos... comitar aqui a transação e vamos fazer o dispose depois, já que eu sei que eu não vou utilizar, reutilizar esse unit of work novamente, tá? Eu utilizo ele uma única vez e depois faço o dispose. E bom, com isso agora nós devemos ter o nosso problema solucionado, tá? Então vamos voltar aqui nos testes, vamos executar esse caso de teste novamente. Bom pessoal, os testes falharam, mas foi por conta de um erro meu aqui na implementação desse método, tá? Eu deveria ter... transformado essas datas aqui para string num específico formato ou num formato específico. Então, eu vou ajustar aqui. Agora eu estou transformando em string e nesse formato e provavelmente agora nós não teremos nenhum erro, tá? Então, vamos rodar os testes novamente para verificar se isso vai resolver o problema.

**[07:05]** Execução finalizada e teste executado com sucesso. Então, nós resolvemos o problema de race condition com lock pessimista.

---

← [Identificando race conditions](../m04-lock-pessimista-e-otimista/f420-m04-a02-identificando-race-conditions.md) · [Lock pessimista vs lock otimista](../m04-lock-pessimista-e-otimista/f420-m04-a04-lock-pessimista-vs-lock-otimista.md) →
