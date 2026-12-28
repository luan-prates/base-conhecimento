---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domínio Genre"
aula: 5
titulo: "Implementando a restriçãode nome vazio"
duracao: "10:11"
status: transcrita
conteudo_id: 8222
video_id: "c8c196e1-0e68-407b-89be-84fbe5f925af"
temas: []
---

# Implementando a restriçãode nome vazio

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domínio Genre](f336-m07-dominio-genre.md)

← [Implementando o update](../m07-dominio-genre/f336-m07-a04-implementando-o-update.md) · [Relacionamento com categorias AddCategory](../m07-dominio-genre/f336-m07-a06-relacionamento-com-categorias-addcategory.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. E nessa aula aqui, a gente vai dar para o segmento, a nossa entidade de raiz de agregação Genre, e dessa vez a gente vai bater ali naquela restrição que a gente falou no começo do capítulo, que é o meu Genre, ele não pode ter um nome vazio, ou nu, ou espaços em branco, ele não pode ser vazio, ele tem que ter algum nome ali. Beleza? Então vamos lá. Aqui a gente tem o Genre de Testes, e vamos aqui voltar junto com o Instantiate, eu vou criar uma duplicação desse cara. E aqui, na verdade, vai ser um Theory. Eu vou colocar Instantiate throw when name int.

**[00:48]** O Instantiate tem que jogar um exception quando o nome estiver vazio. Esse cara vai ser Theory porque eu quero passar aqui o que eu considero vazio. String vazia, também uma string com três caracteres, e também um nu ali. Então isso aqui é o que eu não quero receber. E aqui eu vou pôr String, um string nulable na verdade, que vai ser o name. Então eu gero um Genre aqui.

**[01:34]** Ah, minto, na verdade um novo nome não, vai ser um nome que eu vou instanciar mesmo. Eu não estou falando de update mais, eu estou falando de instanciar. Então vai ser um name mesmo. E aí, logo aqui no Genre, eu não vou precisar desse velho de name, eu vou vir aqui e gerar um name. E aqui eu já até não preciso mais dessa galerinha aqui. Gerar um name não, eu precise gerar um name, mas na verdade é só passar o name aqui. Eu não preciso mais nada aqui, porque o que eu quero ver é se esse cara vai me soltar um exception. New Domain Entity, Genre, Name. O que ele está reclamando aqui? Está falando que o name pode ter um nu, mas na verdade eu vou dar uma exclamação para forçar ele a ignorar. Passar isso, cara. E aqui vai ser um daqueles momentos que a gente vai precisar de uma task aqui, de uma action na verdade.

**[02:25]** var action igual a, eu faço um nome daqui, e essa aqui é a nossa action. E aqui eu faço uma search, vai ser action showed true. E na verdade o que ele tem que lançar é aquela nossa exception que a gente tem aqui. Entity Validation Exception. Ok, então ele tem que lançar uma Entity Validation Exception, vou até pegar aqui. Entity Validation Exception. Show True, Entity Validation Exception. E eu ponho um with message, qual que é a mensagem que eu quero que ele me traga. É aquela mensagem que a gente já tem ali no nosso Domain Validation. Se eu vier aqui no nosso Validation, a gente tem um carinha chamado Domain Validation. Nesse carinha chamado Domain Validation a gente já tem um Not Null, Not Null or Empty.

**[03:12]** Vai ser esse cara que a gente vai usar. E ele fala aqui, should name should not be empty or null. Então é isso que a gente vai colocar lá. With message, e aí vai ser o nome do campo, e o nome do campo aqui é name. Name should not be empty or null. É isso que eu espero que ele me jogue de Exception aqui. Então vamos ver se isso aqui vai rodar, se isso aqui vai dar certo. Se eu rodar, muito provavelmente eu não implementei nada, então ele não vai dar certo. Ele vai me falar aqui, opa, deu certo aqui. Você esperava Exception, não teve Exception. Esperava Exception, mas não teve Exception. Então vamos lá implementar essa validação. No nosso Gera, a gente vai criar, fazer igual a gente fez ali no Category.

**[03:59]** Eu vou criar aqui uma private void validate, que é onde eu vou fazer a validação. E aqui, na verdade, aqui eu nem preciso, por enquanto, eu não sei se depois a gente vai ter mais alguma validação. Mas por enquanto eu nem preciso de corpo aqui, que vai ser Domain Validation. Validation, deixa eu trazer ele pra cá, Domain Validation, ponto, not null or empty. E aí eu passo o nosso name. Name, aqui. Name e nameOfName, opa. Name e nameOfName. Beleza. E aí eu preciso chamar o Validate.

**[04:45]** E eu vou chamar ele aqui logo após eu receber os dados. Validate. Beleza. Vamos ver aí o que vai rolar agora, se eu rodar. E belezinha, tudo passou aqui. Fechou. Realmente ele deu o Exception que a gente esperava. E agora também eu vou fazer a mesma coisa pro Update. Porque o Update é o mesmo cenário. Só que quando eu faço um Update, ele não atualiza, ele me deu um Exception. Se for pra dar erro. Ok. Então vamos fazer a mesma coisa. Vou decopiar esse cara aqui. E vou trazer lá pra junto do Update. Na verdade eu vou pegar esse cara aqui. Então vamos fazer aqui.

**[05:30]** Esse cara vai ser o Update. Update throwWhenNameIsEmpty. Ok. Quando o nome estiver vazio. O Update tem que gerar um Exception também. Então eu vou pegar aqui um Genre mesmo. Já vou pegar o GetExemploGenre. Aí aqui eu vou dar o Update. E vai ser um Update para... É, na verdade eu preciso da Theory ali. Deixa eu copiar esse cara. Não é esse não. É esse aqui. Deixa eu só copiar esse cara aqui. Só pra economizar um pouquinho de tempo aí. Então a gente vem aqui. Bota esse cara aqui. E aqui vai ser um Theory, né. Então, Theory.

**[06:16]** Beleza. Ok, então até aqui. Bom, vou receber aqui um String. Vai ser Nullable também. E vai ser Named. Opa, Named. Beleza. Vou fazer ali um Genre ali. Um Genre qualquer. E aí eu vou vir aqui e dar um Update para o Name, né. Que ele não deve aceitar. Deve dar Exception. Vou fazer disso aqui uma Action também. Var Action igual... Beleza. Aí ele vai executar. Bonitão aqui. E aí o que eu preciso? Eu preciso que ele me dê um Exception, né. Eu vou dar a exclamação aqui também. Para ele parar de canar. E aí eu vou fazer a mesma coisa. Action should... Should true. E aí vai dar um Exception.

**[07:02]** Aquele Exception que eu já tinha. Vamos ver se eu estou com ele aqui ainda. Que é o nosso Entity Validation Exception. E aí ponto with Message. With Message. E qual que é a mensagem? Mesma mensagem, né. Name should not be empty or null. Ou Null or Empty. Should not be empty or null. Beleza. Should not be empty or null. Mesma coisa. Vamos rodar para ver. Beleza, né. Rodando aqui a gente viu que ele deu erro. E realmente é o que esperava, né.

**[07:48]** Poxa, está falando aqui, né. Esperava Exception e não deu. Por que? Eu não rodei o Validate na hora que a gente atualiza. Então aqui no atualizar também, no Update, ele estava tranquilinho aqui. Mas eu já vou ter que colocar um Body. Use Block. Opa, acho que eu fiz algo errado aqui. Use Block Body. Beleza. E logo após o Name eu mando o Validate. Beleza. Vamos lá. Vamos executar esse cara então. Opa, parece que não foi. Ah, passou. Passou sim, na verdade. Ah, na verdade eu acabei rodando todo mundo, mas não era para rodar. Porque vai quebrar os testes de integração. Integração não, né. Vai quebrar os testes de End-to-End.

**[08:35]** Porque eu não estou com o Docker do banco rodando, né. Beleza. Aqui eu vou fazer uma pequena, outro ajuste aqui. Porque nos Activate e Deactivate também vai ter que rolar uma validação. Só que por enquanto essa validação, ela não... Não vai validar nada, porque aqui eu... Enfim, eu não estou alterando nenhum dos outros carinhas. Mas isso é só por precaução, né. Se no futuro alguém alterar. Porque em tese, qualquer alteração de estado, logo após alterar qualquer estado no teu agregado. Você tem que checar as variantes ali, checar as restrições. Se aquela alteração de estado não deu ruim. Então aqui também vai ter um Validate nesses dois caras. Beleza.

**[09:20]** E bom, de maneira geral. Aqui acho que ele vai dar ruim, vamos só pausar. De maneira geral, os nossos testes unitários. É, o End-to-End deu ruim aqui, porque não tinha banco rodando. Eu preciso ter o banco de End-to-End rodando. Então, perfeito. Os nossos testes aqui, unitários, a gente vê que está tudo passando. Nosso... Nosso gênero aqui está bonitão. Beleza. E bom, de maneira geral, aí pelo menos a estrutura base do nosso gênero está ok. Lá no nosso início, a gente falou que tem a relação gênero com categorias. E aí na próxima aula a gente entra nessa relação que vai ser bem legal. E a gente fala mais dela aí na próxima aula. Beleza. Bom, espero que você tenha curtido até aqui. Espero que tenha agregado para você.

**[10:05]** Espero que você tenha gostado. Muito obrigado por estar comigo aqui. E até a próxima aula. Abração.

---

← [Implementando o update](../m07-dominio-genre/f336-m07-a04-implementando-o-update.md) · [Relacionamento com categorias AddCategory](../m07-dominio-genre/f336-m07-a06-relacionamento-com-categorias-addcategory.md) →
