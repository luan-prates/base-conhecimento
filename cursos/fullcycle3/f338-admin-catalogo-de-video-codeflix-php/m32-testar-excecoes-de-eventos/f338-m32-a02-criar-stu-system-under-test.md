---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Testar exceções de eventos"
aula: 2
titulo: "Criar stu system under test"
duracao: "04:04"
status: transcrita
conteudo_id: 9143
video_id: "d8a701b4-d80a-4e33-8834-5a7f1c26c04d"
temas: []
---

# Criar stu system under test

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Testar exceções de eventos](f338-m32-testar-excecoes-de-eventos.md)

← [Boas-vindas ao módulo de testes de exceptions](../m32-testar-excecoes-de-eventos/f338-m32-a01-boas-vindas-ao-modulo-de-testes-de-exceptions.md) · [Testar exception de transactions](../m32-testar-excecoes-de-eventos/f338-m32-a03-testar-exception-de-transactions.md) →

## Transcrição

**[00:00]** Então, a primeira coisa que a gente vai fazer aqui agora no nosso processo de refatoração, mas não só de refatoração, mas principalmente no processo onde a gente vai testar nossas exceptions, e inclusive essas exceptions podem ser testadas nos testes unitários, então o que a gente tem que fazer agora? Trabalhar justamente com um SUT, onde a gente vai trabalhar de forma que não tenha Codesmall no nosso código, ou seja, a gente vai isolar através de um método. Quem vai criar o nosso SUT, que é o padrão, que no caso é o nosso Use Case, eu poderia chamar de Use Case, tanto faz, SUT é simplesmente um padrão que a comunidade segue, então eu vou seguir nesse exemplo aqui, esse padrão, só pra gente ter várias dinâmicas diferentes. Então, falando também sobre os testes unitários, aqui agora a gente vai testar então as exceptions, quando acontecer a exception, o que acontece?

**[00:46]** Os dados ficam orphans no banco, porque a gente vai validar que realmente os dados são deletados, ou seja, o nosso processo de rollback ali funciona e funciona certinho, então agora a gente vai testar na prática isso. No teste unitário, a gente também poderia fazer isso, esses testes de exception, onde a gente está malcando ali os retornos, a gente está malcando ali o retorno do upload de arquivos, simplesmente retornando Spring, naquele próprio mock, eu poderia retornar uma exception, e eu conseguiria, por exemplo, validar que lá no nosso Use Case não tem nenhum try-catch, porque se tinha um try-catch ali, ele não sobe esse exception pra cima, ou seja, pra camada de domínio, então eu conseguiria ter esse nível de comportamento a mais no próprio teste unitário. Mas, é só importante saber que tem esse nível de teste que a gente pode fazer. Eu considero nesse caso aqui o teste de integração super, super importante, pra gente validar que realmente o rollback está funcionando, não tem registro dos orphans no banco, e é isso que a gente vai fazer agora.

**[01:40]** Vamos abrir o nosso teste aqui, vamos dentro de testes, o teste feature, dentro de Core Use, Use Case, nós temos aqui o nosso vídeo, eu vou abrir aqui o nosso base, e o que eu vou fazer agora é a criação do nosso SUT, porque, se a gente olhar aqui, o nosso Use Case, a criação dele, está dentro do nosso próprio método create, inclusive eu vou deixar o nome aqui mais clarente, mas, por exemplo, test-action, porque esse mesmo teste que a gente estava utilizando tanto pra fazer essa criação, quanto o update, a gente centralizou nele. Mas o grande ponto aqui, o code smell desse particle aqui, é que a gente está criando esse objeto diretamente dentro desse método, ou seja, foi exclusivo pra ele. O que eu vou fazer? Vou dar um ctrl-x nisso daqui, sem dó, vou vir aqui abaixo, pra respeitar também o clean code, isso aqui é chamado dos métodos que eu vou chamar dentro desse abaixo, vou deixar ele abaixo, vai ter inclusive esse provider, faz mais sentido ainda.

**[02:41]** Vou deixar ele como protegido, de forma que quem der essa classe consiga ter acesso ao nosso makeSUT, não vou declarar nenhum tipo de retorno, e aqui simplesmente eu retorno a criação do nosso objeto. Pronto. A partir de agora eu consigo utilizar isso daqui em outras classes também, sem ter que ficar duplicando esse código, ou seja, a gente deixa com que nossa dinâmica seja muito melhor. Então nós já temos nosso makeSUT, e aqui em cima, ao invés de chamar de useCase, eu vou chamar de SUT, pra gente ter essas dinâmicas diferentes, eu passo um this makeSUT. Pronto. E agora aqui, onde eu estiver utilizando o useCase, eu chamo de SUT e pronto.

**[03:33]** Vou rodar todos os testes, CTRL ALT L pra rodar todos os testes, no caso se você tiver no makeCMD alguma coisa, dependendo da talha que você colocou, vamos rodar todos os testes e ver se alguma coisa falha. Pronto. Então o nosso processo de criação do nosso SUT está pronto, e a partir de agora eu consigo utilizar isso nas classes também, que é a ordem do nosso base-teste. Então com isso agora a gente consegue fazer a nossa dinâmica de testar SCeptions também. Então é isso aí, e bora pra nossa próxima aula.

---

← [Boas-vindas ao módulo de testes de exceptions](../m32-testar-excecoes-de-eventos/f338-m32-a01-boas-vindas-ao-modulo-de-testes-de-exceptions.md) · [Testar exception de transactions](../m32-testar-excecoes-de-eventos/f338-m32-a03-testar-exception-de-transactions.md) →
