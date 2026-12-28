---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Use cases - Categoria"
aula: 6
titulo: "Criando caso de uso de exclusão logica - parte 2"
duracao: "16:26"
status: transcrita
conteudo_id: 13802
video_id: "deb3d7c9-7cb3-4739-84b9-f8d30a63d05d"
temas: []
---

# Criando caso de uso de exclusão logica - parte 2

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Use cases - Categoria](f345-m06-use-cases-categoria.md)

← [Criando caso de uso de exclusao logica - parte 1](../m06-use-cases-categoria/f345-m06-a05-criando-caso-de-uso-de-exclusao-logica-parte-1.md) · [Conhecendo criteria pattern](../m06-use-cases-categoria/f345-m06-a07-conhecendo-criteria-pattern.md) →

## Transcrição

**[00:00]** Salve dados, beleza? Continuamos a passar aqui a nossa API do catálogo. Na última aula, nós conversamos ali dos motivos da gente implementar a exclusão lógica, porque ela vai ser conveniente para fazer essa sincronização de dados, ajudar ali com os relacionamentos, saber de fato se o registro foi excluído ou não. E a gente viu como implementar isso ali com o domain design. Entendemos que não é informação que diz respeito ao domínio, mas é uma informação necessária que está dentro do agregado. A gente não deve se preocupar com isso. Então, nessa aula, a gente vai implementar o caso de uso e a gente tem que fazer mudança ali na parte do repositório. Então, bora lá. Então, lembrando que a gente criou o campo aqui dentro do nosso agregado, aqui no Construtor a gente recebe ele e ele está aqui.

**[00:50]** E os testes também já estão passando. Então, vamos pegar aqui a parte de infraestrutura e aqui vou começar pelo documento. Então, agora no documento nós vamos ter o deletedAt que vai ser obrigatório. Ele é um date, uma string ou um null, tá? Porque ele pode vir lá do... a gente pode passar um... pode receber esse date aqui, ele pode vir também como string ou ele está como valor nulo. Aí aqui no mapeamento nós vamos duplicar essa parte aqui do created at que é só mudar para o deleted at. Pronto. Beleza. Então, aqui eu acrescentei o campo, porque ele está falando que não existe.

**[01:51]** Aqui eu vou marcar como um search on null, com a interrogação, que aqui ele fica chiando exatamente porque ele está falando você pode estar passando null aí. fica chiando exatamente porque ele está falando você pode estar passando nu aí aqui eu já verifiquei se, na verdade eu tenho que fazer uma, eu tenho essa mudança aqui, na verdade é um pouquinho mais complexo eu cometei um erro aqui preciso verificar se ele é nu, se ele é nu, beleza, vai ser nu aí caso contrário vai ser esse mesmo trecho. Se ele não é da instância de data, ele veio como string, o nu aqui já passou, ele cria aqui a data. Ou se não, já passa ela diretamente. Beleza. Aí agora, aqui, vou precisar também fazer a mudança.

**[02:50]** Só passando aqui o deleted at. Ele vai aceitar. Estou convertendo aqui para o documento. Agora, isso aqui já vai facilitar demais a nossa vida. Agora, em outras mudanças aqui no repositório, eu não vou precisar mais de nenhuma mudança. Por quê? Porque a gente só está criando um campo. Essa ideia de recuperar com o deleted at, a gente vai se preocupar depois. A questão agora é fazer com que esse registro seja excluído entre aspas. Então, algo tem que ficar claro. O delete aqui, ele vai continuar existindo e ele vai fazer a exclusão física.

**[03:42]** Só que na hora de trabalhar com o caso de uso, não vai ser esse cara aqui que a gente vai trabalhar. Vai ser o update. Então, isso é interessante quando a gente começa a trabalhar com uma modelagem mais rica. Vamos dar uma olhada aqui no mapper se eu quebrei alguma coisa aqui eu vou ter que colocar deixa eu ver se eu já tenho esse teste aqui com o delete já tenho aqui então só vou mandar pra cá então de forma geral ele está aqui ando aqui comigo aqui na verdade é category description e aqui é category description beleza, então a gente pode rodar aqui os testes que agora eu tenho deleted at, aí eu posso ter variações aqui a gente já conversou sobre isso, eu não vou fazer todos os testes, poderia verificar se eu estiver passando uma data e se ele está fazendo a conversão necessária. Agora em relação aqui a testes da categoria, eu já tenho também bem que eu não preciso fazer mudanças, eu acredito que vai dar certo. Vamos executar aqui os testes.

**[05:08]** Os testes passaram porque a gente não mudou nada no final das contas. Então agora o que vai acontecer aqui? Nós vamos criar o caso de uso. Eu vou duplicar o de getCategory que vai ser parecido. Então, deleteCategory e eu pego esse nomezinho que está aqui e mudo para delete category ok, aqui no no meu input eu vou receber o id, ok? é exatamente isso que a gente precisa isso que a gente precisa.

**[06:08]** Aí aqui eu não tenho nada para retornar. No final das contas posso colocar na verdade aqui um void. Não tenho nada para retornar aqui. Não tenho nenhuma informação mesmo. Então isso aqui eu não preciso. A gente vai trabalhar sempre com CQS. Aqui, se eu quiser consultar a categoria, ela está excluída, eu posso usar um outro caso de uso para isso. Então eu vou consultar a minha categoria. E aqui no caso da exclusão, aí que é a questão, no caso da exclusão a gente vai usar o findById, aqui eu não tenho que me preocupar se a categoria está ativa ou não, então eu só vou passar o categoryId o CategoryId. Se ela não existe, ok. Aí o que eu vou acabar fazendo?

