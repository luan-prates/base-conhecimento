---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "SOLID na prática - Princípios e aplicações em design de software"
modulo: "OCP"
aula: 2
titulo: "Trabalhando com Strategy pattern"
duracao: "03:57"
status: transcrita
conteudo_id: 15427
video_id: "fd74b0d8-64c7-41d9-a397-7eb175e88be8"
temas: []
---

# Trabalhando com Strategy pattern

[Full Cycle 4.0](../../00-full-cycle-4.md) › [SOLID na prática - Princípios e aplicações em design de software](../f413-solid-na-pratica-principios-e-aplicacoes-em.md) › [OCP](f413-m04-ocp.md)

← [Entendendo o OCP](../m04-ocp/f413-m04-a01-entendendo-o-ocp.md) · [Repositorio de Strategies](../m04-ocp/f413-m04-a03-repositorio-de-strategies.md) →

## Transcrição

**[00:00]** Bom, pessoal, para a gente poder seguir, inclusive até ver algumas boas práticas para a gente conseguir desenvolver e facilitar um pouco a nossa vida, a gente vai ter aqui um exemplo similar ao exemplo passado, mas você vai perceber que a gente vai resolver isso de uma forma um pouquinho diferente. E, na realidade, acaba tendo o resultado final o mesmo. Então aqui a gente tem novamente uma classe muito clara violando o princípio de aberto e fechado. Para eu calcular o desconto, eu tenho que passar o tipo do usuário e ele retorna o valor. Então eu estou dizendo, se o usuário for premium, retorna 20, se ele for regular, é 10, se ele não for nada, aqui no meu caso, o que vai acontecer? Ele vai retornar zero aqui pra mim. Novamente, tá claro, cada vez que eu for adicionar um tipo diferente de usuário, o que vai acontecer? Eu vou ter que mudar essa classe aqui. Agora, se a gente perceber, a gente consegue incluir alguns padrões de projeto pra nos ajudar com essa modularização, como um padrão que normalmente a gente tá acostumado, que ele é chamado de strategy, tá? Então, como é que isso funciona no final das contas? A ideia aqui é você ter, no final das contas, estratégias de desconto, que é muito parecido com o que a gente fez do report, que não deixa de ser uma estratégia, inclusive.

**[01:25]** Só tô querendo pontuar aqui. Então, no final das contas, como é que é uma estratégia de desconto? Ou seja, todo o meu tipo de desconto vai ter que ter um método em comum, que é calcular e retornar um valor. E aqui, nesse caso, eu vou, então, criar diversas estratégias. Então, quando o usuário for premium, eu vou implementar a discount strategy e vou retornar 20. Quando o usuário for regular, vou implementar uma estratégia onde ele é regular, com o valor de regular. Quando não tem desconto, eu vou colocar uma estratégia onde o valor é em branco. E agora, no final das contas, o que que eu vou fazer? Eu tenho um discount calculator, onde eu tenho meu calculate discount, onde eu vou passar a minha estratégia de desconto.

**[02:16]** E uma vez que eu vou passar a minha estratégia de desconto, o que que vai acontecer? Eu retorno a minha estratégia com o meu calculate e eu vou ter o final aqui para mim. Então, novamente, é tudo muito parecido, que é o que a gente fez no exemplo anterior, mas aqui deixando mais explícito um padrão sendo utilizado. Então, eu posso criar um discount calculator e agora eu posso simplesmente colocar que o meu... Aqui, olha. Eu posso colocar discount calculator, calculate discount, e aqui eu passo o meu tipo de desconto que eu vou trabalhar aqui. Ele só está colocando vermelhinho aqui porque ele está achando essa classe aqui para a gente, mas é basicamente nessa pegada aqui. Então, esse meu calculator, no final das contas, ele tem um método específico somente pra receber estratégias de desconto, e baseado nessa estratégia, é o que vai acontecer pro desconto ser calculado.

**[03:19]** Então, assim, é um padrão muito claro e que, normalmente, a gente acaba utilizando para manter a integridade do nosso princípio Open-Closed Principle. Toda vez que eu precisar agora criar um tipo de usuário diferente, para desconto diferente, o que vai acontecer? Eu vou criar novas estratégias e em tempo de execução, eu simplesmente vou adicionar e aí eu não tenho mais nenhum tipo de problema, está fechado para modificação e aberto para extensão simples assim está aqui, claro, para você conseguir olhar

---

← [Entendendo o OCP](../m04-ocp/f413-m04-a01-entendendo-o-ocp.md) · [Repositorio de Strategies](../m04-ocp/f413-m04-a03-repositorio-de-strategies.md) →
