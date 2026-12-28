---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Infra de cast members"
aula: 3
titulo: "Testes de integração e implementação do insert de cast members"
duracao: "10:16"
status: transcrita
conteudo_id: 8144
video_id: "c9b9f239-cd5e-490a-9a59-b768b0c090df"
temas: []
---

# Testes de integração e implementação do insert de cast members

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Infra de cast members](f338-m17-infra-de-cast-members.md)

← [Iniciando os testes do repositório](../m17-infra-de-cast-members/f338-m17-a02-iniciando-os-testes-do-repositorio.md) · [Testes de integração e implementação do findbyid de cast members](../m17-infra-de-cast-members/f338-m17-a04-testes-de-integracao-e-implementacao-do-findbyid.md) →

## Transcrição

**[00:00]** Continuando então, primeiramente nós vamos fazer o nosso teste, para depois fazer a implementação. O que a gente tem que testar agora? O método insert. Antes disso, veja que aqui o nosso teste, eu estou falando aqui, eu estou injetando o nosso model. E aqui eu não fiz isso. Então, eu vou fazer isso também. Entro no construtor, vou injetar o model, que é justamente o nosso test member. Model. Renomeio ele aqui para model. Crio o atributo model. Perfeito. A partir de agora eu tenho um model aqui, que é a nossa entidade do eloquente ali, que eu posso utilizar para fazer o insert, as operações a respeito do eloquente.

**[01:00]** Feito isso, agora a gente continua para fazer o nosso teste de insert. Vamos testar o insert. Então, o que com o insert a gente tem aqui? Temos o depositor, o método insert. No método insert, veja que eu tenho que passar, isso aqui já é a própria interface garantia, que eu tenho que passar um test member, que é justamente a nossa entidade. Então, nós temos que criar essa entidade aqui, para passá-la no método insert. Vamos criar aqui a nossa entity. Esse é o domínio entity. Na entidade eu preciso passar o nome. E o type. São as informações que eu preciso passar, no momento que eu estou criando a nova entidade.

**[01:47]** Esse type aqui é um test member type. Eu vou pegar um tipo qualquer, tanto faz. Agora eu pego essa entidade nova que a gente acabou de criar aqui, lembrando que ela já tem o id. No momento que eu quero devolver o id, o createAt, a minha return, uma im que eu vou definir aqui, return no type, e eu tenho tudo. Passa essa entidade para o nosso repositório, ou seja, para o método insert, para o repositório. Peguei a resposta. E agora a gente começa a definir exatamente qual é o comportamento. A primeira coisa que eu posso verificar, é verificar se realmente persistiu essa entidade no banco.

**[02:32]** Como a gente pode fazer isso? Passa aqui, em this, a set has database, ou database has, database has, publica-se na tabela de test members, tem algo cuja coluna id, plate com o id dessa entidade daqui. Aí eu poderia combinar com o nome, etc. Mas isso aqui já está suficiente para a gente verificar se realmente existe no banco de dados uma entidade que bate o id com essa daqui aqui em cima. E eu posso também verificar se vai retornar um castmember, mas nem preciso, porque como ele implementa já essa interface aqui, ela já obriga que me retorne um castmember.

**[03:18]** Então não preciso verificar se realmente vai retornar isso, porque se eu faço a implementação errada aqui, aqui o próprio PHP não interpreta, então com isso ele para de... hoje ficou um dit, ele não compila. Então, logo, eu não preciso verificar exatamente o tipo, não faz tanto sentido. Beleza. Então estou testando se realmente persistiu isso no banco, aí eu posso também verificar se ele está me retornando os dados certinhos, por exemplo. Se for um dit, ele me retorna a entidade. Ah, certo. Nós... assertEquals, eu faço um assertEquals, vou verificar aqui, que o nome que ele retornou é exatamente o nome que a gente passou ali, para verificar se realmente persistiu o nome correto.

**[04:04]** Eu pego o name, lembrando que isso aqui é a entidade, ele me retorna a entidade. Então o esperado, na verdade, é que ele tenha colocado este name daqui. Eu estou verificando se ele retornou, ou seja, o nome que está persistido no banco, que ele me retornou, é exatamente o nome que eu mandei persistir, que eu mandei colocar teste. Se eu coloco teste2 lá em 1, eu tive um bug aqui. Ele já pega isso também. Se eu rodar, obviamente, não vai passar. Não passou. Exatamente esse caso não existe. Temos vários quadros aqui. Deixa eu ver se importei aqui o nosso testMemberType. Importei, perfeito. Então vamos implementar o método insert aqui. Primeira coisa, pegamos o nosso módulo, chamo método create, e aqui no método create eu vou passar os valores.

