---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Entidade"
aula: 5
titulo: "Primeiros testes de Categoria"
duracao: "12:15"
status: transcrita
conteudo_id: 11479
video_id: "8bcbef6a-d52c-4e31-82ed-6dc70269fed5"
temas: []
---

# Primeiros testes de Categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Entidade](f344-m04-categoria-entidade.md)

← [Sobre pirâmide de testes e tdd](../m04-categoria-entidade/f344-m04-a04-sobre-piramide-de-testes-e-tdd.md) · [Testando outras operações de Categoria](../m04-categoria-entidade/f344-m04-a06-testando-outras-operacoes-de-categoria.md) →

## Transcrição

**[00:00]** Salve, Jazz! Beleza? Vamos continuar nossa saga aqui no CodeFlix, nosso time do catálogo. Então, na última aula, nós discutimos sobre o pirâmide de testes e TDD. Eu expliquei como que a gente vai acabar utilizando isso no curso. Nós vamos criar aqueles três níveis da pirâmide e TDD, a gente vai acabar trabalhando com alguns conceitos. A gente vai criar o teste depois. Eu não quero trabalhar antes que eu entenda que isso vai ser mais produtivo para vocês. Então, nessa aula aqui, vamos começar a trabalhar com o Jazz para ver como que a gente testa a nossa aplicação. Então, nós temos aqui a nossa pastinha Domain. Eu gosto de utilizar uma abordagem de criar aqui uma pasta testes com dois underscores prefixando e sufixando. E aí, eu vou criar aqui com o mesmo nome.

**[00:46]** Às vezes, a gente deixa o teste na mesma pasta, mas como a gente vai ter outras coisas aqui, eu não quero complicar. Então, eu vou colocar o mesmo nome. Aí, eu posso colocar um spec ou teste. Tem algumas pessoas que usam teste, tem outras pessoas que usam spec, tanto faz. E aqui, eu posso ir criando os meus testes. E aí, o teste, ele é um estilo procedural. Eu gosto de trabalhar com os testes no JavaScript por conta disso. E aqui, a gente define a nossa lógica de teste, o que a gente está querendo aferir, no final das contas, e o teste vai passar ou não. Então, por exemplo, se eu quiser falar aqui, eu espero, isso aqui é tudo já da base do Jest. É bom de trabalhar com TypeScript, porque a gente vê toda a tipagem disso aqui. Se eu quiser ver se 1 mais 2 é igual a 3, eu posso usar aqui o toBeam, só para a gente poder ter o nosso primeiro teste aqui.

**[01:39]** Show de bola. Então, como que eu rodo isso aqui? A gente vai fazer o npm run test. Aí, ele vai rodar todos os testes que tem na aplicação e passou. Para ser bem efetivo aqui, nós podemos passar o duplo dash para poder passar a opção menos menos watch. Aí, ele vai sempre rodar toda vez que eu mudar aqui o teste. Se eu ficar salvando, ele roda ali novamente e fica bem produtivo. Como a gente vai ter muita coisa para poder testar aqui nessa categoria, eu posso criar aqui uma suite de testes. Ele vai englobar ali. Nós podemos colocar um título aqui para ele. Vou colocar assim, category, unit tests. Então, eu vou criando aqui o meu teste.

**[02:28]** Vamos, se for que eu queira começar a trabalhar ali com o construtor. Então, eu vou colocar aqui constructor. Existem várias abordagens de como que você vai nomeando aqui o seu teste. O importante é que esse nome, ele defina muito bem o que você está fazendo. Pode colocar em português, eu não vejo problema nenhum, mas o importante é que você leia isso aqui e fique claro qual a intenção. O teste constructor, eu sei que eu estou testando o constructor e eu sei que eu estou testando o construtor. Então, aqui agora ele mostra esse nomezinho, vai ser legal, porque depois quando a gente tiver outros testes de outras coisas, faz a separação e aí cada teste eu posso ter subníveis. Eu posso ter uma subsuite que envolve um grupo de testes também. Isso me ajuda até às vezes a rodar um subgrupo apenas.

**[03:14]** Eu só quero rodar aquele subgrupo ali. Então, é uma forma de organizar bem interessante. Então, eu vou começar aqui fazendo um const category new, categoria lá da nossa entidade, e eu quero passar aqui um nome igual a movie, que seria uma categoria que a gente vai criar. Beleza. Eu vou salvando aqui, inclusive, será que dá para deixar embaixo? A gente vai vendo. Acho que vai ser melhor. Aí eu quero, então, eu espero que category.categoryId não seja definido, porque a gente não fez a definição ainda.

**[04:04]** Será que eu errei aqui? Errei porque é to be undefined, a gente tem aqui. Deu certo. Eu espero que o nome seja movie, o to be, que a gente já tinha usado antes, e a gente vai fazendo para os outros. Tem vários desses métodos de acertação para que a gente possa atender a uma situação. Tem também métodos para poder tratar a erro, a gente vai vendo isso aqui durante o curso. Então, eu tenho descrição. O executive aqui pode ser até o to be truth. Esse aqui é a mesma coisa lá do true, tanto faz. E no caso da data, o compiler até me sugeriu aqui, eu não sei exatamente o valor, porque o teste basicamente é você fazer uma operação, ter uma entrada de dados e depois fazer a verificação.

