---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 74
titulo: "Implementando a primeira versão do UpdateVideo"
duracao: "17:23"
status: transcrita
conteudo_id: 10131
video_id: "fea325fb-adc3-4e19-b363-ee4ded4353d2"
temas: []
---

# Implementando a primeira versão do UpdateVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Testando o caso feliz do UpdateVideo com as informações básicas](../m16-videos-use-cases/f336-m16-a73-testando-o-caso-feliz-do-updatevideo-com-as.md) · [Atualizando testes da entidade Video com o update do Rating](../m16-videos-use-cases/f336-m16-a75-atualizando-testes-da-entidade-video-com-o-update.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Sejam muito bem-vindos, muito bem-vindos a mais uma aula. Na última aula, a gente fez o nosso teste aqui, não é? Referente ao Update Vídeo. A gente não tem o Update Vídeo, não é? Mas, a gente vai fazer agora. E, a gente fez o teste, tá quebrando? Então, bora lá pra implementação. Vou vir aqui no nosso Application, Use Cases, OK, Vídeo. Então, vamos criar aqui o nosso carinha, que vai ser o nosso Update Vídeo. Update Vídeo, OK. Então, aqui a gente já sabe que a gente vai ter alguns carinhas, né? O primeiro deles vai ser o Output, e o Output, na verdade, vai... vai ser exatamente aqui o Output que a gente tem já, né, no Common aqui. O Vídeo Model Output. Então, nem preciso. Eu vou fazer direto o Input, então.

**[00:47]** Aqui no Update Vídeo, Add. E vamos criar o nosso Input. Eu vou criar como Class aqui, mas depois eu mudo pra Import. Vai ser o nosso Update Vídeo Input. Esse Update Vídeo Input, aqui, ele vai ser muito parecido com o nosso... com o nosso Input da criação do vídeo, né? Aqui vai ser um Record. Record, OK. E aqui ele vai ter alguns carinhas. E aí a gente pode até pegar uma boa base, né? Na verdade, um ponto C contra V lá no Create Vídeo. Nosso Input. Ele vai ser exatamente aqui. Por enquanto, a gente vai pegar só essa parte que a gente está falando, só das informações básicas, né?

**[01:36]** Depois a gente tem outras informações ali de... da questão do Thumb, Banner, Thumb Health, Media, etc. Mas, por enquanto, a gente vai focar... Your Launcher, Open and Publisher, Duration and Rating, OK? Vamos lá. Vai ser aqui nesse cara, né? Então, agora... tem esses carinhas aqui. E, claro, a gente precisa ter o ID do vídeo que a gente vai atualizar. Então, salto ele aqui e vamos colocar. Então, o ID do Vídeo ID. Perfeito, então. A gente já tem o nosso Record de Update Vídeo. Agora, a gente vai precisar também, né? Da interface do handle primeiro e depois do handle.

**[02:22]** Vamos criar a primeira interface do handle. Aqui é a interface, né? Vai ser o E-Update Vídeo. E-Update Vídeo. E-Update Vídeo, OK. A gente pode remover essa carinha aqui. Essa carinha vai ser public. Belezinha. E-Update Vídeo, ele vai herdar... Ah, perdão, e até o nosso Create Vídeo Input também. Opa, na verdade, o nosso Update Vídeo Input. Cadê Update Vídeo Input? Ele é um cara que implementa o E-Request. E aí, no E-Request, ele passa aqui, né? O que ele vai retornar aqui vai ser o nosso Vídeo Model Output.

**[03:10]** Perfeito. E aqui no nosso E-Update Vídeo, ele também implementa o E-Request Handle. E aí, o input que ele vai retornar vai ser o Update Vídeo. Na verdade, o input que ele vai usar é o Update Vídeo Input. E o output que ele vai retornar vai ser o nosso Vídeo Output Model. Vídeo Output Model. Vídeo Model Output, na verdade. Belezinha. A gente implementa aqui esse E-Request, né? A gente não precisa mais aqui implementar essa interface. Tá tudo certo. Então, agora a gente vai criar, de fato, o nosso cara, né? O nosso Update Vídeo, o nosso User Case. Então, Update Vídeo.

**[03:58]** Arrancar essa galera toda aqui de cima. Esse cara aqui vai ser Public. Update Vídeo. Ele vai implementar o E-Update Vídeo. E-Update Vídeo. Beleza. A gente vai receber todos esses caras aqui mesmo. A gente inseriu tudo. Ok? Bom, aqui eu vou dar um Return Null, só pra... É, tem que ser um Test From, né? Mas, bom, acho que por enquanto tá ok. Beleza, o Return Null aqui. E aí tem um Handle.

