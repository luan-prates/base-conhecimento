---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "API - Interface Adapters"
aula: 26
titulo: "Correção testes da data"
duracao: "08:10"
status: transcrita
conteudo_id: 8186
video_id: "2e9fa135-1fd8-4e92-882c-78888b3095e1"
temas: []
---

# Correção testes da data

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [API - Interface Adapters](f336-m06-api-interface-adapters.md)

← [Configurando testes para usarem banco](../m06-api-interface-adapters/f336-m06-a25-configurando-testes-para-usarem-banco.md) · [Correção dos testes de ordenação](../m06-api-interface-adapters/f336-m06-a27-correcao-dos-testes-de-ordenacao.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Sejam muito bem-vindos, muito bem-vindos a mais uma aula. E bom, na última aula a gente configurou ali o nosso banco contenializado para os testes de end-to-end e a gente acabou percebendo isso aqui, né, verificando que após a gente utilizar um banco contenializado, a gente começou a pegar vários errinhos. E esses errinhos, eles vêm do que? Por exemplo, o final aqui dos milissegundos seria 5, 3, 7 e o que veio do banco foi 5, 3, ou seja, o banco está arredondando um pouco ali os milissegundos, né, e aí a gente consegue ver que está dando bastante errinhos aí, isso. Então, é até algo legal para a gente utilizar um banco contenializado, ficar mais próximo de produção e isso aqui vai acontecer em produção e não aconteceria no banco de memória, então por isso que é legal a gente usar, a gente pega esses detalhes, que são diferentes e vão ter detalhes que são diferentes mesmo do banco de memória para o banco mais próximo aí do banco real e aí um banco contenializado e o banco real, eles vão ter o mesmo comportamento, né.

**[00:57]** Se a gente quiser utilizar a mesma versão quadro e tudo certinho ali, ok? Então, vamos resolver com carinha aqui. Aqui está bem tranquilo, né, porque no meu teste até que eu não precisei do milissegundo, se o segundo bateu, para mim já está 100%, já estou verificando se realmente está o segundo certinho ali, né. Aqui talvez até é um cara que eu nem precisaria tanto testar em todos os lugares, né, mas por default a gente está colocando sempre e testando todas as propriedades ali da categoria que volta, né. Então, a gente vai manter ele aí, beleza? E vamos lá, vamos pegar um carinha aqui de exemplo, por exemplo, esse GetCategory aqui está dando erro, né. O cara que está dando erro é esse cara aqui, né, o nosso createdAt, ok? A gente vai criar um carinha aqui, então, nos nossos testes, né, testes end-to-end, e a gente vai criar um carinha que a gente vai chamar de extensions aqui na raiz.

**[01:46]** Vamos lá, add, extensions, aqui eu vou criar um DateTime, ok, e aqui a gente vai criar um DateTimeExtensions, né. DateTimeExtensions, ok, e aqui vai ter uma, pode ser internal mesmo, class DateTimeExtensions, na verdade, pode ser internal sim, a gente não vai usar fora ainda, então, tranquilo. Esse cara vai ser estático, né, porque vai ser a classe que a gente vai colocar os extensions methods, e aqui a gente vai ter um public estéric, faz isso, um public estéric DateTime, vai retornar um DateTime mesmo, vamos só dar o using aqui no, ah, ele não vai aceitar, porque é o mesmo nome da nossa namespace, né, mas vamos ver.

**[02:45]** Então, aqui eu vou chamar de TrimMilliseconds, ok, para dar um trim, né, para zerar os milissegundos. Vamos ver se agora ele já consegue notificar. Não, ele ainda está achando aqui que eu estou usando esse cara, mas ok. Ah, é, eu acho que ele até já entendeu o que eu quero fazer, deixa eu ver aqui se o pop-up vai acertar. Vamos ver, tem aqui um novo DateTime, ano, mês, dia, hora, minuto, segundo e ok. Bom, vamos só, ok, aqui então eu vou ter que criar um carinha mesmo aqui, né.

**[03:33]** Vamos lá então dar um using, using, aí vai ser, eu vou colocar um, na verdade eu nem preciso criar esse carinha, né, criar um alias aqui só para uma namespace, porque na verdade aqui é o System, então System.DateTime, ok, não preciso nem criar um carinha mais. E aqui também System.DateTime, e esse Trim aqui na verdade ele vai receber, né, um método de extensão, então vai ser Disp, System.DateTime, né, e o que eu chamei ali embaixo foi DateTime, na verdade eu vou pôr aqui, bom, vamos ver esse cara aqui. Ok, então System.DateTime, eu vou chamar de DateTime mesmo, DateTime é mais minúsculo assim, ok, e é isso aí que ele vai retornar.

**[04:22]** Na verdade isso aqui seria o milissegundo, né, o kind milissecond zero, e o kind vai ser o cara que eu já tenho aqui, DateTime, DateTime.kind, mas até que eu não preciso desse zero aqui não, né. Opa, vai ser esse cara aqui, né, DateTime.kind, ok, vamos só ver aqui, ok, é o kind, second, depois o minute, beleza, tudo certinho aqui, né, o ano, o mês, o dia, a hora, o minuto, o segundo e o kind, é tudo que a gente precisa. O milissegundo a gente não passa, porque a gente não passando vai ficar zero, beleza.

**[05:10]** Ou a gente até pode passar ele aqui zerado, só pra garantir, e pra ficar fácil de a gente entender também. Quem vê aqui, vê que o milissegundo tá zerado, então é o único cara que tá zerado aqui, a intenção então era zerar ele, que é de fato, a nossa intenção era a gente dar um trim em milisseconds, né, a gente quer zerar os milissegundos, ok. Então perfeito esse carinha, se a gente for ver agora, vamos pegar um cara que tá dando erro aqui, esse carinha por exemplo, vamos rodar de novo só pra garantir que ele tá dando o erro simples. Ok, vai rodar. É, dessa vez ele passou, então a gente vai ter que acabar, mas vamos fazer ele em todos já, que aí não tem erro, né.

**[05:59]** Vamos ver aqui, quais que vão dar erro. Bom, esses aqui já deram um erro, então a gente, esses aqui são candidatos que dão bastante erro. A gente vai vir aqui nesse carinha, cadê o list time, create a jet, should be, e aí bate com esse cara. Na verdade agora então o que a gente vai fazer é, create a jet.trim trim, opa, trim milisseconds, e aí a gente continua. E aqui também vai ser create a jet.trim milisseconds. Então ele vai dar o trim nos dois lugares, ok.

**[06:46]** Então aqui, em tese, agora se eu pego esse cara aqui e rodo todos esses carinhas, eles vão todos dar certo, vão todos passar, porque a gente já tá ignorando todos os milissegundos ali, beleza. Então ok, passou, passou, passou, realmente, né. Então aqui o que a gente faz, eu vou pegar esse cara aqui, e vou passar em todos os testes colocando ele, né. Porque aqui é isso que tava dando nos nossos erros, né. Então eu vou passar em todos os testes colocando, e bom, essa aula foi só pra mostrar a solução, né. Mas agora eu não vou gravar essa parte que eu vou passar em todos os testes que eu fiz o create a jet colocando, por exemplo aqui, eu vou vir aqui e colocar esse cara. Aí ok, já não vai dar mais erro porque eu tô ignorando os milissegundos. E enfim, aí eu vou passar em todas as partes onde eu usei o create a jet, né, pra testar, e vou substituir, e vou mandar o commit ali pra vocês, aí fica mais fácil do que eu gravar, né, um por um aqui, que vai ser demoroso e não vai agregar muito, beleza.

**[07:44]** Então é isso aí que eu vou fechar aqui, e na próxima aula a gente parte pra aquela questão de configurar a API, rodando somente a API lá no banco de dados containerizado também, né, porque por enquanto só o teste que tá rodando, enfim, a gente foi tentar rodar a API batendo no banco, deu erro, né, e realmente era esperado que tivesse o erro ali, e a gente vai corrigir na próxima aula. Beleza? Bom, muito obrigado por estar comigo até essa aula, e até a próxima, hein, abração.

---

← [Configurando testes para usarem banco](../m06-api-interface-adapters/f336-m06-a25-configurando-testes-para-usarem-banco.md) · [Correção dos testes de ordenação](../m06-api-interface-adapters/f336-m06-a27-correcao-dos-testes-de-ordenacao.md) →
