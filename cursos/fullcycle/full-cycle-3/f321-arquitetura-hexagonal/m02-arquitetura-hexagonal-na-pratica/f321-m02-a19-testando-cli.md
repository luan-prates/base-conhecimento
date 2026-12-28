---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura hexagonal"
modulo: "Arquitetura Hexagonal na Prática"
aula: 19
titulo: "Testando CLI"
duracao: "13:32"
status: transcrita
conteudo_id: 7011
video_id: "bef1fa32-af84-4fff-9247-19cb6d00fd50"
temas: []
---

# Testando CLI

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura hexagonal](../f321-arquitetura-hexagonal.md) › [Arquitetura Hexagonal na Prática](f321-m02-arquitetura-hexagonal-na-pratica.md)

← [Criando Adaptador CLI](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a18-criando-adaptador-cli.md) · [Implementando CLI com Cobra](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a20-implementando-cli-com-cobra.md) →

## Transcrição

**[00:00]** Bom, pessoal, a parada é a seguinte agora, agora que a gente tem esse cara aqui com a gente, nós vamos criar alguns testinhos aqui só para garantir que está tudo funcionando bem. E como a gente vai realizar esse teste, eu quero testar exatamente essa nossa função. Então eu vou tentar trabalhar um pouquinho com o Mock novamente, igual a gente fez basicamente ali com o nosso serviço. Eu vou colocar aqui o Product Underline Test, prontinho. E agora nesse nosso Product Underline Test, eu vou colocar ele também como um pacote externo para a gente.

**[00:45]** E agora vamos lá, eu vou colocar Functest Run, ele já vai trabalhar aqui comigo e vamos Mockar, vamos Mockar aqui a Control Go Mock, Go Mock aqui para a gente, .new controller e a gente vai passar o nosso tempo. Nós vamos também fazer o defer aqui do nosso controller para ele não finish logo depois que ele acabar tudo. E agora a gente vai definir algumas informações sobre o produto que a gente vai querer testar. Então eu vou colocar assim, Product Name, dois pontos igual a Product, opa, estou esquecendo as aspas, igual a Product Test aqui para a gente.

**[01:32]** Eu vou colocar Product Price aqui também, dois pontos igual a, sei lá, 25.99. Vou colocar aqui, Product Status, Wesley, você não poderia estar criando as suchs, não seria melhor? Mas eu vou deixar mais solto agora aqui, Enabled, por padrão, eu vou colocar Product ID, dois pontos igual a, abre o tempo. Maravilha, agora que nós temos isso aqui com a gente, eu vou querer Mockar um pouco o nosso comportamento em relação ao nosso Product, então eu vou fazer o seguinte, olha só, Product Mock, dois pontos igual a MockApplication.new MockProductInterface, é isso aí, onde eu vou passar o nosso controller.

**[02:36]** E agora que a coisa vai começar a andar, por quê? Eu vou começar agora a fazer com que toda vez que a gente pega um GetID, GetStatus, GetPrice, GetName, isso aí seja mockado para a gente, para a gente conseguir trabalhar com os resultados que nós queremos manipular, porque no final das contas a gente quer testar o nosso CLI, a gente não quer testar o Product, legal? Então vamos lá. Eu vou colocar ProductMock.expect.GetID.return, e eu vou falar, ele vai retornar para a gente o nosso Product ID, por isso que eu estava trabalhando dessa forma aqui para ficar mais simples, e não interessa quantas vezes a gente chamar, ele sempre vai retornar esse cara aqui com a gente.

**[03:24]** Agora vamos duplicar aqui para facilitar um pouco a nossa vida, então eu vou colocar aqui o GetStatus, ele vai retornar o ProductStatus aqui para a gente, AnyTimes, aqui a gente vai pegar também o ProductPrice, e o nosso GetPrice agora aqui, e aqui é o GetName, e vai retornar para a gente aqui o ProductName, legal? Então a gente conseguiu mockar aqui o nosso produto para a gente conseguir trabalhar, legal? Agora o que eu vou mockar novamente também? Eu tenho que mockar o nosso Service, porque no final das contas eu estou querendo testar o CLI, lembrando, esse Service aqui eu quero mockar também, não quero que ele nos atrapalhe.

**[04:15]** Então vamos lá, vou colocar Service, dois pontos iguais, a mock, Application.newMockProductService, a interface aqui para a gente. E agora vamos mockar o nosso Service, então vou colocar nosso Service.expect.create, quando a gente criar esse Service com o nosso ProductName e com o nosso ProductPrice dessa forma, ele vai retornar para a gente o nosso ProductMock, olha que bonito, e a gente, o ProductMock e New, porque ele tem dois retornos, e a gente pode fazer isso também AnyTimes, legal?

**[05:07]** Então olha só que legal, então toda vez que a gente criar, ele vai retornar o ProductMock e o New aqui para a gente. Agora novamente, toda vez que eu der um Enable, passando o nosso Product, vamos começar com o Get para ficar um pouco mais fácil. Toda vez que eu chegar aqui e passar o ProductID no Get, então vamos lá, ProductID aqui no nosso Get, o que eu vou fazer? Eu vou retornar o meu ProductMock, o New, AnyTimes também. Agora vamos para o Enable, então vou colocar o Enable, toda vez que eu passar, e aqui não tem importância, pode passar qualquer coisa, então vou colocar GoMock.any, ele vai retornar também o ProductMock, AnyTimes, e aqui quando eu passar o Disable, aqui também, ele vai retornar aqui o ProductMock, AnyTimes aqui também.

