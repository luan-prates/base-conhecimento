---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "SOLID na prática - Princípios e aplicações em design de software"
modulo: "SRP"
aula: 11
titulo: "Refatorando validação de estoque"
duracao: "11:00"
status: transcrita
conteudo_id: 15422
video_id: "01c27155-2d25-40c0-9aa2-1726a790e188"
temas: []
---

# Refatorando validação de estoque

[Full Cycle 4.0](../../00-full-cycle-4.md) › [SOLID na prática - Princípios e aplicações em design de software](../f413-solid-na-pratica-principios-e-aplicacoes-em.md) › [SRP](f413-m03-srp.md)

← [Checkout Service componentizado](../m03-srp/f413-m03-a10-checkout-service-componentizado.md) · [Isolando produtos](../m03-srp/f413-m03-a12-isolando-produtos.md) →

## Transcrição

**[00:00]** Bom, pessoal, no nosso vídeo anterior, eu trouxe aqui essa classe, de forma geral, bem decente. É uma classe que, dependendo da situação, passaria fácil num projeto mais simples, obviamente. A gente está tirando, colocando, tentando delimitar um contexto bem claro aqui. Mas, se você olhar, a gente meio que juntou tudo o que a gente aprendeu até agora. Agora, quais pontos que nós poderíamos melhorar e evitar tipos de problemas claros que a gente teria aqui com o Single Responsibility? Legal? Então, vamos lá. Primeira coisa que nós poderíamos fazer aqui. Se você perceber, ele está verificando o nosso estoque aqui. Então, ele pega os itens que a gente tem, verifica que se tem estoque aqui. Então, ele pega os itens que a gente tem, verifica que se tem estoque e faz a validação retornando uma exceção.

**[00:51]** O primeiro ponto aqui que eu queria trazer com vocês é o seguinte, apesar de a gente estar pegando e consultando o nosso estoque, a regra de validação do estoque está aqui dentro ainda. Eu estou sim utilizando um componente externo, mas eu estou usando um componente externo pela metade. Se em algum momento eu precisar de uma regra onde eu posso ainda estar fora de estoque, mas eu quero continuar a venda para determinado produto, novamente eu estou quebrando a responsabilidade, porque áreas diferentes, componentes diferentes vão ter que ser mudados para um tipo de validação. Como que a gente poderia melhorar esse tipo de coisa?

**[01:39]** Nós poderíamos, por exemplo, aqui no nosso check stock, eu poderia mudar um pouco esse camarada. Como que eu poderia fazer isso? Então, vamos dar uma melhoradinha nesse nosso checkout. Eu vou criar aqui para a gente uma interface, simples chamada de out of stock items, onde eu vou passar o product ID, e eu vou colocar aqui requested, requested quantity, vou colocar a variable, ah, legal, a variable quantity, e maravilha, eu tenho esse nosso cara aqui. Agora, no meu stock service, eu vou mudar esse stock service, eu vou chamar ele de StockValidator.

**[02:26]** Legal? Então eu vou colocar aqui, ó, StockValidator, Stock, tá? StockValidator, e nesse meu StockValidator eu vou colocar um construtor, bem claro aqui pra mim, nesse construtor eu tenho que receber o meu StockService, que vai ser, deixa eu até fazer o seguinte aqui, que vai ficar melhor, quer ver, ó. Deixa eu deixar o meu StockService e agora eu vou colocar aqui o meu StockValidator, vai ficar melhor. Export, Class, StockValidator e esse meu StockValidator ele vai receber aqui pra mim um stock service bonitão aqui pra mim. Nesse meu stock validator, o que que eu vou fazer? Eu vou criar um validate stock aqui pra mim, e nesse meu validate stock, eu vou receber o quê? Os meus itens, que eu tenho o product id, que é itens, que eu tenho o product id que é uma string e eu tenho a minha quantidade que é um número aqui pra mim e agora eu vou retornar aqui uma promise e essa minha promise eu vou simplesmente colocar aqui void ela não vai retornar nada aqui pra mim maravilha?

**[03:46]** então, deixa eu ver é isso aí, agora que eu tenho esse camarada, o que que eu vou fazer? eu vou colocar out of stock items out of stock items é igual a await diz ponto stock service ponto check stock. Então, esse validator, ele vai fazer o quê? Ele vai validar se aquele stock, ele vai poder passar pra frente ou não. E agora, essa verificação que a gente está colocando, if out of stock, etc, etc, nós vamos colocar essa responsabilidade aqui dentro. Tá? Então, uma coisa é o meu serviço de estoque, outra coisa é validar o quanto esse serviço ele vai estar disponível, porque eu posso ter diversos validadores em diversos contextos aí também, né?

