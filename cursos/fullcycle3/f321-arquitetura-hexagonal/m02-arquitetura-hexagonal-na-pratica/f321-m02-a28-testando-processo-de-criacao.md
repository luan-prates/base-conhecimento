---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura hexagonal"
modulo: "Arquitetura Hexagonal na Prática"
aula: 28
titulo: "Testando processo de criação"
duracao: "05:00"
status: transcrita
conteudo_id: 7021
video_id: "1d977111-521d-42d1-a33d-5109e1390779"
temas: []
---

# Testando processo de criação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura hexagonal](../f321-arquitetura-hexagonal.md) › [Arquitetura Hexagonal na Prática](f321-m02-arquitetura-hexagonal-na-pratica.md)

← [Criando Handler Create](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a27-criando-handler-create.md) · [Enable e Disable Handlers e considerações finais](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a29-enable-e-disable-handlers-e-consideracoes-finais.md) →

## Transcrição

**[00:00]** Bom pessoal, chegou a hora da verdade aqui pra gente, por quê? Porque agora nós vamos realizar as nossas operações aqui pra gente poder criar o nosso novo produto, mas a gente vai fazer isso utilizando o Postman mesmo pra facilitar um pouco a nossa vida, pra gente não ter que ficar sofridamente digitando isso aí no console, beleza? Então, vamos fazer isso. Somente pra você saber, eu reiniciei e subi o nosso servidor web novamente pra pegar essas alterações que a gente fez e agora eu inclusive deixei um Postman bonitinho aqui prontinho pra gente trabalhar, tá? Então primeira coisa pra você entender, tô colocando aqui localhost 2.9 mil, barra product aqui pra gente e agora aqui eu vou colocar um nome, então eu vou colocar testando o método do Postman, tá?

**[00:58]** E eu vou colocar um valor aqui, sei lá, 25.99. Uma outra coisa importante que eu quero que você veja é o seguinte, se você olhar aqui, tá? O web server has been started, ou seja, não tem nenhuma operação que rodou até agora, porque lembra, a gente tem log de tudo por causa do Negroni, da forma como a gente está encapsulando. Então, o que eu vou fazer agora? Eu vou dar um send aqui, perceba que a gente está utilizando o método post, então vamos lá, vou dar um send e aparentemente não deu erro, deixa eu trazer essa paradinha aqui pra cima, como que eu consigo trazer esse cara aqui pra cima, hein? Aqui ó, e a resposta desse cara aqui no final das contas foi ó, ele trouxe aqui pra gente o ID do novo produto criado, o nome testando do Postman, o price 25.99 e o status aqui pra gente tá disabled.

**[02:00]** Então o interface aqui funcionou. Então olha só o que eu vou fazer agora aqui, eu vou voltar aqui e se você olhar, aparece aqui Negroni, a data, código 200, o tempo que ele demorou para executar, aqui 9 mil e post barra product aqui pra gente. Então isso aqui é algo que rodou. Agora uma coisa que é interessante, eu vou tentar quebrar um pouco esse padrão aqui de como que a gente está trabalhando pra ver o que acontece. Eu vou passar um price com uma fonte aqui, será que ele vai dar algum erro aqui pra gente? Vamos ver, vou dar um send aqui pra gente e olha o erro que deu aqui, o Jason que anota um Marshall String into Go struct field product.price of type float 64.

**[02:51]** Então eu estou pegando o padrão aqui de conversão, ele não é um erro de negócio no final das contas porque ele já foi barrado antes mesmo de chegar no nosso service, ele já foi barrado lá de cara nessa outra parte. Eu vou tentar agora colocar um price um pouquinho diferente, eu vou colocar um price menos 100 aqui pra gente. Então vamos botar esse cara aqui pra rodar, vou dar um send e olha só, olha só que legal, the price must be greater or equal zero, por quê? Isso aqui é um erro de negócio, isso aqui caiu no nosso domínio, foi validado pelo nosso domínio e foi subindo esse erro até a gente conseguir retornar para o usuário final na nossa mensagem.

**[03:38]** Então olha como isso galera é realmente importante. Vamos ver os nossos logs agora aqui, o primeiro tinha dado certo, foi 200, e os outros erros aqui ele deu o erro 500 aqui, que é o que a gente queria ver realmente, que é o internal server error, porque deu ruim, a gente mandou a informação da forma como ele estava querendo, legal? Então pessoal, essas aí são somente mais algumas formas de como que você consegue realmente trabalhar com esses camaradas, utilizando um web server totalmente desacoplado e você viu que na primeira solicitação, onde ele nem conseguiu fazer a conversão no formato correto, ele já mandou.

**[04:25]** Obviamente que a gente poderia tratar melhor o erro, deixar uma forma mais bem feita, mais bem lida, mas o erro em relação a parte do negócio de cara, ele foi ali ponto. Passamos negativo, não pode negativo, e isso aí veio lá do coração da nossa aplicação. Show de bola? No nosso próximo vídeo, a gente vai continuar nessa saga para que nós possamos fazer o nosso processo de update, ou seja, a gente vai poder fazer um enable e disable, ou qualquer coisa desse tipo aí. Então bora lá!

---

← [Criando Handler Create](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a27-criando-handler-create.md) · [Enable e Disable Handlers e considerações finais](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a29-enable-e-disable-handlers-e-consideracoes-finais.md) →
