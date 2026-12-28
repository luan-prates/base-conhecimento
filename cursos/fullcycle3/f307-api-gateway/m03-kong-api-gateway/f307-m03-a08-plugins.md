---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "API Gateway"
modulo: "Kong API Gateway"
aula: 8
titulo: "Plugins"
duracao: "07:11"
status: transcrita
conteudo_id: 8393
video_id: "917a8f92-f4cb-4b16-97a9-c64850d614fa"
temas: []
---

# Plugins

[Full Cycle 3.0](../../00-full-cycle-3.md) › [API Gateway](../f307-api-gateway.md) › [Kong API Gateway](f307-m03-kong-api-gateway.md)

← [Rotas](../m03-kong-api-gateway/f307-m03-a07-rotas.md) · [Correlation id](../m03-kong-api-gateway/f307-m03-a09-correlation-id.md) →

## Transcrição

**[00:00]** Bom pessoal, na aula anterior a gente viu um pouco sobre portas, é uma maneira legal de configurar as entradas dos seus serviços, mapear endpoints e tudo mais. Nessa aula a gente vai ver um pouquinho sobre plugins, vamos entender um pouco o que são plugins. Vamos lá. Então, o plugin nada mais é do que um pedaço, entre aspas, de código que pode ser executado através de um ciclo de vida de requisição HTTP. O que significa isso? Lembra que a gente quer colocar algumas características não funcionais em um API Gateway. A gente quer colocar, por exemplo, rate limiting ou qualquer outra política de segurança, política de login.

**[00:46]** Então, é um código que precisa rodar. No caso do Pong, em alguns outros APIs Gateway, você pode encontrar isso como policies, essa oportunidade de você rodar um pedaço dentro de um código de HTTP. Você pode encontrar como policies, mas no caso do Pong é chamado de plugins. Então, esses plugins nada mais é do que um código que você coloca lá e executa alguma função. No caso do Pong, ele tem alguns plugins já montados pela própria equipe do Pong, pela própria empresa Pong, e a gente vai ver alguns deles aqui. Mas a ideia principal é, lembra, o plugin é um pedaço de código que eu quero que execute dentro da minha requisição HTTP, tanto na fase do request, de montar o request, quanto na fase do response.

**[01:40]** Isso é bem importante. Outra coisa importante para você entender é que existem, a gente não precisa se aprofundar aqui, a gente vai usar o Pong mais como usuário final, pessoa que desenvolve o API, mas é importante que você saiba algumas ordens de fases que o plugin executa, que os plugins são executados. Então, por exemplo, você tem a fase de inicialização do plugin, uma fase de rewrite, uma fase de conteúdo e a fase de logo. É importante você saber que nessas fases macro, existem outras pequenas fases que estão executadas dentro do fluxo de vida de um request. Entenda como se fosse um fluxo mesmo.

**[02:26]** Então, primeiro o plugin inicializa, se conecta lá no runtime do Pong, depois ele faz algumas configurações, coloca SSL, depois em algum momento você tem a fase de access, que é poder validar alguma coisa ou reescrever alguma coisa no request, depois você tem a fase de conteúdo que você manipula, o conteúdo da requisição e por último você tem a fase de log. É importante você saber que os plugins, em geral, atuam em uma fase ou alguns plugins atuam em mais de uma fase. Mas é importante ter na sua cabeça que existe uma ordem de execução das coisas dentro do plugin, dentro do Pong, que são as fases, e o plugin atua em uma ou mais fases específicas.

**[03:17]** Então, uma parte importante também que a gente pode utilizar é que os plugins podem ser configurados tanto nas rotas dos serviços, nos consumers e ainda globalmente. E é importante lembrar que existe uma precedência de configuração. Por exemplo, se você fizer uma configuração na rota, a rota é o menor nível de configuração. Ele vai sobrescrever a que está no serviço, que potencialmente pode sobrescrever o que está no consumer e que potencialmente pode escrever o que está em global. Existe uma precedência de configuração. Em geral, é rota, serviço, consumer e global. Então, quanto menor o nível, ele aplica a configuração.

**[04:04]** Se não tiver, ele sobe para o nível de cima e assim vai. Então, há uma precedência na configuração. Tenho aqui o link para vocês consultarem. Eu sugiro que vocês barem isso nos favoritos, porque em algum momento vocês vão precisar. Então, um plugin eu posso colocar um pedaço que pode estar em uma rota específica, quanto no serviço, no consumidor e no global. Por que em uma rota específica? Pode ser que eu, por exemplo, queira colocar a autenticação somente em uma rota descrita, num post, por exemplo. Então, por isso o Kong oferece essa configuração. Porém, por exemplo, em outro cenário, eu gostaria que tivesse métrica no meu serviço. Eu não vou colocar para o bot. Eu não quero fazer essa configuração para o bot. Eu vou colocar para o serviço, porque é meio que global do serviço.

**[04:51]** E, por exemplo, eu poderia colocar, eu quero o log para qualquer rota e qualquer serviço. Então, eu coloco o global. Isso é bem importante, porque você pode fazer essas jogadinhas de global, serviço, rota e consumidor. Só uma parte importante, o consumidor, para você configurar o plugin do consumidor, em geral ele tem que estar autenticado, porque ele tem que passar por aquela fase de identificar o consumidor. Então, a gente vai ver também daqui a pouco o que é o consumidor. Você pode, e essa é uma maneira, e essa é uma parte bem importante do Kong, que ele permite que ele seja extensível. Você estende as funcionalidades do Kong Application utilizando, fazendo e criando plugins.

**[05:39]** E você pode escrever plugins utilizando algumas linguagens, como é Lua, JavaScript e Golang. Lembrando que o suporte, em geral, é bem maior para Lua, porque o Kong foi feito em cima do Open REST, que foi codificado em Lua. Então, em geral, as funcionamentos de Lua são mais maduras. Mas também você pode escrever, ele tem um PDK chamado Plugin Development, e JavaScript e Golang. E você pode usar essas duas linguagens e fazer o seu plugin. O Kong Application também possui alguns plugins de comunidade. Então, por exemplo, existe o plugin de OpenID OpenSource.

**[06:27]** E você pode instalar na versão Community e usar ele de maneira de boa, usando o licenciamento dele, a parte B2. Então, você pode utilizar sem nenhum problema. Então, isso, na verdade, é o que é plugin. Então, isso é importante, porque nos próximos vídeos, a gente vai configurar alguns plugins. Então, é importante que a gente entenda o que é um plugin. E lembre-se, a macro IDE do plugin é um pedaço de código que você vai executar dentro do conjunto de requisição. No próximo vídeo, a gente vai configurar o nosso primeiro plugin. A gente vai configurar o Relation ID. E vamos ver qual vai ser o efeito dessa configuração no nosso request. Então, até lá, pessoal.

---

← [Rotas](../m03-kong-api-gateway/f307-m03-a07-rotas.md) · [Correlation id](../m03-kong-api-gateway/f307-m03-a09-correlation-id.md) →