**[04:44]** Então, o que eu posso fazer? Eu posso fazer if out of stock items é igual a out of stock items ponto map, item aqui, e agora eu vou colocar item.productId. É isso aí, né? item.productId.join. Estou fazendo exatamente o que a gente tinha feito lá no nosso outro cara, né? Então, tenho esse nosso amigo aqui. Então, eu tenho o map, e aí eu vou precisar ter esse cara.

**[05:37]** Caso a gente tenha isso, eu vou dar um throw new error, e eu vou colocar aqui o produto fora de estoque, e a gente mata esse cara aqui, deixa eu identar aqui pra mim, porque eu tenho que fazer a consulta maior que zero, né então vamos lá, na realidade eu vou fazer o seguinte vai ficar melhor, count of stock check os items, e agora eu vou fazer if out of stock ponto lente eu quero copiar exatamente, eu quero usar na realidade o mesmo algoritmo que a gente está utilizando aqui para fazer essa validação. No final das contas, é essa a minha ideia aqui. Legal? Então, é basicamente essa ideia que eu estou querendo trazer. Então, perceba que ele está aqui no final das contas retornando uma exceção dentro do meu próprio estoque validator.

**[06:28]** Beleza? Então, agora a responsabilidade de validar, né, esse meu, a minha, o quanto de estoque eu tenho e se eu posso seguir ou não, está no meu estoque validator. Então, eu criei mais um, eu criei mais um a... eu criei mais uma opção pra gente ter, pra gente trabalhar aqui pra mim. Então, essa que é a principal ideia aqui. Deixa eu só entender porque que ele tá dando o erro aqui, eu devo tá esquecendo de fechar algum parênteses. Maravilha, então eu tenho meu Stock Service e eu tenho esse cara aqui também, beleza? Agora, uma coisa interessante aqui, né, e eu estou deixando essa interface, pessoal, só para a gente conseguir lembrar da nossa assinatura, não estou colocando ela aqui explicitamente, mas somente para a gente conseguir lembrar dessa assinatura o que um estoque nesse momento acaba representando aqui para a gente.

**[07:32]** O que eu posso também fazer é que aqui nessa minha classe de checkStock, onde eu retorno uma string nessa promise, eu posso colocar a minha interface out out of stock item, aqui pra mim e agora, na hora que eu vou retornar, eu faço ele retornar exatamente no formato que eu queria, né que eu tenho o constante de item pro itens, e agora eu vou verificar a disponibilidade e agora eu tenho que adicionar, né, eu vou dar um push dentro do formato que essa interface está exigindo, que é o product ID, request quantity e available quantity aqui para mim.

**[08:17]** Então, nesse caso, eu tenho o product ID, que é product ID, requested quantity, item.quantity e availability, se eued Quantity, Item.Quantity e a Viability, se eu tenho esse cara disponível. E depois disso, e aqui eu fecho esse cara. Eu odeio mexer em código assim, porque ele começa a mudar. Espera um pouquinho, vamos lá. Aparentemente está certo. Ah, obviamente, né? Aqui tem que ser um out of stock item aqui para mim. Então, agora eu consegui padronizar a minha saída, eu tenho o meu check stock e agora eu tenho o meu stock validator. Então, feito isso, o que eu vou fazer? Eu vou voltar agora no meu checkout service e vou mudar.

**[09:04]** Então, basicamente, o que eu quero fazer agora é, eu vou tirar essa responsabilidade e agora eu vou colocar await de Service Stock Validate Stock. Eu tenho que importar esse cara aqui. Ele não está conseguindo importar, então vamos colocar aqui o meu validate stock que é stock service stock validator aqui para mim e esse meu stock validator eu poderia colocar aqui no meu, está no mesmo arquivo do meu stock service mas no final das contas seria até interessante depois a gente separar, né? Mas, beleza, então StockService e aqui eu vou precisar ter o meu StockValidator também, né? Então eu vou precisar colocar aqui, Private StockValidator que eu vou passar aqui pra mim.

**[10:06]** E se você perceber agora, eu não preciso do StockService mais, né? Eu não preciso do StockService porque o meu StockValidator ele tá resolvendo esse meu problema aqui pra mim. Então, agora eu já recebo a minha exception caso alguma coisa aconteça. E depende muito, somente para você saber, depende muito dos padrões que eu estou utilizando. A gente tem o notification pattern, por exemplo, que ele acumula todos os erros. Eu estou partindo aqui de um racional bem simples. Agora não interessa qual é o meu validador de estoque. Lembrando sempre, pessoal, que aqui deveriam ser interfaces. A gente vai chegar nesse ponto aí durante o curso, legal? No próximo vídeo, somente pra isso não ficar muito longo, nós vamos fazer uma verificação sobre esse buscar os itens, os produtos e tudo mais.

**[10:58]** Então, vamos nessa.

---

← [Checkout Service componentizado](../m03-srp/f413-m03-a10-checkout-service-componentizado.md) · [Isolando produtos](../m03-srp/f413-m03-a12-isolando-produtos.md) →
