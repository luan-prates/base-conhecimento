---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Iniciando projeto exemplo"
aula: 4
titulo: "Criando teste para nosso usecase"
duracao: "10:59"
status: transcrita
conteudo_id: 8499
video_id: "becc5685-c406-4960-915b-a621e0918d18"
temas: []
---

# Criando teste para nosso usecase

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Iniciando projeto exemplo](f323-m04-iniciando-projeto-exemplo.md)

← [Criando entidade Product](../m04-iniciando-projeto-exemplo/f323-m04-a03-criando-entidade-product.md) · [Desenvolvendo caso de uso](../m04-iniciando-projeto-exemplo/f323-m04-a05-desenvolvendo-caso-de-uso.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora nós já temos aqui a nossa entidade, Product, que a gente criou pra gente conseguir trabalhar com esse cara. Agora o que eu vou precisar depois desse cara aqui? Eu vou precisar pensar que em algum momento esse cara, a gente pode precisar, nesse modo, falar com o mundo externo, por exemplo, pra acessar um banco de dados, legal? Pra gente falar com o mundo externo, lembra, se você tá lembrado um pouco de Clean Architecture, o Clean Architecture, ele pensa sempre no quê? Num Gateway, né? O Gateway, basicamente, é uma interface que fala quais são os métodos que você tem pra falar com o mundo externo.

**[00:45]** E, normalmente, a gente pode implementar um repositório que fala com o mundo externo implementando esse Gateway. Então o que eu vou fazer aqui? Eu vou criar um camarada aqui chamado Gateway, tá? E esse meu Gateway aqui, ele vai ter o quê no final das contas aqui? Eu vou chamar esse cara aqui de Product.Gateway.ts, legal? E aqui esse Product Gateway vai ser o seguinte, Export, Default, Interface, Product, Gateway, legal? E o meu Product Gateway, ele vai ter o quê aqui de método? Eu vou chamar aqui, ele vai ter um AddProduct, legal?

**[01:32]** Onde ele retorna um void, que eu não quero saber, eu só quero adicionar o produto, né? Eu não quero adicionar e receber alguma coisa de volta, eu dou um Add e tô feliz e contente. Outra coisa que eu quero fazer é um Find, tá? Então eu vou dar um Find, onde eu passo um id, que é uma string, e retorno o meu produto. Galera, é simplesmente essas operações que a gente vai ter, principalmente quando nós formos ler um banco de dados, legal? Então esse é um ponto que a gente vai precisar ter aqui pra gente. Outra coisa que nós vamos precisar ter aqui, né? Nós vamos precisar, no final das contas, ter o nosso Use Case, né? O que o Use Case é?

**[02:17]** É uma necessidade de um cliente final em realizar uma operação. Então nesse nosso caso aqui, eu vou criar uma pasta chamada de Use Case, e dentro desse Use Case, o que eu vou fazer? Eu vou adicionar qual que é o Use Case que eu quero trabalhar. Então o meu primeiro Use Case aqui é o meu Add-Product, legal? O que vai ter nesse meu Add.Product aqui no final das contas? Eu vou precisar, eu já vou criar os arquivos, e daí a gente trabalha em cima desses arquivos, tá? Então eu vou precisar ter um DTO, tá? Então, Add, opa, tá difícil aqui, hein? Add-Product.DTO.ts, ou seja, que vai ser basicamente a minha interface de entrada e saída, legal?

**[03:11]** Outra coisa que eu vou precisar ter é o meu caso de uso em si mesmo, né? Ou seja, vai ser um Add-Product.UseCase.ts, e o meu próximo arquivo que eu sei que eu vou precisar é o meu Add-Product.UseCase.Spec.ts, porque a gente vai ter que criar teste, galera, não tem jeito, temos que criar teste pra gente conseguir garantir que o nosso sistema tá funcionando, beleza? Então agora que a gente já tem esses caras aqui, vamos começar pelo teste, tá? Vamos pensar um pouquinho em TDD, Red, Blue, Green aqui, mas a grande sacada aqui é a gente começar pra pensar no que a gente precisa aqui nesse momento, tá?

**[03:56]** Então vamos pensar o seguinte, eu preciso testar a adição de um novo produto, legal? Então eu vou dar aqui um Describe, Add-Product.UseCase.UnitTest, e quando eu tô colocando que esse cara aqui é um UnitTest, galera, eu tô colocando que eu vou testar essa parada independente de banco de dados, eu não tô pensando em fonte de dados, eu não tô pensando em repositório, eu quero testar o meu UseCase, tá? Se eu for precisar mocar alguma coisa, a gente moca pra gente conseguir trabalhar. Então a primeira coisa que a gente tem que pensar é o seguinte, eu vou falar It should add a product aqui pra mim, legal?

**[04:43]** E pra isso, obviamente, né, essa operação vai ter que ser assíncrona, vou ter que dar um Async, opa, e aqui a gente vai trabalhar com esse cara, legal? Como é que eu vou pensar, galera, pra gente conseguir adicionar um produto? Pra gente adicionar um produto, eu vou ter que pensar na seguinte forma, eu vou precisar ter alguém que vai me ajudar a inserir esse produto em algum lugar, pode ser um banco de dados, pode ser uma chamada de API, não interessa. Então isso aqui eu vou pensar num repositório, porque eu vou precisar persistir esse dado em algum lugar.

**[05:29]** Outra coisa que eu vou precisar, eu vou precisar ter o meu UseCase, pra eu conseguir trabalhar com esse cara. Outra coisa que eu vou precisar ter é o input, os dados que eu vou colocar nesse meu UseCase. Outra coisa que eu vou precisar fazer aqui também é conseguir depois ter o resultado, ter o output disso, ou a execução desse camarada aqui que a gente vai precisar. Normalmente quando a gente cria um UseCase, como que a gente cria um UseCase? Eu posso colocar const UseCase é igual a new AddProduct UseCase, por exemplo, legal?

**[06:14]** E depois o que eu vou precisar, eu vou fazer com que o meu UseCase dê um execute, por exemplo, numa variável de input aqui pra mim, basicamente é isso que eu tô querendo. Para essa minha execução vai ter que armazenar algo no meu banco de dados, correto? Então provavelmente eu vou precisar de um repositório, então eu vou colocar aqui um const ProductRepository que é igual a um new ProductRepository, mas depois a gente melhora essa parada aqui e provavelmente o meu repositório ele vai entrar, ser injetado aqui no meu UseCase, legal?

**[07:00]** Esse input que eu tô precisando, ele provavelmente tem que ter algumas informações, legal? Ou seja, a gente tem que pensar no DTO, no final das contas, que a gente vai ter no nosso input, então vou dar um const é igual a, opa, const input é igual a, o que eu preciso passar aqui pra inserir um novo produto? Um name no meu produto, tá? Eu vou colocar Product1, uma description, o meu purchasePrice e o meu stock, legal? E quando agora eu vou inserir esse cara, tá tudo bem, legal? Então olha só que interessante como a gente está pensando em criar o nosso teste aqui.

**[07:47]** Quando a gente verificar essa parada, eu vou querer saber se o meu repositório ele foi chamado, legal? Então olha só que interessante galera, comece a perceber que o que a gente está fazendo aqui é uma estruturação dos nossos testes, pensando no que? Para garantir a chamada do nosso cara. Nós temos repositórios prontos, galera? Não temos, tá? Nós não temos repositórios prontos, a gente tem o nosso gateway e a gente sabe que o nosso gateway ele tem um método add, então o que eu posso fazer aqui? Eu posso trabalhar, por exemplo, com um mock, né? Então o que eu posso pensar alguma coisa do tipo é o seguinte, olha só que interessante, eu posso criar aqui um const, um mockRepository, e esse mockRepository, o que ele vai ter no final das contas?

**[08:46]** Ele vai ter que ter dois métodos, ele vai ter que ter um método a add, que no final das contas a gente vai trabalhar com o geste aqui, que vai trabalhar aqui para a gente. O outro método que ele tem que ter é o find também aqui. Então com isso aqui, galera, eu tenho um mock e agora aqui esse meu productRepository, o que eu posso fazer? Eu posso colocar que esse cara é um mockRepository, legal? A gente tem essa nossa classe de addProduct ainda? Não temos, a gente vai ter que criar essa nossa classe para a gente conseguir trabalhar. Então para essa classe poder executar algo, a gente precisa desses dados. Então vamos organizar aqui, eu vou copiar esse cara aqui, vou abrir esse cara no formato aqui para a gente pensar nesse DTO, Data Transfer Object, onde eu vou colocar o seguinte, export interface addProductInputDTO, e aqui eu vou ter um name, opa, eu vou colar esse cara aqui para ficar mais fácil para eu não esquecer dos campos, então eu vou ter um name, que é uma string, eu vou ter uma description, que é uma string, eu vou ter um purchasePrice, que é um number, e eu vou ter um stock, que é um number aqui para mim, legal?

**[10:14]** Então com isso aqui, eu já posso trabalhar aqui para mim. Show de bola, galera? Então estou feliz, estou contente, o que é esse youpi aqui? Não tem nada de youpi, tá? Então dessa forma aqui, eu estou feliz. Show? Então o que eu vou fazer? Esse cara aqui é basicamente esse cara aqui, então eu não vou ter problema com a minha execução. Agora o que eu vou fazer vai ser, no final das contas, criar o meu use case para que nós possamos fazer essa execução. O que acontece agora, pessoal? Eu não quero fazer com que esse vídeo fique gigante, então eu vou parar ele por aqui e a gente continua no próximo para criar o nosso use case. Um grande abraço e até mais.

---

← [Criando entidade Product](../m04-iniciando-projeto-exemplo/f323-m04-a03-criando-entidade-product.md) · [Desenvolvendo caso de uso](../m04-iniciando-projeto-exemplo/f323-m04-a05-desenvolvendo-caso-de-uso.md) →