**[04:43]** Vamos ver aqui se ele tá dando mais algum erro lá no nosso teste. Tchã-tchã-tchã. Não, esse vídeo é demais. É o... Application. Update Vídeo. Application Update Genre. Update Hotari. Update Hash Member. Cadê o Update Vídeo? Application Update Vídeo. Ah, é verdade, eu tava lá na integração. Perfeito. Esse cara aqui. Só ver se ele vai rodar. Claro, não vai passar ainda, porque eu não tô fazendo nada. Mas vamos ver se ele vai pelo menos rodar. Ué, deu um erro. Vamos ver qual erro foi. Update Vídeo does not contain a constructor that takes two arguments.

**[05:28]** Ok. Rating does not contain a definition of two strings. Sino. Not. Input Rating é um Rating. Ah, tá. Eu acho que é só uma questão mesmo que traz o namespace. Perfeito. Outro ponto aqui, né? Foi esse cara que não tem, né? Os dois não recebem as dependências. Vamos criar, então, essas dependências. Private, region-only. A primeira que a gente precisa é, de fato, ali o nosso repositório, né? Então, vai ser um i. Vídeo Repository. Ok.

**[06:15]** Esse cara é um deles. E o outro é o. Private, region-only, i. Aí, além do Vídeo Repository, a gente também precisa do Unit of Work. Unit of Work. Underline. Unit of Work. Perfeito. E a gente pode, já, jogar esses caras aqui no nosso construtor. Generate constructor. Gerar os dois. Perfeito. Tá tudo aí. Ok, então. A gente tem o Vídeo Repository e o Unit of Work. E tá colocando eles ali. Show. Então, agora, a gente, em tese, pelo menos, vai rodar. Deixa eu só corrigir isso aqui, né? Vamos retornar, na verdade, então. Task.FromResult.

**[07:06]** Tá tudo bem. Tá nesse Task.FromResult. Lá no nosso Aprende Vídeo Teste. Aqui, logo, no retorno, a primeira coisa que a gente faz. Vamos fazer o seguinte. Output.ShouldNotBeNull. Should. Not Be Null. Vamos ver se ele vai aceitar. Ah, tá. Só o que ele vai retornar, né? Vou colocar esse cara aqui. Belezinha. Vamos rodar só pra ver se vai... Bom, não vai passar, né? Mas pelo menos rodar, né? Sem problemas de build.

**[07:51]** É pra pelo menos rodar, né? Passar, ficar verdinho, não vai. Mas vamos lá. Não vai ainda, né? A sequência a gente já faz ele passar. Opa! Tá rodando. Deixa eu ir aqui pra baixo. Não passou. Vamos pegar aqui. MockMockException. MockRepository. This mocked file is verificated due to the following. Getch. É, o getch não foi chamado, né? Esse setup não bateu. Então, beleza. Não foi chamado. Perfeito. Realmente, a gente não chamou, né? Então, vamos lá. Agora a gente vai... De fato, implementar, né? Primeira coisa, então, que a gente vai precisar vai ser pegar o vídeo, né? var vídeo vai ser igual...

**[08:36]** E a gente vai lá no repository e pega o vídeo. VideoRepository.getch. E aí, nesse getch aqui, a gente vai passar o id, né? Aqui. E o id é... Veio no request ali. Vamos renomear esse request pra input. Veio no input desse case. Vamos aqui. A gente vem aqui. input.id Esse é o id. Na verdade, vídeo id. Vídeo id. E aí, o CancellationToken. CancellationToken veio aqui. CancellationToken. Beleza. Aí, eu vou pegar o vídeo, né? De posto do vídeo, eu vou chamar o vídeo.update mesmo. vídeo.update Ah, na verdade, faltou um await aqui. Esse cara é assíncrono. Então, dou um await.

**[09:21]** filho.update E aí, eu atualizo ali as informações básicas, né? Vamos lá. O título. O título veio no input.title. input.title Depois, o título. A gente tem o description, que veio no input.description. Description. Na sequência, a gente tem o YearLaunched, que veio no input.YearLaunched. Depois, a gente tem o Opened. input.Opened Depois, a gente tem também o nosso PubShed. input.PubShed Ok. E a Duration. Vai ser input.Duration. Belezinha. Aí, a gente chama o Update.

**[10:06]** Então, passamos todos esses caras para fazer uma atualização ali. Está reclamando aqui porque a gente precisa desse cara como Async. Ok. E, bom, aqui a gente... Beleza. Atualizei todo mundo ali, né? Agora, eu vou atualizar no meu repositório. Então, vídeo.repository.update E aí, eu passo o nosso vídeo e o nosso Construction Token. Eu dou um Update aqui. Outra coisa também, o nosso Junction Fork. Dou o Commit. Com o nosso Construction Token aqui também. Perfeito.