**[05:01]** Eu não sei qual o valor tem aqui, a gente até poderia fazer um faker de data, mas não tem necessidade. Eu já estou satisfeito de verificar se ele é uma instância de data. Pronto, já fiz aqui o meu teste. Então, trabalhando com o TDD, lá dentro do livro nós temos o chamado de AAA, que são esses caras. A gente divide, isso aqui é uma recomendação do Kent Beck, para a gente poder dividir sempre o teste em arrange, actions e act. Ou melhor, coloquei errado, aqui é act e aqui é o assert. Então, eu vou delimitar o input de dados, alguma movimentação ou algum processamento e depois verifico ali se o que eu processei está de fato condizente com o que eu espero.

**[05:58]** Então, a gente pode colocar isso aqui, até seria um input, o arrange, poderia colocar o arrange como esse objeto, não vejo necessidade nesse caso. Esse aqui seria o act. E aqui é o assert. Tem muitas pessoas que gostam de colocar comentários separando isso aí e tudo mais. A gente, às vezes, pode até ter uma separação em um teste mais complexo. Aqui está muito simples, o teste está ok. Então, isso aqui testa um cenário que eu tenho em relação à categoria, mas eu tenho outros, eu posso ter um cenário que eu vou criar a categoria com outros dados. Então, vamos usar essa mesma variável aqui, categoria.collect. Agora, eu quero fazer aqui a criação passando mais dados.

**[06:46]** Vamos ver se o Copilot me dá uma sugestão. Vamos passar todos os dados aqui, eu quero criar com o isActive false e uma data de criação também. Então, essa data de criação aqui, até mesmo para que a gente consiga aferir depois, eu posso criar ela assim. Porque se eu passar ela diretamente aqui, fica ruim para a gente poder usar. Aí, novamente, a gente faz a turminha dos expect, eu espero que seja o quê? Que são as aferções que a gente está fazendo. Então, o id a gente não mexeu ainda, está indefinido, o nome precisa ser movie, a descrição precisa ser... Agora, movie description aqui em cima foi null, precisa ser falso o isActive e a data precisa ser exatamente essa aqui de cima.

**[07:40]** Então, salvando, ok, nosso teste continuou dando certo. Vamos fazer o teste falhar? Se eu colocar um valor aqui que não é, ele vai mostrar o erro aqui para a gente. O bom do Jest é que ele mostra exatamente aonde está acontecendo o erro para você poder fazer a verificação. Passei o quê aqui? Received. Eu passei movie em expect, que é o que eu estou esperando, estou esperando o movie 1, então está errado. Beleza. E aqui é importante que a gente vá se testando essa variação. Então, posso ter também aqui, se eu quiser, uma categoria passando aqui o id, poderia ser interessante também, mas eu não quero me preocupar com id exatamente aqui nesse teste.

**[08:32]** Vou passar aqui um movie e somente um description, que seria uma outra opção também, porque aqui dentro do nosso construtor, eu aceito todos os outros dados que são opcionais. Então, fazendo dessa forma, a gente vai lá e gera as mesmas acertações. Então, aqui descrição, o isActive tem que ser true e a data tem que ser pelo menos um date. Você vai fazendo a variação conforme você sente que é necessário. Uma outra abordagem que nós podemos usar aqui também é uma separação desses testes. Isso aqui poderia virar um describe, se a gente quisesse, num describe. A gente não deixa esses expect soltos, nós temos que colocar isso aqui dentro de um teste e em cada grupinho desse aqui poderia virar...

**[09:27]** Aqui o difícil é você encontrar um contexto, um nome. Por exemplo, eu tenho o testconstructor1, ou um nome bem sugestivo. O legal de ter uma string aqui é que eu posso comparar, já está dando até uma sugestão. Então, eu colocaria esse grupinho aqui dentro também. À medida que você vê que está ficando muito grande, é interessante fazer essa mudança que ele vai mostrando aqui, na hora que você vai... Até eu gostei desse nome aqui. Muito que você vai ver na comunidade também gosta de usar o should. Deveria criar uma categoria com os valores padrão.

**[10:19]** Aqui eu poderia criar com todos os valores. O CoPilot está me sugerindo umas coisas bem legais aqui. Deixa eu abrir para poder ficar um pouco melhor. Pego esse switch aqui também. E aqui no caso, vou usar constante, já que eu estou fazendo a separação, aqui também vira constante. E esse último grupo aqui, vamos ver se o CoPilot... Não estou usando. Aqui eu vou colocar um constructor 3. E aqui eu coloco constante.

**[11:11]** Será que ele me dá uma outra sugestão para isso aqui? É que aqui eu estou criando... Precisa criar... should.create.aCategory withName andDescription, por exemplo. Não tem problema ser grande. Olha só como que fica legal agora, né? A gente faz essa separação. E aí, você depois tem todo aquele relatório dos testes. Em outras linguagens de programação, isso aqui é muito mais complicado. Você trabalha com os testes orientados a objetos, então é difícil colocar os nomes. O JavaScript é uma linguagem meio bacana por permitir isso aqui. Então, isso aqui serve como referência para a gente poder já entender como funciona essa questão dos testes.

**[12:00]** Eu delimitei alguma coisa, fiz aqui o expect do próprio Jest, e a gente tem aqui as várias opções que a gente vai vendo também durante o curso, pessoal. Então, vamos seguindo a nossa saga. É isso aí, e até a próxima. Legendas pela comunidade Amara.org

---

← [Sobre pirâmide de testes e tdd](../m04-categoria-entidade/f344-m04-a04-sobre-piramide-de-testes-e-tdd.md) · [Testando outras operações de Categoria](../m04-categoria-entidade/f344-m04-a06-testando-outras-operacoes-de-categoria.md) →
