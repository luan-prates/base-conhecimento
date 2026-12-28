---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres API - Interface Adapters"
aula: 22
titulo: "Implementando o endpoint ListGenres"
duracao: "11:05"
status: transcrita
conteudo_id: 8812
video_id: "b6888cf3-350d-41c4-931f-87d9611262ed"
temas: []
---

# Implementando o endpoint ListGenres

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres API - Interface Adapters](f336-m10-genres-api-interface-adapters.md)

← [Criando o primeiro teste do ListGenres](../m10-genres-api-interface-adapters/f336-m10-a21-criando-o-primeiro-teste-do-listgenres.md) · [Testando endpoint ListGenres vazio](../m10-genres-api-interface-adapters/f336-m10-a23-testando-endpoint-listgenres-vazio.md) →

## Transcrição

**[00:00]** Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E na última aula a gente implementou o nosso teste aqui, a nossa listagem do ListGenerals. E, se a gente rodar aqui, o teste está quebrando. Beleza, agora a gente vai partir, então, para implementar de fato o nosso endpoint de listagem de gêneros. Então, vamos lá. Vou vir aqui na solução, né? Vou fechar tudo aqui, só para abrir somente aquele caixa específico. O nosso Controller, Gêneros Controller. Ok. Deixa eu fechar os testes aqui também. Bom, eu vou vir até aqui, e é esse cara aqui que a gente vai fazer. Na verdade, vai ser um novo carinha aqui, né? O ListGenerals. Mas, o que eu farei, eu vou pegar aqui uma boa base no TkArlis, que ele já vai ter o que a gente precisa.

**[00:46]** Também aqui, pega esse carinha. Volto lá para o nosso Gêneros, e vamos colocar esse carinha aqui. Ele já tem aqui a tratativa dos NULLs, o restante vai ser bem parecido. Só que, ao invés de ListCategoriesOutput, vai ser o nosso ListGeneralsOutput. Vamos só trazer ele para cá. Ok. O status vai ser o 200 mesmo, quando eu encontrar. Aqui a gente não precisa mapear nenhuma mensagem de erro, os erros vão ser bem específicos, né? De 500, o próprio erro de 400, que já está mapeado para todos. Vamos só trazer aqui o SearchOrder também. SearchOrder, ok. Aqui também, ListGeneralsOutput. Na verdade, vamos lá. ListGeneralsInput.

**[01:37]** ListGenerals, na verdade, no plural, Input. Ok. Tudo aqui vai ser isso mesmo. Verifica se for NULL, se não for, coloca. E aqui a gente coloca, é um API Response, né? GeneraModelOutput. A gente vai mapear para um API Response de GeneraModelOutput. Ok. E no fim também, o que retorna aqui para a gente é um ListGeneralsOutput. E no fim vai ser aquele Response que a gente tem, né? Do GeneraModelOutput. Ok. Então, beleza. Aqui já está. Belezinha. Vamos lá agora então para o nosso teste.

**[02:25]** Porém, eu acho que tem algumas coisinhas que a gente vai precisar alterar. Mas vamos lá. Vamos rodar esse teste. Vamos rodar esse teste. Vamos fazer o nosso teste com alguns pequenos pontinhos de falha ali. Vamos lá. Tchau, tchau, tchau. Vamos lá. Vamos ver como que vai rodar.

**[03:22]** Opa! Realmente falhou, né? Ok. Vamos voltar lá no nosso teste. Eu acho que tem alguns pontinhos aqui que a gente vai precisar alterar. Ok. Até aqui tudo bem. Porém, aqui não é um API Response, né? É uma API, se a gente ver aqui no nosso controller, a gente retorna uma API ResponseList. Porém, também o API ResponseList, vocês lembram lá no Category, a gente teve problemas, né? A gente não pode tentar mapear direto aqui, porque o TheSerialize não vai conseguir. A gente fez então, se a gente pegar aqui no End to End Tests, a gente tem um módulo, né? Teste API ResponseList, que a gente fez justamente para mapear do lado daqui de fora. Então, vamos lá nos nossos testes, né?

**[04:07]** Vamos aqui e vamos mapear para esse cara, na verdade. Esse cara aqui, que vai mapear. Vamos puxar ele. Rename using. Ok. Using aqui mesmo. Não está pegando. Acho que pegou. Boa, pegou. E aqui também, né? Esse Data aqui, na verdade, não vai ser Data, né? Ah, vai até ser Data sim, porém o Data já vai ser, se a gente ver, já vai ser uma lista. Então, esse Data aqui, já vai ser direto a lista, né? E aqui não vai ter DataPage, né? Vai ser, na verdade, nosso Mera. Também o PerPage vai ser o Mera. E o Items vai ser o nosso Data.

**[04:54]** Ah, na verdade, o Total vai ser o Mera também, né? Então, vamos lá. Vamos alterar aqui para ficar certinho. O nosso Data aqui, que representa o Total. O nosso Mera representa os MeraDatas, né? Os metadados aí. Esse Page aqui, eu acho que é CurrentPage. Isso, CurrentPage. Ok. E aqui, então, a gente precisa verificar, antes, OutputShouldNotBeNull. Também Output.Mera. ShouldNotBeNull. E também Output.DataShouldNotBeNull. Ok. E aqui, a gente pode, tanto no Mera quanto no Data, dar uma confirmada de que não vai ser Null. Opa, na verdade, aqui, né? Dá uma confirmada nesses caras.

