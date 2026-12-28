---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Entidades"
aula: 1
titulo: "Entidades"
duracao: "05:17"
status: transcrita
conteudo_id: 7635
video_id: "1a6f8345-1e61-4f8d-90bb-a9e826ef4349"
temas: []
---

# Entidades

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Entidades](f319-m03-entidades.md)

← [Repositório](../m02-codigo-fonte/f319-m02-a01-repositorio.md) · [Configurando projeto typescript](../m03-entidades/f319-m03-a02-configurando-projeto-typescript.md) →

## Transcrição

**[00:00]** Bom, pessoal, o seguinte, um dos principais elementos que a gente está acostumado a falar sempre, são as nossas entidades, as nossas entities, mas, novamente, nesse momento eu quero que você apague tudo que você já ouviu falar sobre entidades no passado. Eu quero que você apague que você usa entidade para relacionar os seus URMs, eu quero que você apague que entidade é uma parada que você coloca os atributos e que você coloca os getters e setters, tá? Eu quero que você esqueça nesse momento e eu quero ir para o lado um pouco mais conceitual para você entender o que é uma entidade de verdade e como que ela vai te ajudar a trabalhar e desenvolver seu software com qualidade de uma forma muito mais coesa, de uma forma muito mais estável para garantir que o coração da aplicação, ele fique ali muito, vamos dizer assim, robusto, beleza?

**[01:08]** Então entidades, vamos lá, uma entidade é algo único que é capaz de ser alterado de forma contínua durante um longo período de tempo, legal? Então isso aqui é uma entidade. Essa definição aqui eu trouxe do livro do Vaughn Vernon, que é chamado de Implementing Domain Driven Design, é aquele livro de capa vermelha. Então o que ele está querendo dizer aqui é o seguinte, uma entidade é um elemento que ele é único, ou seja, eu consigo entender a individualidade desse elemento e que esse elemento ele vai ter características que elas vão podendo ser alteradas conforme o tempo vai passando, legal?

**[02:03]** Vamos dar mais uma volta falando sobre entidade, vamos lá, uma entidade é algo que possui uma continuidade em seu ciclo de vida e pode ser distinguida independente dos atributos que são importantes para a aplicação do usuário, pode ser uma pessoa, uma cidade, um carro, um kit de loteria ou uma transação bancária, legal? Essa definição aqui é do próprio Eric Evans naquele livro, o Domain Driven Design. Então vamos refletir rapidamente aqui o que ele fala, uma das coisas mais importantes nessa definição que ele fala aqui é o seguinte, que uma entidade ela pode ser distinguida independente dos seus atributos, ou seja, a entidade, quando você tem uma entidade no seu sistema, essa entidade ela é única no seu sistema, é basicamente isso que ele está colocando e essa entidade sendo única, você consegue saber que aquele, eu tenho três carros, mas cada carro, apesar de, eu tenho três fuscas azuis, apesar de todos os caras terem quatro rodas, serem pintados de azul, ter volante, etc., cada cara é um cara diferente, eles têm as suas individualidades, então é normalmente, sei lá, o número do chassi, sei lá, o número da placa, é o cara que diferencia aquele fusca, por exemplo, legal?

**[03:43]** Então é basicamente, e conforme eu tenho esse fusca, eu posso ir pintando, eu posso ir mudando o pneu, eu posso ir customizando ao longo da vida dele, mas o grande ponto é que ele é sempre ele, tá, esse aí é o nosso ponto e é exatamente isso que acontece com a nossa entidade, então o que a gente pode dizer que entidade é algo que tem uma identidade, essa é a principal característica de uma entidade, a principal característica de uma entidade é que você consegue distingui-la, tá, de todos os outros elementos, legal? Então eu tenho os fuscas e eu consigo distinguir um fusca do outro, mesmo que eles sejam parecidos, um irmão gêmeo, mesmo assim eu consigo ter uma diferença entre um cara e outro, então isso aí é importante e você deve estar pensando, nossa Wesley, mas por que você está pegando tanto nesse ponto?

**[04:42]** Porque essa é a base que você vai ter que ter quando a gente avançar, porque a gente vai ter outros elementos que podem ser inclusive muito parecidos com uma entidade, mas eles não são uma entidade, tá, então por isso que é importante você entender, legal? Então o que vai acontecer a partir de agora? Eu vou dar alguns exemplos de entidade, tá, e a gente vai seguindo aí para frente para chegar em outros elementos e depois você vai conseguir comparar inclusive esses elementos aí com as entidades, maravilha? Então até o nosso próximo vídeo para a gente entender esses caras aí.

---

← [Repositório](../m02-codigo-fonte/f319-m02-a01-repositorio.md) · [Configurando projeto typescript](../m03-entidades/f319-m03-a02-configurando-projeto-typescript.md) →
