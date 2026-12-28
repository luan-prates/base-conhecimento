---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Testes end to end"
aula: 5
titulo: "Considerações finais"
duracao: "04:33"
status: transcrita
conteudo_id: 15091
video_id: "53e19b38-7962-4c43-aba4-32293441656e"
temas: []
---

# Considerações finais

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Testes end to end](f410-m06-testes-end-to-end.md)

← [Finalizando teste de cancelamento de reserva](../m06-testes-end-to-end/f410-m06-a04-finalizando-teste-de-cancelamento-de-reserva.md) · [Resumo do capítulo](../m06-testes-end-to-end/f410-m06-a06-resumo-do-capitulo.md) →

## Transcrição

**[00:00]** Bom, pessoal, a gente vai chegando agora ao fim desse nosso curso sobre Test Driven Development. Eu acho que a principal reflexão que eu quero trazer aqui é que testar software, de forma geral, é fácil, né? Criar sintaxe, utilizar a sua ferramenta de teste preferida cada linguagem tem a sua elas são muito bem implementadas tem diversos recursos tem code coverage, tem diversos relatórios e isso vale tanto pro Go, pro Java, pro .NET pro TypeScript com Node tem de todos os gostos mas a grande sacada de quando você tá trabalhando com TDD é entender esse fluxo e essa cadência de saber testar as suas aplicações então o que eu tentei trazer aqui ao máximo pra você não foi ficar te ensinando TypeScript te ensinando a mexer com Jest ou qualquer coisa desse tipo perceba que isso é o que menos importa.

**[01:08]** A linguagem de programação é o que menos importa. Eu acho que o que mais importa é a dinâmica com que a gente foi fazendo as coisas. Em momentos, a gente deu o passo bem pequeno e a coisa fica monótona e muito óbvia. Tem casos que a gente passou do ponto e a gente criou mais funcionalidades do que o nosso teste cobria e daí a gente teve que voltar pra trás e a gente pagou o preço disso, ou seja, trouxe mais complexidade com o processo de desenvolvimento e teve momentos que a nossa cadência foi super ok, foi funcionando e a gente vai sentindo. Os pontos que eu quero que você sempre leve em mente é, toda hora que você está criando muitos arquivos sem criar nenhum teste, pense duas vezes se realmente aqueles arquivos, se tudo aquilo que você está criando é necessário apenas para aquele teste passar.

**[02:02]** Em muitos momentos aqui, a gente criou pouquíssimos arquivos para realmente fazer o teste passar, mas teve momentos que foi totalmente necessário a gente, por exemplo, ter que criar um mapper, uma entidade, aí criar o nosso repositório. Ou seja, são três arquivos, você escreve pra caramba e ainda não fez o teste passar. Então, tem aí esses pontos que eles são um pouco tricky e que também dependem muito da linguagem de programação. Se você for trabalhar com o Java da vida, é diferente, o Go é super diferente na hora que você for trabalhar com testes, mas eu digo trabalhar com testes em relação à ferramenta de teste do Go, à ferramenta de teste do Java, JUnit, etc.

**[02:55]** Mas o conceito é exatamente o mesmo. O que eu quis trazer aqui para você é trazer um domínio que, de forma geral, ele é simples de entender, mas tem diversas regras que a gente tem que cobrir até bater de ponta a ponta aqui o nosso software pra você ir pegando esse jeito e sentindo como que é trabalhar aí com o TDD. Eu realmente espero que você tenha curtido esse curso, tá? Eu sei que cursos que focam muito em testes, eles não são tão populares, porque testar é uma coisa mais monótona, né? Eu acho que ninguém sente um prazer gigante em escrever um teste. É um prazer muito maior você criar um sistema de computação visual, fazendo um monte de coisa, do que ficar criando muito teste, tá? Mas teste é o arroz com feijão.

**[03:49]** É o que você precisa saber, é o que você precisa ter. E trabalhar com test-driven development ajuda a você antecipar problemas porque você tá pensando melhor em tudo que você tem que fazer, tá? Então sempre pegue aquela dica que eu falei. Escreva antes o que o seu programa faz. Entenda os testes de caso que você precisa ter. Aí, escreva esses testes e vá fazendo a implementação. Beleza? Espero que você tenha curtido. O repositório, todo esse código-fonte vai ficar disponível aí pra você. Um grande abraço e até o nosso próximo curso aqui com a gente. Um abraço para você.

---

← [Finalizando teste de cancelamento de reserva](../m06-testes-end-to-end/f410-m06-a04-finalizando-teste-de-cancelamento-de-reserva.md) · [Resumo do capítulo](../m06-testes-end-to-end/f410-m06-a06-resumo-do-capitulo.md) →
