---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Usecases categoria"
aula: 3
titulo: "Importando o mockito para mockar comportamento"
duracao: "03:42"
status: transcrita
conteudo_id: 8337
video_id: "9bc9fba4-3645-4453-916b-f5f7d3e40c14"
temas: []
---

# Importando o mockito para mockar comportamento

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Usecases categoria](f330-m04-usecases-categoria.md)

← [Criando a estrutura base de Usecase](../m04-usecases-categoria/f330-m04-a02-criando-a-estrutura-base-de-usecase.md) · [Testes unitários do caso de uso de criação de categoria](../m04-usecases-categoria/f330-m04-a04-testes-unitarios-do-caso-de-uso-de-criacao-de.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula, e na aula de hoje a gente vai começar já a parte de pôr a mão na massa para começar a criar os nossos casos de uso, só que antes de criar os casos de uso, vamos começar praticando o TDD, que é criar os testes e depois criar os casos de uso. E antes de criar o TDD, eu preciso contar para vocês essa nova ferramenta que eu estou introduzindo aqui no curso, que a gente vai usar muito daqui pra frente, que é o Mokito. Eu não sei se você já conhece o Mokito, mas ele é basicamente uma biblioteca amplamente utilizada para mocar comportamento em interfaces, classes e objetos. E o que significa mocar comportamento?

**[00:46]** É basicamente eu criar um comportamento, eu simular um comportamento objetivo, um comportamento que eu desejo em um método. Então, por exemplo, vamos supor que a gente tem uma interface chamada carro, e essa interface tem um método chamado buzinar. Em vez de eu criar uma classe, que seria a implementação de um carro ou truck, eu implementar essa classe e implementar esse método, eu posso fazer com que o Mokito implemente dinamicamente essa interface para mim, e aí sim eu dou um comportamento para o método buzinar. Então, ele permite que a gente diminua muito o boilerplate do nosso código, simplesmente utilizando a biblioteca.

**[01:36]** E além disso, ao mocar um objeto ou espionar um objeto, a gente consegue verificar o comportamento depois, verificar se tal método foi chamado ou não, verificar se tal método foi chamado com alguns parâmetros ou não, a gente consegue verificar muita coisa e é uma ferramenta absurdamente potente, principalmente na hora de fazer tanto assertions quanto mocar comportamento. Então, como é que a gente vai incluir ele aqui? Para incluir a gente vai digitar aqui no Google um cara chamado Mokito, Jupiter e Maven. Por que do Maven? Porque eu quero que o Google já me retorne o primeiro cara vindo do Maven Repository, que é basicamente os repositórios de todas as bibliotecas do Maven, e eu quero já pegar esse cara aqui.

**[02:25]** Por que essa versão? Porque esse cara é a versão do Mokito que já faz a integração com o Jupiter, que é a versão 5 do JUnit, Jupiter justamente é o codenome dele. Então a gente vai importar, vamos vir aqui dentro do nosso pacote Application, build.gradle e a gente vai importar ele aqui embaixo do Jupiter e a gente vai syncar. Para baixar a dependência, agora que a gente modificou o arquivo, tem duas maneiras. A primeira dela é utilizar esse defaultinho que apareceu aqui ou expandir a aba do Gradle, clicar aqui em cima, bem na raiz mesmo e clicar nesse Reload aqui. Aí ele vai ler todos os arquivos build.gradle e vai sincronizar para a gente. Para testar que está funcionando, a gente pode vir até aqui nessa nossa classe de teste que ela já caiu em desuso, porque o use case virou uma abstração, a gente pode tirar isso aqui.

**[03:18]** E a gente pode ver, utilizar extend with Mokito extension.class, tá vendo? Se você importou, se você conseguiu fazer isso aqui, significa que você importou com sucesso o Mokito e já está pronto para avançar para a próxima aula, que é onde a gente vai de fato começar o TDD da criação de categoria. Combinado? Então, te vejo na próxima aula.

---

← [Criando a estrutura base de Usecase](../m04-usecases-categoria/f330-m04-a02-criando-a-estrutura-base-de-usecase.md) · [Testes unitários do caso de uso de criação de categoria](../m04-usecases-categoria/f330-m04-a04-testes-unitarios-do-caso-de-uso-de-criacao-de.md) →