**[10:52]** Então, fiz isso tudo aqui. No final, eu venho aqui no nosso Video Model Output. E tem o From, né? From Video. E aí, eu passo aqui o vídeo. Ele vai montar a resposta baseada no que veio aqui. Ah, e na verdade, esse Test For Result já não é mais necessário porque a gente já está em um método Asynchronous. Então, em tese, é isso aqui. Isso aqui, ele vai fazer o Get. Ele vai fazer o Update. Depois, ele vai fazer o Update no repositório. Depois, ele vai comitar as alterações no nosso Junction Fork. E, então, vai retornar o vídeo ali, o Output. Vamos ver se agora esse carinha passa. Em tese, é para passar. Vamos ver. Opa, não passou.

**[11:40]** Deu de errado. Expect an invocation on the mock one but zero times the update. Acho que tinha que ter lido de um jeito diferente, então. Description, Video Publishers. Está falando que ali o nosso Update não veio com esse cara. Vamos ver aqui o que ele está falando. Talvez faltou algum item. Vamos só ver como que a gente estava testando lá no nosso Update Vídeo Teste.

**[12:32]** A gente verificou o Video ID bater com o Example Video ID. Ok, é tudo baseado no Example Video aqui. Então, tem que bater, né? Porque lá na hora de criar, que no Update vai de Input, eu passei no Example Video ID, ele criou aqui. Beleza. E aí, a gente tem um Get Video Title. Vamos só ver. Vídeo Title bater com Input Title. Ok. Input Title aqui, né? Vídeo Title bater com Input Title. Outro cara que a gente fez aqui. Video Description bater com Video Description. Input Description, ok, vai estar fazendo Update também. Year Launched, ok. Year Launched bater com Input Year Launched.

**[13:21]** Pulei um aqui. Rating, né? Na verdade, o Rating não está aqui. Será que... Acho que eu tenho um Update e o Rating a parte. Update. Rating. Não, acho que o Rating acabou não... Vamos ver. Como que a gente está atualizando o Rating lá no vídeo? Vídeo. Ok, não tem nenhum aqui. Cadê o Rating? Rating. Só ver que o Rating, ok. Esse cara aqui era influenciado algumas vezes. Vamos ver aqui dentro do próprio... Dentro do próprio vídeo. Ah, apenas uma vez. Somente na verdade. Ele não está atualizando o Rating.

**[14:07]** Acabou faltando. Vou só pegar ele aqui. Cadê o Rating? E aí, a gente vai adicionar esse cara. Aqui. Para a gente atualizar também o nosso Update. A nossa criação do vídeo está aqui. Nosso Update deveria estar aqui também. O que a gente pode fazer é... Esse cara, ele vai acabar podendo ser... É, na verdade não. Vamos passar ele sempre sim. Ou ele pode ser Null. E aí, se a gente não passar, não atualiza. Acho que pode ser Null até. Vou colocar aqui. E aí, se ele não vier... Não atualiza. Ok. Então, vem aqui. Não está aqui, né? If. Rating. Is not Null.

**[14:58]** Aí a gente atualiza esse cara. Bom, aqui na verdade eu já estou escrevendo, porque a gente já tem um código, né? É o código que a gente escreveu agora. Já está passando por aqui. Então, eu já tenho um código ali de produção para essa alteração que eu estou fazendo. If Rating is not Null. Eu venho aqui então e faço... Opa, na verdade é o Rating que veio, né? Aqui o que veio é o Rating minúsculo. If Rating is not Null. Então... Nosso Rating vai ser igual ao Rating que veio. Só que aqui eu já posso te dar certeza. Rating.

**[15:43]** Video Rating. Ok. CartBaseConvertFromEnumRating to fcCodeFixedCategoryEnum.Rating to CodeFixedCategoryDomain Enum.Rating explicitConversion Que loucura, né? Ele não pode converter o DomainEnumRating para DomainEnumRating. Mas eu acho que é por causa que um é Null e o outro não. Então eu vou precisar forçar ele aqui a não ser Nullable e vai ser fazendo o nosso DomainRating. Deixa eu só ver se é assim mesmo que ele está. É. Na verdade aqui está. Rating.

**[16:32]** Boa. Então agora ele consegue já alterar o Rating também. E aí se a gente alterar... Se a gente adicionar esse teste, vamos ver. BuildSucceed. Achou o teste. Vai executar. Executou e passou. Realmente, era o Rating que não estava pegando, então agora passou. Belezinha o nosso teste, né? A gente teve que fazer aqui uma alteração no código de produção para... Código de produção é o código de implementação, né? No código de implementação, para passar esse teste. Porém, na próxima aula, a gente vai voltar lá no teste do UpdateVideo só para a gente adaptar aquele teste também para... Muito obrigado por assistir mais uma aula e até a próxima. Valeu. Abração.

---

← [Testando o caso feliz do UpdateVideo com as informações básicas](../m16-videos-use-cases/f336-m16-a73-testando-o-caso-feliz-do-updatevideo-com-as.md) · [Atualizando testes da entidade Video com o update do Rating](../m16-videos-use-cases/f336-m16-a75-atualizando-testes-da-entidade-video-com-o-update.md) →