**[05:39]** O Output aqui eu já não preciso confirmar, aqui eu já não preciso. Ok. E aqui ele está reclamando que eu ainda não confirmei, né? Eu posso confirmar o Output aqui, na verdade. Aqui eu já não preciso. Perfeito. Só preciso confirmar a primeira vez que eu uso, né? Porque se fosse Null, ele tinha já parado aqui. Dado exception aqui, né? Na verdade, ele parou o teste aqui por falha. Ok. Então, Mera.Total tem que bater. Mera.CurrentPage bater. Mera.PerPage bater. O Data tem que bater aqui com o Count. Ok. Data.Count, na verdade, né? E aqui o UtilizationData para a gente passar por todos os itens. OutputItem. E aqui tem OutputItem.Name. Só que eu procurei que ele estava dando ruim aqui. ListGeneratedOutputDoesNotContainADefinitionForName. Ah, como não...

**[06:26]** Ah, tá. Não é ListGeneratedOutput. Na verdade, é ListGeneratedModelOutput. Vamos ver isso agora, sim. Vamos apagar aqui esses espaços que ficaram graves. E agora, em tese, é para funcionar, né? Corrigindo aí esses pequenos probleminhas, né? Acabou fazendo ali os outros testes. Eu escrevi esse teste igual aos outros, mas esse daqui a gente já usa esse API Responsive List de teste aí, que ele é mais correto. Ok. Vamos lá, então. Vamos ver se ele roda aqui. Opa, começou a rodar. E vamos lá.

**[07:12]** Dessa vez, tem que passar. Opa, deu um erro. ExpectedOutputIdentCreatedAtToBe ButFound 8292 Não, 8292. Ah, é. Tem aquele pequeno probleminha da data. Eu lembro bem como que a gente fez para verificá-lo. Deixa eu até verificar aqui no nosso List das Categories para ver. Aqui no nosso Test Instrument, a gente vê aqui nosso API, nossa Category, nosso List Categories.

**[08:03]** E vamos lá. A gente fez uma extension para a gente conseguir confirmar certinho. Ah, verdade. Tem que fazer esse teste com 3ms. Acabou não usando. ShouldBe e a mesma coisa, 3ms. Perfeito. Então, vem aqui. CreatedAt ponto 3 Opa. 3ms Vamos, vou ter que fazer o... Nossa extension, ok. E ele tem que bater também com esse carinha aqui 3ms.

**[08:51]** Ok. E acredito eu que também vou acabar tendo que voltar nos outros carinhas que eu fiz aqui. Se eu pego os outros testes que eu fiz dos nossos ListGenerasAPI aqui para cima Na verdade o ListGenerasAPI não. Na verdade os outros carinhas além do ListGeneras. Deixa eu pegar aqui. Na verdade se eu pego, por exemplo, o GetGenera eu acho que eu não coloquei esse DataExecutive Na verdade eu acabei nem testando, por isso. Nos outros eu acabei nem testando, mas também está tranquilo. A gente não necessariamente precisa testar sempre, mas ok. Nesses aqui eu resolvi testar e acabou que pegou esse problema, então a gente já faz o teste aqui e verifica se está tudo certo também.

**[09:37]** E bom, vamos lá então, vamos rodar esse carinha assim. Eu vou acabar precisando apenas fazer isso aqui para ficar um pouco mais vertical. Só para caber na tela também e ficar legal a aula, mas aí você faz da maneira que você achar melhor. Ok, e vamos rodar agora para ver se vai funcionar. Vamos ver. Pronto, começou a rodar, vamos lá. Vamos ver, vamos ver. E acho que agora, agora vai. Opa, passou então. Então bom, a listagem que a gente precisava checar, está listando, está listando ok. Agora na próxima aula a gente parte aí para as próximas para a questão de paginado, a questão de ordenação.

**[10:25]** Só que aqui a gente vai fazer um pouco mais de rápido ali, um pouco mais sem verificar tanto igual a gente fez nos outros testes, porque aqui é mais para verificar se está fazendo o end-to-end certinho. Beleza? E bom, e aí depois no final a gente faz também a verificação dos relacionamentos, se os relacionamentos estão vindo certinho. Mas primeiro vamos ver a paginação, a ordenação e os demais detalhes aí da listagem e depois a gente vai ver se está funcionando. Então vamos lá. Paginação, ordenação e os demais detalhes aí da listagem e depois a gente parte e verifica também o relacionamento. Beleza? Bom, muito obrigado por estar comigo em mais uma aula e até a próxima. Abração. Valeu!

---

← [Criando o primeiro teste do ListGenres](../m10-genres-api-interface-adapters/f336-m10-a21-criando-o-primeiro-teste-do-listgenres.md) · [Testando endpoint ListGenres vazio](../m10-genres-api-interface-adapters/f336-m10-a23-testando-endpoint-listgenres-vazio.md) →
