---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura hexagonal"
modulo: "Arquitetura Hexagonal na Prática"
aula: 11
titulo: "Iniciando criação do adapter Db"
duracao: "09:32"
status: transcrita
conteudo_id: 7003
video_id: "ac037521-5bd0-4a3e-ab4c-1f8a5fc3d0b0"
temas: []
---

# Iniciando criação do adapter Db

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura hexagonal](../f321-arquitetura-hexagonal.md) › [Arquitetura Hexagonal na Prática](f321-m02-arquitetura-hexagonal-na-pratica.md)

← [Finalizando implementação do service](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a10-finalizando-implementacao-do-service.md) · [Preparando testes de banco de dados](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a12-preparando-testes-de-banco-de-dados.md) →

## Transcrição

**[00:00]** Bom pessoal, seguinte, agora a gente está num momento muito interessante aqui da nossa aplicação. E por que eu estou dizendo isso? Eu estou falando porque, simplesmente, nós terminamos o miolo, vamos dizer assim, da nossa aplicação. O domínio da nossa aplicação. Ela pode rodar em tese agora, em qualquer lugar, independente de Framework, independente de qualquer coisa. Mas, como você viu, a gente tem os nossos serviços, e esses serviços não dependem diretamente de uma implementação. Então, como ele não depende de uma implementação, a gente agora pode fazer a implementação desses caras para a gente trabalhar com os nossos services, e é isso que a gente vai fazer.

**[00:50]** Então, como a gente está falando em arquitetura hexagonal, o que a gente vai fazer no final das contas? Eu vou criar aqui uma pastinha chamada de Adapters, afinal de contas, a arquitetura hexagonal é Ports and Adapters. Opa, já criei em lugar errado, né? Isso aqui é para ser aqui. Vamos lá. Pessoal, lembrando que as pastas, o padrão que eu estou utilizando aqui, é simplesmente algo que eu estou usando aqui para fins didáticos, ou mesmo, poderia ser, inclusive, numa aplicação. Mas eu quero deixar bem explícito, no final das contas, o que é a nossa aplicação, e o que são os nossos adaptadores. Legal? Então agora, o que eu vou fazer? Eu vou criar um adaptador aqui, uma pasta chamada de DB, que vai ser um adaptador de banco de dados.

**[01:36]** E, já que a gente está falando de produto, eu vou criar um Product aqui para a gente, que vai ser o nosso adaptador de produto no final das contas. Agora, a parte mais interessante de tudo isso é que o Go, a gente está falando em Go aqui, ele possui já uma implementação nativa para você trabalhar com SQL, para você trabalhar com banco de dados e tudo mais. Então nesse caso, a gente vai tirar vantagem disso. E, por conta que a gente tem que passar, vamos dizer, esse nosso cara aqui como um adaptador, esse cara, inclusive, ele tem que seguir a interface que foi determinada ali para a gente.

**[02:21]** Então a primeira coisa que eu vou fazer aqui, eu tenho que criar um type, e eu vou chamar esse cara aqui de Product DB, aí eu vou colocar aqui struct, e aqui eu vou passar um DB, aqui que no final das contas vai ser um SQL DB. Wesley, e agora, qual que é a assinatura que a gente vai trabalhar? Olha só que interessante! Se a gente chegar aqui no nosso Product, você vai ver que a gente vai ter o Product Service Interface, que são esses caras aqui que a gente vai ter que implementar aqui. Então a gente não tem muito como fugir desses caras. Mas essa implementação aqui, são os nossos services no final da conta.

**[03:07]** E os nossos services, quais são os caras que os nossos services utilizam? Então vamos chegar aqui no nosso Product Service, e no nosso Product Service ele tem um Persistence Interface, e o Persistence Interface aqui, ele também implementa algo, que é o Product Reader e o Product Writer, que no final das contas, o Writer tem um método de save, e o Reader tem um método de get. Então se a gente quiser implementar esses caras aí, a gente vai precisar no final das contas, um DB aqui que tenha get, e um DB aqui que tenha essa implementação de save. Então esse aqui é o nosso objetivo.

