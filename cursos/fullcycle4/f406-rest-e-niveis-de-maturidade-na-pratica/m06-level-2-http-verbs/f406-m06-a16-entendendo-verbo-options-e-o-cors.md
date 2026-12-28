---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Level 2 - HTTP Verbs"
aula: 16
titulo: "Entendendo verbo OPTIONS e o CORS"
duracao: "12:17"
status: transcrita
conteudo_id: 14808
video_id: "cfa5258b-3634-489e-9c03-d79d6ad82dc9"
temas: []
---

# Entendendo verbo OPTIONS e o CORS

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Level 2 - HTTP Verbs](f406-m06-level-2-http-verbs.md)

← [Combinação dos headers Content-Type e Accept](../m06-level-2-http-verbs/f406-m06-a15-combinacao-dos-headers-content-type-e-accept.md) · [Implementação do verbo OPTIONS e CORS](../m06-level-2-http-verbs/f406-m06-a17-implementacao-do-verbo-options-e-cors.md) →

## Transcrição

**[00:00]** Salve, Deus, beleza? Continuamos essa saca aqui no nosso curso de REST. Agora nós vamos falar do verbo mais subestimado entre os verbos mais utilizados para um API REST, que é o próprio OPTIONS, e também de algo correlacionado que é o COURSE. Preste muita atenção nessa aula, porque nós vamos focar aqui na teoria da coisa, e a teoria, na verdade, é mais importante você entender a teoria do que a prática em si ali, mas o que importa são os porquês. A gente tem a nossa API ali, myapi.com, tudo bonitinho aí, etc. E ao longo do tempo de vida dela, nós vamos ter uma série de clientes que vão acessar essa API.

**[00:48]** Eu posso ter vários sistemas, vários tipos, tenho ali o meu site, tenho um app mobile, enfim, a gente pode ter de tudo acessando a API. Enfim, a gente pode ter de tudo acessando a API. E são dois sistemas diferentes se comunicando. São vários sistemas diferentes se comunicando. Quando não se tinha uma política dessa comunicação, nós tínhamos vários problemas de segurança, inclusive. Então, a partir disso surgiu esse acrônimo de CORS, que é o Cross-Orange Resource Sharing, que é o compartilhamento de recursos entre origens cruzadas, ou seja, entre sistemas diferentes, que é uma política que é implementada tanto no cliente quanto no servidor para que a gente faça uma comunicação mais segura.

**[01:59]** Então, vamos pegar, por exemplo, o caso do browser. Vamos pegar, por exemplo, o caso do browser. Você está lá acessando aqui o sysum.com e aí ele vai fazer chamada, vamos supor que esse aqui seja a capa, o front-end da nossa aplicação. Mesmo que às vezes seja dentro do ecossistema da empresa, é um domínio diferente. Então, logo de cara ali ele vai fazer a listagem de produtos. Aí, o que o browser vai fazer? Ele vai ver tanto nessa chamada, que eu faço ali um get barra products, né?

**[02:50]** Ou também de outra forma, que a gente vai falar daqui a pouco, que é o options. Se essa chamada, ela tem alguns headers que vão, que o servidor está dizendo que esse SIS1 está autorizado a consumir esse recurso. A gente não está falando de autenticação de usuário, mas se o cliente está autorizado a consumir esses recursos. Se o verbo GET está autorizado, quais headers que eu posso enviar. Então, nessa chamada GET aqui, nós podemos ter uma série de headers retornados, por exemplo, esses headers normalmente são o access control, qualquer coisa depois, eu posso ter os headers, as origens, posso ter os métodos aqui por exemplo em headers eu posso falar está autorizado esses dois cabeçalhos aqui de origem, ah tá as vezes você pode listar todo mundo que está autorizado mas está fazendo a chamada ali com o sys1 você retorna que somente ele está autorizado, por exemplo.

**[04:07]** E aqui nos verbos, estou autorizado ali o get, o post, porque a gente tem a parte administrativa, que seria a parte aberta do e-commerce, enfim. Então, esses headers poderiam ser retornados aqui. Então, aí sim, o browser, ele obviamente já fez a chamada, mas aí ele pegaria os dados e deixaria o JavaScript pegar esses dados. Então, isso aqui é o course, é o servidor implementando o headers e o cliente reconhecendo ali para poder estabelecer essa comunicação entre dois sistemas diferentes. Mas, dentro desse course, existe um outro método que é o pre-flight. Às vezes, eu não estou necessariamente fazendo um get, mas o get também poderia ser feito uma pré-análise, né?

**[05:00]** Mas, às vezes, eu estou querendo fazer um post, né? E o post, obviamente, a gente segue aquela tabela. O post é o verbo mais incerto, mais inseguro. Eu vou fazer uma chamada, eu estou mudando algo no servidor. Então, ao invés do browser fazer essa chamada direto, por exemplo, para... Vamos para a barra orders, né? No caso ali do pedido, estou criando um pedido. Ele vai fazer primeiro um options para barra orders. Então, esse verbo HTTP foi criado lá na versão 1.1 no final da década de 90, ele serve para que a gente retorne os metadados do recurso.

