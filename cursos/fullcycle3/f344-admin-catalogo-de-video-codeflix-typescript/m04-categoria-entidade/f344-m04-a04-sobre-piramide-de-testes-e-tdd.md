---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Entidade"
aula: 4
titulo: "Sobre pirâmide de testes e tdd"
duracao: "06:49"
status: transcrita
conteudo_id: 11478
video_id: "5eac2f51-3c1a-4341-b59f-9846effc3a33"
temas: []
---

# Sobre pirâmide de testes e tdd

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Entidade](f344-m04-categoria-entidade.md)

← [Criando as operações da Categoria](../m04-categoria-entidade/f344-m04-a03-criando-as-operacoes-da-categoria.md) · [Primeiros testes de Categoria](../m04-categoria-entidade/f344-m04-a05-primeiros-testes-de-categoria.md) →

## Transcrição

**[00:00]** Salve, Daz, beleza? Continuamos a saga aqui no nosso Admin do catálogo. Vamos agora falar sobre testes. Nós já criamos a entidade categoria e agora nós vamos sempre trabalhar ali com os testes para poder, aprendendo a testar a aplicação também, e garantindo que tudo está funcionando. Então, nós vamos trabalhar aqui com o conceito de pirâmide de testes, o tão famoso conceito de pirâmide, de pirâmide para que a gente tenha os mínimos testes necessários para garantir a qualidade desse microserviço que nós estamos criando. Então, vamos dar uma olhada aqui no site do Martin Fowler. Eu recomendo que você leia esse artigo aqui sobre a pirâmide de testes.

**[00:46]** E nós vamos ter aqui uma imagenzinha, que é essa, e na verdade acho que tem uma outra aqui também para baixo. Ou será que mudou? Tem uma colorida também, que eu não sei se está exatamente aqui nesse artigo. Acho que não está. Mas vamos dar uma olhadinha nessa imagem aqui. Nós vamos dividir os testes da nossa aplicação entre três níveis na pirâmide. Testes de unidade, que é o unit test, service test, que são os testes de integração, e a UI test, que no caso da nossa API, a gente não tem UI ali. A UI é o próprio REST. Então, entraria aqui nesses testes o que está mais próximo do usuário.

**[01:35]** Veja que na pirâmide, nós temos muito mais testes de unidade do que de serviço, do que de integração, e também dos testes end-to-end. É bom mencionar que a gente vai chamar esses carinhas aqui de end-to-end, que é o teste de ponta a ponta, que testa toda a manipulação do usuário no sistema. É porque testes de unidade vão desconsiderar agentes externos, não vão trabalhar com banco de dados, então, eles são muito rápidos e são muito mais isolados. Eles testam somente aquela unidade, normalmente, aquela função ou aquela classe que você está fazendo. Então, eles são muito bons para poder garantir aquele comportamento primordial. Então, eu posso ter uma infinidade de testes de unidade que isso não tem consequência para o custo também de execução desse teste.

**[02:26]** Ele não é somente rápido, mas o custo dele é barato, porque ele roda rapidinho. Então, eu tenho que lembrar que tem o custo de tempo e tem o custo de dinheiro, porque isso vai ser rodado na sua máquina e tempo é dinheiro, e também no processo de CI lá, que quanto mais tempo gastar os testes, mais você está demorando para colocar o software em produção. Quanto mais a gente avança nessa pirâmide, menos isolado e mais integrado vão se tornando os testes e mais lento eles vão se tornando. Testes de integração vão associar várias partes do software. A gente vai tender a trabalhar com banco de dados, com outras coisas externas. Então, obviamente, vai demorar um pouco mais para você poder rodar esses testes, porque você vai ter que levantar, às vezes, um pedaço da sua aplicação, do seu framework, envolver banco de dados.

**[03:19]** São muitos testes e isso aí acaba gastando um tempo. Então, você está sendo mais integrado e gastando bem mais tempo que os de unidade. Já no caso do end-to-end, você está testando de ponta a ponta, pode ser até um teste de você está fazendo uma manipulação na tela com o usuário colocando os campos, clica no botão, aí vai para toda a parte lá interna da sua aplicação, com o controller, banco de dados, etc. Você está testando de ponta a ponta. Então, aqui a gente acaba testando quase o software inteiro e isso aqui é muito lento. Então, quanto mais a gente aumenta, quanto mais a gente vai em cima da pirâmide, mais lento vai ficando. Veja que aqui eu tenho menos testes. Então, é importante que a gente saiba balancear muito bem os testes de unidade, integração e o end-to-end, porque aqui no end-to-end, não que a gente tenha que ter poucos testes, mas a gente tem que saber rodá-los de forma eficiente, rodar de forma rápida também, usando certos recursos, e a gente vai dar uma olhada nisso aqui também, nesse módulo.

**[04:26]** Eu preciso saber o que testar também. Aí tem algumas dicas que nós vamos ver lá para frente, mas basicamente quando você tem uma API, você vai testar ali as entradas dos dados via HTTP e a saída, mas a gente tem que saber exatamente uma variação legal para poder garantir que aquilo ali está minimamente funcionando. Mas aqui a gente tem um custo bem maior. Tem que tomar muito cuidado com o que você está fazendo aqui, porque senão você vai agregando esses testes e o seu processo de CI, depois está demorando uma hora, 30 minutos, porque você tem aqui um monte de coisas não otimizadas. Maravilha, pessoal.

**[05:12]** Agora eu quero falar também aqui sobre Test Driven Development, que é uma abordagem que a gente vai utilizar aqui, mas não da forma religiosa, que é você começando pelo teste para depois ir criando ali a funcionalidade, a feature que você precisa. Eu não quero trabalhar dessa forma, justamente porque eu acredito que ir direto ao código é mais fácil. O TDD também não é só você trabalhar primeiro com o teste. Inclusive tem tudo o que você precisa saber no livro do Kent Beck, esse livro aqui já tem muitos anos, já tem décadas que ele já está aí no mercado. Inclusive ele é até carinho aqui na Amazon. Mas dos pontos do TDD, eu não quero ficar criando esse teste primeiro, eu quero testar depois.

**[06:03]** A gente vai aprendendo a testar e depois eu já vou trazendo também os testes e discutindo com vocês, mas a gente vai ter grande parte da nossa aplicação testada. Mas vem o conselho de trabalhar sempre com testes, se puder utilizar algumas abordagens do TDD também, eu acho muito legal. A questão é que a gente chega nesse nível agora, você quer expandir a sua carreira, você quer ser um profissional melhor, não tem para onde correr, você tem que trabalhar com testes. E não necessariamente você trabalha com testes que você está utilizando TDD, mas fica aqui também uma recomendação de leitura adicional. Show de bola, pessoal. Então vamos seguir na nossa saga, é isso aí e até a próxima.

---

← [Criando as operações da Categoria](../m04-categoria-entidade/f344-m04-a03-criando-as-operacoes-da-categoria.md) · [Primeiros testes de Categoria](../m04-categoria-entidade/f344-m04-a05-primeiros-testes-de-categoria.md) →
