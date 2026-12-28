---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Iniciando projeto exemplo"
aula: 6
titulo: "Criando teste do ProductRepository"
duracao: "07:13"
status: transcrita
conteudo_id: 8508
video_id: "0f9b8d0c-61aa-42b3-8d6f-461135a6a8f0"
temas: []
---

# Criando teste do ProductRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Iniciando projeto exemplo](f323-m04-iniciando-projeto-exemplo.md)

← [Desenvolvendo caso de uso](../m04-iniciando-projeto-exemplo/f323-m04-a05-desenvolvendo-caso-de-uso.md) · [Implementando create product](../m04-iniciando-projeto-exemplo/f323-m04-a07-implementando-create-product.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora que a gente já tem o nosso caso de uso pronto, vamos ver a gente persistir esses dados no banco de dados, tá? Pra isso, o que que eu vou fazer? Eu vou criar uma pasta aqui chamada de Repository. E nessa minha pasta de Repository, o que que eu vou fazer? Eu vou criar, primeiramente, um model. Eu vou trabalhar com o SQLite, tá? Então, eu vou chamar esse cara diretão aqui, tá? Então, eu vou chamar de Product.model.ts e esse cara aqui, então, eu vou ter um camarada mais ou menos assim. Export, Class, ProductModel, Extends, Model, e esse Model é o SQLite TypeScript aqui pra mim.

**[00:48]** Legal? Pra isso, eu preciso subir algumas annotations. A minha primeira annotation é arrobaTable e essa arrobaTable, o que que esse cara tem? Ele tem o nome da tabela, que é Tables, que é Product. E eu vou falar que eu não quero que ele gere, seja timestamped, eu quero que ele seja false, que a gente vai controlar esse cara aqui. E agora, aqui dentro, a gente vai colocar os campos que a gente precisa, né? Então, eu vou colocar assim, ID, que é a minha String, eu vou precisar o Name, que é a minha String, o Description, o PurchasePrice, o StockNumber, o CreatedAt, e o UpdatedAt. Porém, o meu String aqui, o meu ID String, o que que ele é?

**[01:35]** É uma chave primária. Então, eu vou colocar arroba, PrimaryKey, e eu vou falar que a coluna dele, né? Column, e eu vou colocar assim, ó. Allow Null é igual a false. Não quero permitir esse cara ser false. Legal? E agora, todos esses caras aqui, eu simplesmente vou colocar coluna, coluna, coluna, coluna, coluna, e coluna. Beleza? E com isso, então, eu já tenho o meu Model que eu vou trabalhar com o meu SQLite para eu trabalhar com o banco de dados.

**[02:23]** Legal? Agora que eu já tenho esse cara bonitão, eu vou criar o meu repositório em si. Então, eu vou colocar aqui, ó. Product.Repository.ts, e eu vou criar já também o meu Product.Repository.Spec.ts. Legal? Sendo que esse meu Spec vai ser o que eu vou querer testar aqui para mim. Então, eu vou colocar Describe, entendeu? Product.Repository.Test. E aqui, eu não vou mocar nada no final das contas, tá, galera? Eu vou fazer um teste com o banco de dados mesmo. Vai ser um banco de dados em memória, mas eu não vou colocar. Então, eu vou colocar let SQLite, do tipo SQLite.

**[03:10]** Deixa eu fazer o meu import aqui. Legal? E agora, eu vou colocar um before. Before each. E nesse meu before each, galera, o que eu vou colocar? Eu vou instanciar o meu SQLite, colocando ele em memory, tá? Vou colocar para ele fazer o login como false. E eu vou pedir para ele dar um sync. Force true, porque cada vez que ele rodar esse cara, eu quero que ele sincronize, cria minhas tabelas de banco de dados e coisas desse tipo. Legal? E agora, aqui em dentro, ainda, desse cara, o que eu quero fazer, galera?

**[03:55]** Eu quero simplesmente fazer o seguinte. Eu quero dar um await. SQLite.AddModels, e aqui eu vou colocar o nosso ProductModel aqui para a gente. Sendo que esse nosso ProductModel, ele não conseguiu achar. Será que é esse cara aqui? Export. Default. Class ProductModel. Será que o nosso VS Code aqui não está nos ajudando? Deixa eu digitar aqui ProductModel para ver se esse cara... AddModels, ProductModel.

**[04:41]** Depois eu vejo esse camarada aqui. Deixa eu abrir e fechar ele de novo, ver se esse cara ajuda aqui. Outra coisa que eu preciso aqui também é que aqui seja a sync, né? E esse cara aqui... Bom, não estou achando o meu model. Await. Eu vou dar um SQLite.Sync aqui para mim. E em tese estaria certo se o meu AddModels não estivesse dando ruim, galera. Eu vou tentar importar esse cara aqui somente por questão aqui para ver se a gente consegue. Vamos ver. Import ProductModel from Product.Model.

**[05:37]** Dessa forma aqui. E ele não está achando o meu ProductModel mesmo. O que eu digitei aqui? ProductModel. ExtendsModel. Não fiz nada de errado. Em tese está certo. Export. Não precisava nem ser default. Export Class ProductModel. ExtendsModel. Está certinho. Depois a gente dá uma olhada nesse cara aqui. Ah, achou. Show de bola. Então, vamos lá. Agora que a gente tem o nosso BeforeIt, a gente vai fazer o quê? A gente tem um AfterIt. Que a cada vez que ele acaba, esse cara, a gente vai fechar a conexão. Basicamente é isso que a gente vai fazer.

**[06:22]** Legal? E daí a gente vai começar a criar os nossos testes. Legal? Agora, qual é o primeiro teste que eu quero criar? Eu vou colocar It should create a product. Que ele é async. Aqui para mim. Legal? Esse é o primeiro teste que eu quero fazer. E agora, o que nós vamos fazer no final das contas é chamar o nosso caso de uso. Olha só como é que já está ficando bacana. A gente chama o nosso caso de uso, passando o repositório para ele, pega o resultado e faz a verificação.

**[07:07]** Legal? Então, no próximo vídeo, a gente vai fazer essa parada aqui funcionar. Abraço!

---

← [Desenvolvendo caso de uso](../m04-iniciando-projeto-exemplo/f323-m04-a05-desenvolvendo-caso-de-uso.md) · [Implementando create product](../m04-iniciando-projeto-exemplo/f323-m04-a07-implementando-create-product.md) →
