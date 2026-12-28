---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Entidade categorias"
aula: 1
titulo: "O conceito da pirâmide de testes"
duracao: "06:21"
status: transcrita
conteudo_id: 8266
video_id: "197164f6-4733-4c67-a08e-4ec1b5778995"
temas: []
---

# O conceito da pirâmide de testes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Entidade categorias](f330-m03-entidade-categorias.md)

← [Código-fonte](../m02-codigo-fonte/f330-m02-a01-codigo-fonte.md) · [Criando o projeto base com Gradle](../m03-entidade-categorias/f330-m03-a02-criando-o-projeto-base-com-gradle.md) →

## Transcrição

**[00:00]** Olá pessoal seja bem-vindo ao módulo de criação do domínio categoria. Nesse módulo a gente vai criar o nosso domínio de categoria, toda a estrutura de categoria e para começar a criar a gente precisa entender primeiro o conceito muito chave que é o conceito dos testes e do TDD, que a gente vai estar utilizando bastante na construção do nosso microserviço. Vamos lá, não sei se você está familiarizado com esse conceito, mas ele é um conceito muito difundido, quem principalmente ajudou a difundir foi o Martin Fowler, ele tem um post muito bom sobre a pirâmide prática de testes, mas eu vou explicar aqui rapidamente o que é esse conceito. Então a ideia é que a gente divida a nossa aplicação em três tipos de testes principais, os testes unitários, que a gente chama de unit, os testes integrados e os testes end-to-end, então visando, entenda que os testes unitários eles são muito rápidos e a nossa base, a gente vai estar forrado de teste unitário na nossa aplicação, os testes integrados eles são um pouco mais lentos que o unitário, e os end-to-end são muito mais lentos e a gente vai ter em bem menor quantidade. Mas o que são cada um deles? Então vamos começar aqui pelo unitário. Então os testes unitários eles verificam unitariamente o funcionamento de determinada parte do código, independente se há ou não integração. Por quê? Porque se houver integração a gente vai mocar essa informação com uma ferramenta de moque qualquer, por exemplo com um moquito aqui no java. Os testes unitários, eles são

**[01:44]** sempre definidos como a menor parte testável do nosso projeto, então a gente pode testar uma classe, a gente pode testar uma função, um simples comportamento dentro de um método. É importante salientar que foi o que eu comentei, então são extremamente rápidos por não depender de framework. O teste unitário ele não depende de framework algum, ele é o teste que a gente deve ter mais na aplicação e deve executar exclusivamente com o JUnitRunner, perfeito? Teste integrado então. O intuito desse teste, ele é verificar se duas ou mais unidades que se interagem estão funcionando como esperado. E aqui a gente não está falando de a classe A que depende da classe B, não, a gente está falando da nossa classe, do nosso comportamento junto a algo do framework.

**[02:39]** Então, por exemplo, ele é geralmente utilizado para testar isoladamente o nosso sistema com o sistema integrado ao framework e encontrar onde encontrará muito teste integrado na camada de infraestrutura. Então, como a gente precisa testar o nosso comportamento, o nosso código junto ao framework, o framework é encontrado na camada de infraestrutura e é mais nessa camada que haverá muito teste integrado, perfeito? E quais exemplos de testes são esses? Então, por exemplo, testar se o framework está fazendo corretamente o bind do que veio da requisição para o nosso objeto ou para o nosso controller. Testar se o repositório que a gente está chamando que vai até o MySQL e persiste alguma informação, está de fato persistindo no banco de dados, seja ele em memória, seja ele em MySQL. Testar, por exemplo, se uma chamada HTTP que a gente está fazendo está indo com os parâmetros corretos, está indo com o verbo correto, então a gente poderia utilizar um RMOC para isso.

**[03:38]** Então, a gente precisa de uma parte do... a gente precisa subir o framework, pelo menos uma parte dele, então a parte de persistência, a parte de REST, a parte de chamadas HTTP, para que a gente possa testar em conjunto. E esse subir uma parte do framework demora um pouco, demora mais do que o unitário que não precisa subir nada e demora menos do que o end-to-end que sobe o sistema inteiro, perfeito? Então, por último, o que são os end-to-end? O end-to-end simula um usuário no seu ambiente real, ou seja, simula todo o processo de um usuário abrindo o navegador, preenchendo um formulário, enviando esse formulário, gerando requisições para o nosso servidor. Só que no contexto da nossa aplicação, do nosso microserviço, a gente não vai fazer esse teste end-to-end simulando um navegador, utilizando, sei lá, um Cucumber da vida, a gente vai utilizar essa nomenclatura de teste end-to-end para os testes que simulam todo o comportamento, mas apenas nos end-points. Então, por exemplo, eu posso fazer um teste criando uma categoria, chamando o end-point create, e depois fazer um teste list-all, simulando uma listagem lá no controller que vai bater nos nossos casos de uso, que vai bater nas entidades, que vai no banco de dados, que vai retornar essas informações.

**[05:01]** Então, a gente testa desde o controller todo o nosso sistema, que é basicamente o que um usuário chamaria. E por que os testes integrados são realmente importantes? Para que a gente não caia nesse problema aqui. Então, está vendo? Houve um teste unitário da parte da porta esquerda, houve o teste unitário na parte da porta direita, só que aí, quando colocou tudo junto, não funcionou. Então, por quê? Porque a porta abria de correr, não abre da frente ou pra trás. Então, testou a porta, a porta corria. Testou o cadeado, o cadeado prende. Aí, na hora de pôr junto a porta com o cadeado, não funcionou. Justamente pelo que eu comentei, porque a porta era de correr. Então, os testes integrados vão nos ajudar nisso. A gente testou o nosso código, o nosso método, e ele funcionou. O Spring testou o método de acesso ao banco, funcionou. Agora, vamos testar se o nosso código de acesso ao banco está funcionando junto com o Spring. Esse é um exemplo clássico.

**[06:04]** E é isso. Então, a gente vai agora partir para o domínio de categoria. É muito importante que você tenha esse conhecimento da pirâmide de testes, porque a gente vai utilizar muito aqui pra frente. Combinado? Então, até isso. Te vejo na próxima aula.

---

← [Código-fonte](../m02-codigo-fonte/f330-m02-a01-codigo-fonte.md) · [Criando o projeto base com Gradle](../m03-entidade-categorias/f330-m03-a02-criando-o-projeto-base-com-gradle.md) →
