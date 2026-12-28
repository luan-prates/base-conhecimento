---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "Introdução"
aula: 2
titulo: "Comunicação sincrona vs assincrona"
duracao: "07:11"
status: transcrita
conteudo_id: 6806
video_id: "cc6f9b46-75dd-4098-89e9-697397c0f2ae"
temas: []
---

# Comunicação sincrona vs assincrona

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [Introdução](f316-m01-introducao.md)

← [Introdução](../m01-introducao/f316-m01-a01-introducao.md) · [GraphQL](../m02-codigo-fonte/f316-m02-a01-graphql.md) →

## Transcrição

**[00:00]** Bom pessoal, seguinte, falando ainda nesse processo de comunicação síncrona e assíncrona, você já deve ter pensado e já deve ter ali ficado de orelha em pé, principalmente se você nunca trabalhou com esse tipo de solução. Mas o grande ponto é que quando nós estamos trabalhando ali com uma arquitetura baseada em micro serviços, você já deve estar ligado que cada micro serviço tem o seu próprio banco de dados. Isso aí faz com que ele consiga ficar independente, consegue fazer com que esse cara fique autônomo. Mas muitas vezes isso pode gerar um desconfiômetro na cabeça de muitos desenvolvedor e isso já aconteceu comigo. Eu quero passar a seguinte situação aqui pra você.

**[00:49]** Vamos lá, somente pra você ficar ligado. Vamos imaginar que eu tenho um micro serviço e esse cara é responsável por gerenciamento de produtos. Então tudo que é referente a produtos eu tenho nesse micro serviço. Ou seja, eu tenho o meu produto, eu tenho o nome, eu tenho a descrição, eu tenho ali o preço que esse produto foi comprado, eu tenho a data que ele foi comprado, eu tenho o nome do fornecedor, eu tenho o peso, as dimensões, termos de garantia. Eu tenho tanta informação desse produto porque esse micro serviço gerencia produto. Ele tem que ter todas essas informações de produto.

**[01:35]** Aí o que acontece? Acontece que o Wesley foi numa loja e ele fez uma compra de um determinado produto em um micro serviço de compra e naquele micro serviço que ele comprou, o que esse micro serviço precisou fazer? Em algum momento ter acesso aos produtos do micro serviço de produto. Mas ao invés desse micro serviço ficar fazendo o tempo todo uma requisição rest, sei lá, para aquele micro serviço, o que esse micro serviço resolveu fazer? Ele fez uma sincronia entre bancos de dados. Então ele pegou os dados do produto e guardou e duplicou esse dado dentro do banco de dados ali daquele produto. Ok? Maravilha! Mas como aquele micro serviço que está fazendo um processo de compra, ele não tem a necessidade de ter garantia do produto, nome do fabricante, peso, ele só precisa colocar o nome, o que ele fez?

**[02:36]** Ele sincronizou apenas o ID e o nome desse produto. Até aí tudo maravilha. E daí você deve estar pensando, Wesley, os dados estão ficando duplicados em dois micro serviços? Sim, estão duplicados em micro serviços, mas perceba que esse micro serviço de checkout, ele consegue funcionar agora mesmo que o micro serviço de produto esteja fora do ar. Wesley, mas por que você está contando essa história aqui pra mim? A história é exatamente pelo fato do processo de comunicação. Vamos imaginar que eu lá no meu micro serviço de produto escrevi, por exemplo, uma descrição com um errinho ali de português. Coloquei exceção com dois S. E aí o que acontece? Quando eu mudei isso, isso não significa que essa alteração está sendo refletida no outro micro serviço em tempo real. Por que? Porque essa modificação está acontecendo no meu banco de dados do micro serviço de produtos.

**[03:44]** Então quer dizer que durante esse período há uma inconsistência, ou seja, tem um dado de um micro serviço com um valor e o dado do micro serviço com outro valor. Isso a gente chama de consistência eventual. O que isso significa? Que eventualmente os dados estarão inconsistentes, mas logo logo ele vai ser atualizado. Então o que vai acontecer? Vamos imaginar que esse micro serviço que fez a alteração do valor, ele mandou lá para um sistema que atualiza, que notifica todos os micro serviços falando que ele mudou o valor. Aí o que acontece? Esse nosso micro serviço que está fazendo o checkout pega e atualiza o seu banco de dados com a descrição correta e corrigida daquele produto. Então perceba galera, quando nós estamos trabalhando com a sincronicidade, você pode ter eventualmente dados inconsistentes. É o preço que você paga para que você consiga deixar os seus micro serviços autônomos funcionando de forma distribuída e isso aí vai te ajudar demais. Eu não sei se hoje em dia isso já acontece, mas por exemplo, eu já vi isso acontecer.

**[05:14]** Facebook, por exemplo, você está num grupo ali no Facebook e aí o seu nome está lá, por exemplo, meu nome está lá Wesley Williams. E daí se eu for lá no meu perfil, eu mudo meu nome para Wesley. Se eu volto imediatamente naquele grupo, o meu nome ainda está como Wesley Williams. Por quê? Porque provavelmente no micro serviço ali que gerencia grupos do Facebook, o meu nome ainda não foi replicado, ok? E é por conta disso que a gente tem todo esse papo de consistência eventual. Então galera, somente para deixar bem claro esse nosso papo inicial, nós temos dois formatos de comunicação, síncrono e assíncrono. No começo o método assíncrono dá um gelo na barriga de todo desenvolvedor, mas quando ele pega a ideia principal de tudo isso e que nem tudo precisa ser totalmente consistente, aí sim a parada fica de forma diferente.

**[06:24]** Porque muitas possibilidades se abrem e eu quero que nesse momento você já comece a explorar e pensar nessas possibilidades, beleza? No nosso próximo vídeo a gente vai começar a falar sobre alguns formatos de comunicação, inicialmente sobre um formato mais síncrono e a gente vai embarcar no mundo REST. Fica ligado porque esse material que eu criei ele tira várias dúvidas referentes a REST que muitos desenvolvedores têm e talvez você pense que REST é só lidar com métodos HTTP e códigos, mas está muito além disso, beleza? Um grande abraço e vamos que vamos!

---

← [Introdução](../m01-introducao/f316-m01-a01-introducao.md) · [GraphQL](../m02-codigo-fonte/f316-m02-a01-graphql.md) →