**[03:53]** Então vamos chegar agora aqui no nosso DB Product, eu vou fechar aqui, a gente sabe qual que é a implementação get e save que a gente precisa, então vamos implementar nesse momento o get. Pra gente implementar o get aqui, eu vou colocar aqui a Func, a gente vai ter que relacionar esse ao nosso banco de dados, o nosso ProductDB, e eu vou colocar aqui get, que recebe um ID, que é uma string, e vai retornar pra gente um Application.ProductInterface, a gente está retornando um tipo de produto. Lembrando pessoal, isso é muito importante, eu não precisava necessariamente ter uma interface de produto, eu quis ter o mais purista possível, mas eu poderia passar o produto direto aqui, mas aqui eu estou reduzindo o acoplamento mais ainda, porque eu poderia ter vários tipos de produto, mas é o que é, e aqui ele também pode retornar pra gente um erro.

**[04:55]** Legal? Agora a gente vai fazer essa implementação, a gente vai trabalhar com banco de dados, a gente vai fazer com um monte de coisa, mas o grande ponto aqui é que pra facilitar nossa vida, eu não vou colocar um MySQL, eu não vou colocar um Postgres, nada disso, eu vou trabalhar com um banco de dados, que ele é facinho de a gente utilizar, que é o Sycolyte, o Sycolyte, deixa eu colocar aqui a chamada dele é matn-sycolyte3, esse cara aqui, esse cara, ele vai nos ajudar bastante, porque a gente consegue gerar um arquivo, pra gente conseguir trabalhar, então basicamente é essa a pegada, porque eu coloquei um underline, pra não ter que ficar colocando o gosqlite3 e o meu comando ali o tempo inteiro, então agora o que eu vou fazer, agora a gente vai começar a brincar com toda essa nossa parada, eu vou fazer o seguinte, eu vou criar agora uma variável, var product, e nesse var product eu vou colocar aqui, application.product, então eu estou definindo que eu estou criando um produto aqui mesmo, e agora a gente vai ter que trabalhar aqui com o SQL, muita gente que utiliza SQL, tem gente que usa ORM, então fica ali a gosto do freguês, a gente vai utilizar SQL aqui, porque vai ficar bem fácil pra gente conseguir trabalhar, stmt, statement e error, e aqui eu vou colocar p.db, que é esse db aqui que eu estou acessando, e agora

**[06:42]** eu vou colocar aqui, prepare, eu estou utilizando prepare e stmt, pra evitar aqueles problemas de SQL Injection que infernizam a vida de muita gente, então eu vou colocar aqui, select id, name, price, select id, name, price, status, from, product, where id é igual a interrogação. Agora que eu tenho a minha query SQL, eu vou colocar o nosso querido if error, se ele tiver o nosso error aqui, a gente vai retornar aqui pra ele, 1000 e um error aqui, show de bola, e caso contrário, a gente vai utilizar o nosso statement, então eu vou fazer o seguinte, error aqui é igual a statement.queryRow, e aqui eu vou passar o seguinte, eu vou passar o meu id, que é esse id aqui, que eu vou querer usar, e eu vou colocar aqui, scan, esse scan eu vou relacionar cada item que eu estou buscando, com um atributo aqui do meu product, então o que acontece, eu estou dizendo que o primeiro item aqui que eu vou trabalhar, simplesmente é, product.id, perceba que eu estou passando aqui como referência, então ele vai alterar esse nosso product aqui, então eu vou colocar product id, aí

**[08:27]** eu vou colocar product name, vou colocar product.price, e product.status, são esses caras que eu tenho, e agora novamente eu verifico o erro, se tiver um erro, eu vou retornar nil, caso não tenha um erro, eu vou retornar o meu product, e vou retornar nil aqui pra gente, beleza? Então com isso aqui meu povo, a gente já fez a implementação aqui do nosso primeiro método aqui, que vai nos ajudar a gente trabalhar com o banco de dados no nosso sistema. No próximo vídeo o que a gente tem que fazer, vamos criar um teste, vamos criar uma tabela, vamos fazer aqui uma brincadeira, para ver se essa parada está funcionando, fechou? Então um grande abraço, até o nosso próximo vídeo.

---

← [Finalizando implementação do service](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a10-finalizando-implementacao-do-service.md) · [Preparando testes de banco de dados](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a12-preparando-testes-de-banco-de-dados.md) →
