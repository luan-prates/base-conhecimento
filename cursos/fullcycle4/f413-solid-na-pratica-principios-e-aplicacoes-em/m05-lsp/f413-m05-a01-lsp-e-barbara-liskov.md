---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "SOLID na prática - Princípios e aplicações em design de software"
modulo: "LSP"
aula: 1
titulo: "LSP e Barbara Liskov"
duracao: "06:15"
status: transcrita
conteudo_id: 15430
video_id: "83cea25d-714f-4076-9d5f-0f6992265e06"
temas: []
---

# LSP e Barbara Liskov

[Full Cycle 4.0](../../00-full-cycle-4.md) › [SOLID na prática - Princípios e aplicações em design de software](../f413-solid-na-pratica-principios-e-aplicacoes-em.md) › [LSP](f413-m05-lsp.md)

← [OCP com Strategy e Factory Method](../m04-ocp/f413-m04-a04-ocp-com-strategy-e-factory-method.md) · [Exemplo clássico](../m05-lsp/f413-m05-a02-exemplo-classico.md) →

## Transcrição

**[00:00]** Bom pessoal, agora a gente vai avançar para mais uma letrinha aí do Solid, né? A gente vai falar sobre o L, que é o famoso Liskov Substitution Principle. O que poucas pessoas sabem é que esse princípio, novamente, ele não foi criado pelo Uncle Bob, mas sim pela Bárbara Liskov. Ela é uma cientista da computação e em torno de 1987 ela foi fazer um trabalho, dar palestras, e ela trouxe muito essa ideia de tipos, subtipos, abstrações aí nas linguagens orientadas aos objetos. Então, foi a partir dali, desse estudo, que esse princípio, vamos dizer assim, ele foi criado pela Bárbara Lyskov. Algumas observações importantes em relação a ela, ele foi criado pela Barbara Lyskov.

**[00:46]** Algumas observações importantes em relação a ela, ela foi a primeira mulher a receber um doutorado na área de computação, ela também foi a segunda mulher a receber o Premium Turing em 2008, que é o maior prêmio que você pode ter na área de ciência da computação. E atualmente ela dá aula no MIT, Massachusetts Institute of Technology, na área de engenharia, na escola de engenharia do MIT. Então, assim, são pontos importantes pra você saber de onde cada letrinha acaba vindo e o Liskov Substitution Principal é uma homenagem aí à Bárbara Liskov. Legal? Então ela teve, assim, um impacto muito forte na realidade de como as linguagens de programação, né, elas foram criadas e estruturadas.

**[01:35]** Então tá aí a Bárbara Liskov aí pra você saber, beleza? Agora, falando especificamente sobre o princípio do Liskov Substitution Principle, o LSP, ele tem algumas definições e alguns conceitos básicos que eu quero trazer aqui para você, e é um ponto muito importante você prestar bem atenção nessa parte e nessas aulas, nessa letrinha, porque tem muita gente que não consegue ainda compreender. À primeira vista, parece ser um princípio bem simples, mas na realidade ele acaba sendo bem complexo quando você consegue entrar nas nuances, tá? Então, qual que é a definição? Esse princípio, ele estabelece que os objetos de uma classe base, né?

**[02:23]** Ou uma classe pai, eles podem ser substituíveis por um objeto, né, pra uma classe filha, né, uma classe que herda dessa classe pai. Mas aí que tá o grande ponto. Sem alterar o comportamento do programa. Então, qual que é o conceito? Ele vai garantir que as subclasses, elas consigam manter o mesmo comportamento da classe pai, preservando invariantes, ou seja, a invariança, ela não vai quebrar a forma de como o programa funciona, ou seja, ela vai respeitar absolutamente todos os contratos, os métodos, a forma de como o programa vai conseguir trabalhar.

**[03:09]** E isso é muito importante, por quê? Porque ele vai permitir que a gente consiga trabalhar de forma mais modular, extensível, basicamente sobre os outros princípios que a gente vai falar e os que a gente já colocou como Open Close Principle, por exemplo. Agora, isso aí parece ser algo bem simples de entender, né? Eu tenho uma classe pai e se a minha classe filha estender a do pai e se ela está estendendo ela em tese vai ter o mesmo comportamento, eu não vou ter problema nenhum nessa substituição. Mas na prática não é muito bem o que acontece. Por que que eu estou dizendo? Porque não é porque uma classe filha está estendendo a do pai que ela vai gerar exatamente o mesmo comportamento. E quando eu falo o mesmo comportamento, é fazer com que o programa que está utilizando dessa classe filha funcione de acordo com o esperado.

**[04:07]** Ok? Ou seja, se eu faço a troca dessas duas classes, simplesmente o meu programa, ele tem que rodar liso, sem nenhum problema, sem mudar o comportamento interno do programa, sem gerar uma exceção que o programa, por exemplo, não está esperando, tá? Então, esse aí eu acho que é a maior pegadinha e eu vou trazer diversos exemplos para a gente conseguir perceber esse princípio aí em ação, tá? E eu acho que a forma mais clara de eu trazer isso inicialmente aqui é com um simples exemplo desse princípio sendo não quebrável, né? O princípio funcionando de forma correta. E porque, assim, é a forma mais simples de você entender. Por outro lado, são nas exceções que as coisas vão dar errado.

**[04:56]** Então, vamos lá. Seguinte, aqui está um exemplo de um princípio do LSP funcionando de forma, vamos dizer assim, correta. Então eu tenho uma classe chamada cartão de crédito, onde eu tenho um método que é para processar o pagamento, onde eu passo um valor e ele vai fazer o processamento e vai retornar true. Legal? Agora eu tenho uma classe filha, que é a do Paypal, estendendo a classe de cartão de crédito. Obviamente ela vai ter o mesmo método, que é o process payment, que é a do Paypal, estendendo a classe de cartão de crédito. Obviamente, ela vai ter o mesmo método, que é o Process Payment, que é um método obrigatório nesse caso. E o pagamento, ele conseguiu ser processado, mas via Paypal. Então, isso aqui está seguindo exatamente o princípio de substituição de Liskov.

**[05:45]** O grande ponto é que é exatamente dessa forma que as pessoas, elas entendem quando a gente fala desse princípio e está entendendo corretamente. Agora, o ponto é, quando eu estou violando esse princípio, mesmo eu tendo implementado esses dois métodos, tá? Então, vai ser a partir daí que a gente vai aí no meu VS Code e a gente vai discutir esses pontos, porque tem bastante pegadinha e eu quero que você entenda isso aí de uma vez por todas. Beleza? Então vamos nessa.

---

← [OCP com Strategy e Factory Method](../m04-ocp/f413-m04-a04-ocp-com-strategy-e-factory-method.md) · [Exemplo clássico](../m05-lsp/f413-m05-a02-exemplo-classico.md) →