**[06:09]** Então a gente conseguiu mockar o nosso produto, a gente conseguiu mockar o nosso serviço, e agora a gente vai começar a fazer os testes da forma como a gente estava querendo. Então o que acontece? Como a gente está fazendo um teste, a gente vai testar aqui, por exemplo, agora o Create, e como a gente sabe que o Create deu certo? Provavelmente a partir do que? Desse nosso Result aqui, que ele acabou trabalhando aqui para a gente. Então o que eu vou fazer aqui no final das contas para nos ajudar? Todas as vezes que a gente trabalhar com o Create, eu vou retornar os nossos ProductID, então vou copiar esse meu Create aqui, agora aqui eu vou colar, e eu vou chamar isso aqui de ResultExpected, que é isso aqui que eu espero receber de retorno, Expected, tá difícil hein?

**[07:12]** Expected, agora vai, legal? Então o nosso ResultExpected, ele vai retornar isso exatamente como a gente estava querendo, porém a gente vai trazer agora esses caras, que é o nosso ProductID, que é o que a gente estava esperando, a gente também vai pegar no ResultExpected o Name, então é ProductName, a gente vai pegar no ProductExpected também o Price, o ProductPrice e o ProductStatus, então esse é o resultado que a gente espera quando a gente roda a nossa solução.

**[08:01]** E agora eu vou dar um Result, a vírgula error, e eu vou dar um CLI.run, e agora eu vou passar os nossos caras que eu queria, vou passar o nosso Service, que é um Service mockado no final das contas, vou passar o nosso CREATE, não preciso passar o nosso ProductID, porque a gente está criando o nosso cara aqui pra gente, e eu tenho que passar nesse nosso caso o ProductName, e tenho que passar também o nosso ProductPrice aqui nesse camarada. E agora a gente vai trabalhar o Require.new, nosso erro, não pode retornar erro, e o Require.equal, o nosso Expected tem que ser igual ao Result, e com isso a gente conseguiu fazer o nosso primeiro teste agora aqui.

**[08:58]** Como que eu sei que essa parada está funcionando Wesley, como que eu sei? Vai vendo, vou clicar aqui e vamos ver o que vai acontecer se ele vai retornar. E passou galera, então significa que a gente conseguiu testar, lembrando, a gente está testando só o CLI, então no final das contas a gente testou, ele caiu no switch case, retornou os resultados que a gente estava esperando. Agora a gente vai fazer basicamente a mesma coisa, mas para os outros nossos métodos, e qual que são os métodos, o ResultEnabled, o Disabled e o Get, então o que eu vou fazer é o seguinte, vamos lá, eu vou aqui, cadê o nosso CLI, eu vou pegar o nosso Result aqui que a gente estava esperando para o Enabled, esse aqui é o mais fácil, vamos lá, então eu vou colocar ResultExpected é igual a esse cara aqui, onde o ProductId é o nosso ProductName que a gente vai trabalhar.

**[10:14]** E agora a gente vai fazer o Result, é igual a CLI.run e agora eu vou passar o nosso Service, esse cara precisa do Service, ele precisa retornar para a gente a ação que é Disabled, o nosso produto, a gente precisa passar o nosso ProductId e os outros caras a gente passa em branco, porque a gente não precisa deles, na realidade o Price tem que ser zero, não dá para passar o Price em branco. E agora a gente vai rodar esse cara aqui, show de bola, vamos rodar e vamos ver se vai dar certo, esse cara, opa, deu erro, deu erro, por que?

**[11:03]** Porque o ProductTestHasBeenEnabled, deixa eu ver o que eu estou fazendo, ah, está certo galera, ele deu Enabled e a gente retornou Disabled, olha só como é importante testar, então aqui eu vou querer testar o Enabled, então aqui eu vou colocar Enabled, vamos rodar de novo nosso teste, somente para ver, vamos lá, passou, show de bola, está funcionando, vamos fazer a mesma coisa agora para o Disabled, HasBeenDisabled, aqui é Disabled e vamos ver se esse cara vai funcionar aqui para a gente, teste passou, bonitinho, maravilha e agora a gente vai fazer o nosso último cara, e o nosso último cara é o Get, então vamos lá, Enabled, Disabled e agora a gente tem o Get, que é esse Result, agora aqui, esse Result é o mais chatinho, então vamos lá, Enabled, Disabled, vamos colocar aqui, eu vou colocar ResultExpected, e agora aqui eu tenho que trocar o ID por ProductID, ProductName, ProductPrice e ProductStatus, show de bola, e agora que a gente tem esse cara aqui, eu

**[12:55]** vou copiar, vou colar, mas agora a nossa ação aqui vai ser Get e eu tenho que passar o ProductID, somente isso esse cara tem que funcionar, então vamos ver, vamos ver se está tudo certo, passou galera, então quer dizer que esse nosso Command Line Interface está funcionando da forma como a gente estava querendo, e isso é uma das coisas mais importantes que a gente tem, e a gente garante que está tudo ok agora com a gente, maravilha, então até o nosso próximo vídeo e a gente já tem mais um adaptador pronto aqui para a gente.

---

← [Criando Adaptador CLI](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a18-criando-adaptador-cli.md) · [Implementando CLI com Cobra](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a20-implementando-cli-com-cobra.md) →