**[05:05]** No caso eu quero colocar o id, é justamente o id que vem da nossa entidade, o name, que também vem da nossa entidade, o que mais? Temos o type, que também vem da nossa entidade, coloco aqui o name, então eu pego o value, e temos o createAt, que também vem da entidade. Um ponto que eu acabei esquecendo de fazer agora que eu fiz o createAt, que eu lembrei.

**[05:55]** Se eu abrir aqui o nosso próprio módulo, o módulo mesmo, veja que no fillable ele não vai permitir inserir o createAt, e aqui no de gender a gente colocou o createAt. Faltou isso, porque como esse createAt vem justamente da nossa entidade, então eu tenho que deixar persistir ele. O que eu vou fazer? Volto aqui no meu módulo, ou depois eu corrijo isso, porque eu soubesse, agora vai quebrar um outro teste, que é o teste dos nossos módulos. Então, por ora, vamos fazer funcionar isso aqui e depois a gente vê. Beleza, então aqui eu estou persistindo os dados no banco, temos aqui o retorno justamente, que é o retorno que o eloquent nos dá, o dado persistido, que é o próprio objeto do módulo, e agora eu vou converter isso aqui para castmember types, o tipo que ele espera.

**[06:41]** Certo. Como a gente, às vezes, conversa em vários lugares, ou seja, vários lugares precisam estar em um castmember, eu posso criar aqui um, embaixo, in private, quantum, aqui vai converged, posso chamar até de convergedToCastmember, convergedToEnt, convergedParaEnt. Perfeito. Aqui estamos recebendo um objeto do módulo, e eu vou converter este cara aqui, ou seja, criar uma nova entidade, retorno new entity, que é justamente a nossa entidade, porém agora, nessa entidade aqui, a gente já tem os dados, e eu vou passar os dados para ela, ou seja, nós já temos o id, então no id aqui eu pego o nosso módulo, id, que é o id que foi persistido no banco, esse é o entity mesmo, não tem entity aqui, é o que eu chamo de castmember mesmo, tá.

**[07:57]** Beleza? Então eu tenho o name, no name eu pego o nosso módulo name, que é o módulo que foi persistido no banco, temos o type, esse type aqui é o enum, então para passar esse enum aqui, o que eu tenho que fazer? Eu poderia fazer exatamente como a gente fez lá no nosso use case, mas eu quero mostrar uma dinâmica diferente. Como eu tenho o próprio value, a gente pode pegar o nosso castmember type, e aqui nós temos este método aqui, o from, eu passo o value, ou seja, que é justamente o valor que foi persistido no banco, que é um o2, perfeito? E ele retorna justamente o type, então a gente consegue trabalhar com a dinâmica mais simples. Interessante a gente ter essas diferentes variedades para ir sabendo o que é melhor.

**[08:45]** E, por último, o nosso create app, que a gente pega o que foi persistido no banco, o create app, e perfeito, é isso. Então o que a gente está convertendo se achando. Bom, agora aqui, eu retorno isto, converte fluente, onde eu passo o nosso model, a nossa debedeira. Ok, vamos ver se agora vai funcionar. Algum banco, a gente já pega agora, e falhou, vamos ver porque. Ah tá, porque aqui é um id.

**[09:33]** Aqui, a gente está passando um id, um string, e ele não é um string, ele é um value obj, então aqui é um id, o id, que é o nosso value obj, só renomei lá também. Aqui, aqui, vou deixar os nomes bem coerentes. Pra cá, a gente passa um new, value obj, o id, passando o model id. Perfeito. Roda aqui, e passou. Maravilha, e bora continuar.

---

← [Iniciando os testes do repositório](../m17-infra-de-cast-members/f338-m17-a02-iniciando-os-testes-do-repositorio.md) · [Testes de integração e implementação do findbyid de cast members](../m17-infra-de-cast-members/f338-m17-a04-testes-de-integracao-e-implementacao-do-findbyid.md) →
