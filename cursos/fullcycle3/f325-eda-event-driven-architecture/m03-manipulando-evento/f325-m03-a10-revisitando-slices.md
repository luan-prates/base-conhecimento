---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Manipulando evento"
aula: 10
titulo: "Revisitando slices"
duracao: "07:19"
status: transcrita
conteudo_id: 10348
video_id: "36ff386c-fe50-4649-813d-1997364edfa7"
temas: []
---

# Revisitando slices

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Manipulando evento](f325-m03-manipulando-evento.md)

← [Implementando método Dispatch](../m03-manipulando-evento/f325-m03-a09-implementando-metodo-dispatch.md) · [Removendo handlers](../m03-manipulando-evento/f325-m03-a11-removendo-handlers.md) →

## Transcrição

**[00:00]** Bom pessoal, nesse vídeo, o que a gente vai fazer? A gente vai remover um evento do nosso Event Dispatcher, como que a gente consegue fazer isso no final das contas? Eu deixei criadinho aqui pra gente, só pra gente entender e revisitar as nossas ideias dos Slices, e isso aí vai gerar uma clareza um pouco maior pra você, beleza? Então vamos lá pessoal, eu criei uma pastinha, logo em seguida eu vou deletá-la, tá? Mas eu vou acessar aqui, teste, adentro de PKG, teste, aqui pra gente, legal, e a gente tem esse main.go, que é esse camarada aqui.

**[00:51]** Bom, o que eu vou fazer agora aqui pessoal? Eu vou deixar criado esse Slice aqui pra gente, e vou imprimir o Slice inteiro aqui, legal? Então eu vou rodar, go run main.go, e você vai ver aqui que vai mostrar todos os nossos registros aqui, teste, teste 2, 3 e 4. Agora o que eu quero fazer, eu quero mostrar um comportamento aqui pra vocês que é interessante quando a gente tá falando em Slices, tá? O que isso significa? Significa o seguinte, olha só que interessante, eu vou criar um evento 1 aqui pra gente, tá? E eu vou falar que esse evento 1, ele, eu não preciso nem colocar evento 1, né?

**[01:38]** Eu vou colocar evento mesmo, e eu vou falar que esse evento, olha só, eu vou colocar ele assim ó, 2.2, o que que isso significa aqui pra gente, tá? Evento é igual a evento 2.2, presta atenção o que que eu vou, quando eu for imprimir aqui, o que que você vai ver? Você vai ver teste e teste 2, por quê? Então ele vai fazer o seguinte, olha, quando você tem o 2 pontos aqui, na frente do número, ele vai contar o primeiro registro, o segundo registro e vai mostrar daqui pra cá, legal? Agora se eu chegar agora aqui e colocar 2, 2 pontos aqui pra frente, ele vai contar 1, 2 e vai mostrar o restante aqui pra frente, legal?

**[02:29]** Então isso aqui é super interessante pra você entender, fechadíssimo? Agora olha só que interessante também, tá? Quando eu tenho esse evento aqui, com 2.0 aqui pra gente, o que que significa? Que ele vai contar o nosso primeiro evento, vamos dizer assim, ele não vai achar nada e daqui pra cá a gente não tem nada, então quando a gente salvar e imprimir aqui, olha só, ele tem 0, ele tem 0 itens no nosso Slice, legal? Agora se a gente colocar aqui 1, 2 pontos, o que que ele vai fazer? Ele vai pular o nosso primeiro item e vai imprimir todos o que a gente tem na direita, olha só que interessante, legal?

**[03:24]** Então se eu coloco o 0 aqui pra gente, ele simplesmente vai pular o nosso e vai trazer um array vazio, um Slice vazio. E aqui, legal, se a gente coloca 1 ele vai pular a nossa primeira posição e vai imprimir todos os nossos registros pra cá. Wesley, por que que você está falando isso? E a gente vai utilizar isso pra conseguir remover um item do nosso Slice. Agora uma coisa que é interessante aqui também, é o seguinte, olha só que interessante, se eu chegar agora aqui, vamos apagar esse nosso camarada, e eu vou colocar aqui, evento é igual a append de evento 2.0 pra cá, e evento 1 pra cá, o que que isso significa?

**[04:20]** Isso significa aqui pra gente o seguinte, que ele vai remover, ou seja, ele vai grudar o evento atual dele, que não tem nada, mais os resultados que tem do nosso evento pra frente. Então eu vou colocar aqui, vou imprimir nosso evento, e ele vai pegar teste 2, 3 e 4. Wesley, por que que você está falando isso? Eu estou falando isso porque a gente vai querer remover um evento do nosso Slice, e pra que nós possamos fazer isso, o que que a gente precisa fazer? A gente precisa remover o primeiro item que a gente encontrar do nosso Slice, e a gente tem que grudar todos os eventos encontrados depois desse nosso primeiro item.

**[05:14]** Wesley, o que que são esses três pontinhos? Esses três pontinhos significa que quando eu quero colocar diversos elementos, eu coloco esses três pontinhos. Nesse nosso caso a gente vai trabalhar com esse camarada aqui. Wesley, aonde que eu vejo isso? Se você chegar aqui na descrição da documentação, eu vou até clicar aqui, ele vai abrir, e ele vai falar o seguinte, olha, quando eu vou falar que o append é uma função que já existe no nosso sistema do Go, e a gente pode trabalhar de diversas formas. Uma forma é eu colocar vários Slices no append e vai funcionar, ou seja, eu coloco o elemento 1, 2, 3, 4, 5, e assim vai. A outra opção que eu tenho é colocar diversos Slices aqui pra mim, então eu coloco o primeiro Slice que eu quero repetir, e outro Slice pra ele grudar.

**[06:09]** Então ou eu coloco elementos, ou eu coloco Slices pra eu fazer o meu append. Nesse nosso caso aqui, a gente vai colocar dois Slices, o primeiro, que nesse caso não vai ter nenhum registro dentro dele, vai ser vazio, e o nosso segundo camarada aqui. Então isso aí pra gente é muito, mas muito importante, pra que nós possamos ir pro nosso próximo passo, para que nós resolvamos o problema de remover um item do nosso, como se diz, do nosso event dispatcher, legal? Então se eu passo vários elementos aqui no nosso Slice, no nosso append, eu vou adicionando vários elementos, ou eu posso passar um Slice inteiro que tem diversos elementos aqui pra gente.

**[07:05]** Fechadíssimo, galera? Então vamos pro nosso próximo vídeo, para que nós possamos remover um evento que a gente registrou no nosso event dispatcher. Então vamos nessa, galera!

---

← [Implementando método Dispatch](../m03-manipulando-evento/f325-m03-a09-implementando-metodo-dispatch.md) · [Removendo handlers](../m03-manipulando-evento/f325-m03-a11-removendo-handlers.md) →