**[05:52]** Então, ele acaba retornando esses headers aqui, no caso, a implementação do course, e pode retornar algumas coisas no Borrow também, se for necessário. Mas aí, o que o browser fez aqui? Ele mandou um Options primeiro, colheu essas informações, ah, está tudo certinho, então estou fazendo ali um post, o endereço está autorizado, os headers que eu vou enviar também estão autorizados, aí ele vai lá e faz o post para barra orders, então ele faz duas chamadas né o options é muito rápido, você não está retornando normalmente nada no borrow, só os headers, então nós temos essa política e aqui entra o Options.

**[06:46]** Então, o Options é utilizado no Cores, mas ele é um verbo que descreve o que pode ser feito em cima ali daquele recurso. E não somente para o Cores, muitos sistemas podem evitar que se faça uma chamada desnecessária, passando dados, usando rede, etc. Eu pergunto antes, né? Melhor perguntar se tudo está ok. Mas, de forma geral, o course também nos ajuda a trabalhar com mais segurança, porque não só o options aqui e a própria chamada que eu faço, ela pode retornar esses headers aqui. Na hora que eu estou recebendo qualquer tipo de chamada lá no meu servidor, eu posso fazer a validação dos headers, posso validar a origem.

**[07:37]** Então, a gente vai acabar exigindo que alguém passe... Ah, peraí, quem é você? É o sysum.com. Nós também podemos ter essa política aqui desses headers por endereço, então, para outro tipo, vamos supor que fosse o mobile, eu tivesse restrições de headers que possam ser utilizadas às vezes para a web web nós podemos utilizar mais redes para o mobile não dependendo também da aplicação alguns verbos eu posso não ativar enfim é é uma política que nos ajuda a ter mais segurança e ela acaba evitando até mais ataques Tem um ataque bem famoso, né, bem fácil de fazer, que é o CSRF, que quando a gente não está trabalhando com API, normalmente você acaba gerando na sessão ali um token, né, pra saber se é o site que você está aberto, ele que está enviando os dados.

**[08:43]** O CORS nos ajuda a trabalhar pra evitar esse ataque também, porque vamos supor que você tá lá no site piratão piratão.com, e aí eu tô aqui no SISUM você tá lá autenticado, bonitinho com seu token JWT e tal, então como você já tá autenticado, você tá ali dentro do mesmo navegador, o piratão dispara, ele força uma chamada HTTP, vamos pôr lá, eu quero fazer a compra, né? Quero fazer a compra, mas no nome de outro usuário, enfim, só um exemplo. Então, ele tá fazendo essa chamada da aba do piratão. Mas aí, na hora que faz essa chamada do browser, o que vai acontecer? O browser vai forçar o origin ali, né? Que vai ser o piratão e não o sysum., aí a nossa API que está bem configurada com o cores, ele pode fazer aqui o plifrite e aí ele fala, ah, peraí, não, piratão, porque ele vai mandar aqui o orange como piratão, então não vai dar certo.

**[10:00]** Mas o que acaba acontecendo com essa história aqui? Porque cores e options não são a mesma coisa, mas estão relacionados, né? Porque o options retorna os metadados e ele pode retornar ali esses headers que nos ajudam a realizar essa comunicação do cores, do que está permitido e do que não está. É feito através disso. Mas o OPTIONS não necessariamente precisa retornar esses headers. O que as pessoas acabam fazendo é, aqui em HEADERS, coloca, ah, está tudo disponível. Aqui no ORANGE, coloca sim. E aqui nos MÉTODOS, acaba listando. Os MÉTODOS não coloca asterisco, né, você coloca todos os métodos, coloca-se até o head, sei lá, você coloca tudo.

**[10:54]** Se faz essa configuração aqui do cores, e aí o options acaba entrando nisso, né, porque o options, ele deve funcionar para cada chamada. É como se você estivesse colocando uma senha no seu administrativo de admin, admin, admin 1, 2, 3, 4, 5, 6. Isso aqui é aceitável para desenvolvimento. Para que você tenha mais flexibilidade e mesmo assim dependendo de como você configura isso na aplicação, pode às vezes em produção em produção, ficar tudo aberto também, se você não tomar cuidado. Isso aqui se configura mais porque começa a dar uns errinhos lá no browser, por exemplo, e aí, ah, não, não vamos ficar perdendo tempo com isso e tal, e libera tudo. Mas isso é essencial, é crucial para que a nossa API tenha um vocábulo ali do que ela pode fazer ou não.

**[11:50]** Agora a preocupação é justamente essa e preocupação com segurança também. Então não negligencie isso, não subestime o options e o cores porque eles são muito importantes para a API. Show de bola, pessoal. Então, esclarecer dessa parte, na próxima aula nós vamos fazer uma boa implementação ali na nossa API, usando aí o options e também o cores vai ser bem interessante. Então, é isso aí, e até a próxima.

---

← [Combinação dos headers Content-Type e Accept](../m06-level-2-http-verbs/f406-m06-a15-combinacao-dos-headers-content-type-e-accept.md) · [Implementação do verbo OPTIONS e CORS](../m06-level-2-http-verbs/f406-m06-a17-implementacao-do-verbo-options-e-cors.md) →