**[07:07]** CategoryMarkAsDeleted. E aí? Ele errou. Eu fiquei na expectativa da IA fazer a operação correta, que ela não fez. Por quê? A gente vai fazer é update. Isso muda completamente a forma da gente pensar. Se a gente não estivesse trabalhando com modelagem rica, estivesse trabalhando com os ORMs da vida, essas duas responsabilidades aqui iriam ser mescladas. A gente está separando o controle sobre essa exclusão, o dado dela no agregado e a operação é de update. A gente não tem a exclusão. Fica bem claro aqui que é uma exclusão segura. Beleza. Eu tenho aqui os dois testes dessa parte, vou puxar eles para cá e a gente faz as avaliações.

**[08:08]** Tem algumas outras coisas também que a gente vai acabar tendo spoiler aqui, mas não tem problema. Então aqui, delete categories e case, vou puxar isso aqui para cá. Aí vocês estão vendo uma coisinha aqui, isso aqui vai vir depois. Não agora. Isso aqui também a gente vai ajustar ainda. Então, para a gente poder fazer o nosso teste de unidade aqui, fazer o nosso teste de unidade aqui repositório em memória, caso ele não conseguir consultar, o que ele está achando aqui que eu tenho que passar na verdade é a string então na verdade é o valor que a gente recebe aqui é o categoryId.

**[09:11]** Isso aqui está errado. Isso aqui até rola, porque o objeto de valor acaba tendo um id no final das contas lá vocês viram que eu passei o category id aqui, ele aceitou eu poderia até converter na verdade estou pensando aqui numa coisa que a gente fez para o get porque senão a gente começa a sair fora do padrão a gente está aceitando aqui o id ah não, então ok eu estou aceitando aqui o id, então está certo então aqui a gente verifica se ele lança aquele erro quando não existe e que agora na hora da gente fazer essa exclusão, então eu vou ter que passar aqui o id depois verificar se ele aqui eu estou usando essa operação de software de registro a gente vai fazer isso depois mas aqui eu posso fazer o find na verdade dá para fazer um await repository .findbyid aí eu pego aqui novamente um await repository.findbyid aí eu pego aqui novamente o meu item e verifico se o deletedAt não é null que é isso que a gente vai fazer. Então pronto, esse aqui seria o teste, passou, e agora vem aqui o teste de integração. Já tem o teste de integração aqui, então vamos jogar ele pra cá e vamos avaliar o que que eu

**[11:07]** preciso tirar aqui no momento esse helper aqui a gente já tem, ele tá num outro lugar, setup o que que ele tá chiando aqui comigo salvei ele... Está dando zika. Vou fechar tudo isso aqui e abrir de novo. setup Elasticsearch global-helpers ele tá...

**[11:56]** às vezes o VS Code dá umas dicas aqui também eu tenho que corrigir, tem que passar o id é igual a category.id, aí aqui também eu tenho que passar a mesma coisa, aqui mais abaixo a gente faz aqui a chamada, depois faz a busca ali e verifica se o ponto deleted não é nul. Então vamos pegar aqui o mesmo import no outro arquivo, já que ele está dando o zika aqui pra mim.

**[12:46]** A gente copia aqui o import, agora deu certo, o VS Code às vezes é a média. Então aqui a gente faz o mesmo teste e aqui pra valer com o Elasticsearch. Eu estou criando uma categoria, aí essa parte aqui não precisa, isso aqui vai vir depois. Esse teste aqui vai vir depois. A gente só precisa da exclusão mesmo, que é criar aqui a categoria fazer a execução, aí eu consulto, vejo se o deleted at não é no, poderia ver também se ele tem ali a instância de date seria outra forma ele deu aqui Fiz o insert e aqui o execute marquei como excluído.

**[13:56]** Vamos ver como que veio aqui. Ele ainda está como NULL aqui. Então tem algum detalhe que faltou. Passando aqui a categoria, ela foi de fato a que a gente tinha testado, o update, a não ser que tenha alguma coisa que faltou aqui do Elasticsearch. Category, Elasticsearch, ver aqui no update se está faltando alguma coisa.

**[14:46]** ver aqui no update se está faltando alguma coisa aqui estou passando, é aqui que está faltando então tenho que acrescentar aqui do meu contexto com o parâmetro que está sendo passado aqui já está sendo passado, só estava faltando isso aqui então ao rodar o teste, passou está vendo? isso aqui seria muito complicado de descobrir se eu não tivesse um teste. Essas mudanças com os testes acabam ficando bem mais seguras. Enfim, isso é chover no molhado com o estágio que a gente já fez aqui no curso. Show de bola, pessoal. Então fizemos aqui essa exclusão. A gente já viu como que trabalha com isso aí, com Clean Architecture, Domain Durant Design. Eu poderia mudar o nome dessa exclusão aqui também, se quisesse colocar Soft Delete, enfim, aí já seria como eu quero lidar exatamente com isso, aí é cada time que escolhe.

**[15:44]** Mas já está excluído e agora isso aqui vai envolver com o que a gente tem aqui na hora de fazer a busca aqui. Uma categoria ou listar várias. Eu não posso listar as excluídas. Eu estou agregando também essa questão da exclusão lógica também para ter uma outra variação, um dos motivos também que até eu tinha esquecido de falar, para a gente poder trabalhar de várias maneiras aqui, porque são dúvidas que normalmente também eu recebo bastante, então eu não posso consultar aqui as excluídas. A gente vai discutir sobre como resolver essa questão, então vamos seguir nossa saga, é isso aí e até a próxima.

---

← [Criando caso de uso de exclusao logica - parte 1](../m06-use-cases-categoria/f345-m06-a05-criando-caso-de-uso-de-exclusao-logica-parte-1.md) · [Conhecendo criteria pattern](../m06-use-cases-categoria/f345-m06-a07-conhecendo-criteria-pattern.md) →
