---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "API Gateway"
modulo: "Kong API Gateway"
aula: 1
titulo: "kong API Gateway"
duracao: "09:10"
status: transcrita
conteudo_id: 8279
video_id: "5eabf813-8dbc-49d7-ad0f-73b3c3ae608d"
temas: []
---

# kong API Gateway

[Full Cycle 3.0](../../00-full-cycle-3.md) › [API Gateway](../f307-api-gateway.md) › [Kong API Gateway](f307-m03-kong-api-gateway.md)

← [Código-fonte](../m02-codigo-fonte/f307-m02-a01-codigo-fonte.md) · [Subscriptions](../m03-kong-api-gateway/f307-m03-a02-subscriptions.md) →

## Transcrição

**[00:00]** Bom pessoal, agora que a gente já entendeu um pouco do como escolher o Gateway, algumas características de um API Gateway, agora a gente pode falar um pouco do Kong. Agora é o momento de a gente se aprofundar e testar a ferramenta e entender alguns conceitos da ferramenta. A primeira coisa, e bastante importante, sobre o Kong API Gateway é que ele é um Gateway Open Source. Então, o que significa que você pode usar ele em produção sem gastar com isso. Então, você vai poder colocar em seus sistemas, usar ele como API Gateway e não vai pagar porque é um modelo Open Source. Outra parada importante é que ele tem características de Micro Gateway, o que significa isso?

**[00:47]** Significa que ele não provê, por natureza, controle de ciclo de vida de API, por exemplo. Então, ele é utilizado como um API Gateway sem aquelas características avançadas como controle de API, controle de versionamento de API, controle de quem pode mexer naquela API. Então, ele não tem isso. Você consegue gerenciar ele usando alguns modelos, por exemplo, via API ou via arquivo de configuração, mas ele não gerencia o ciclo de vida na sua API. Outra parte importante do Kong API Gateway é que ele tem um deployment flexível, o que significa isso? Significa que você pode usar ele tanto na camada externa, na camada de borda da sua arquitetura, como por exemplo Edge, quanto você poderia utilizar ele internamente dentro da sua arquitetura para fazer uma segregação, segregação de contextos de negócio.

**[01:45]** Então, o deployment dele é bastante flexível e você pode usar em diversos pontos da sua arquitetura, não somente como os gateways enterprise na borda. Outra parte importante dele é que ele é pronto para a Kubernetes, então, o que isso significa? Significa que você pode usar ele em Kubernetes, o segundo módulo, a gente vai falar especificamente sobre o Kong API para a Kubernetes e ele está prontinho, já podemos rodar, já está tranquilo, tokenizado, tudo certinho. Outra parte bastante, essa é bastante importante, é que você pode estender o Kong via plugins, essa é a parte customizada do Kong, a gente vai entender em mais detalhes isso para frente, a gente vai falar um pouco mais sobre isso, mas na verdade é que você pode colocar um comportamento específico, subindo o código fonte seu, usando algumas das linguagens disponíveis de integração para o Kong, você pode estender criando um comportamento seu, por exemplo, um rate limit específico da sua empresa, você poderia subir esse código.

**[02:51]** Então, só para a gente entender um pouco como que é a stack do Kong, como é a arquitetura dele. Primeiro, como eu falei, uma das maneiras que você tem como administrar o Kong é via API de administração, então, ele tem uma PayAgent, tem uma PayRect que você pode configurar os elementos dele, que a gente vai ver daqui a pouco quais elementos você pode configurar. A segunda parte aqui é a parte de plugins, aqui existem alguns plugins prontos, lá da comunidade, alguns enterprise, mas são os plugins, são aqueles código fontes que em alguns games de enterprise, alguns chamam de policies, então, por exemplo, eu quero criar uma policy de OAuth, no Kong você vai, muito provavelmente, usar o vocabulário de deixa eu ver o plugin de OAuth, então, isso é importante.

**[03:49]** Outra parte aqui na camada dele é a parte de cluster e datastore, de novo, o Kong tem alguns modelos de deployment que você pode usar ele distribuído, usando o banco de dados, é esse módulo aqui que provê essa capacidade aos Kongs, então, você vai potencialmente ter um API Gateway, você não vai usar uma única instância, então, ele tem que ter um API para gerenciar a cluster, e é isso que ele faz, tem um API de cluster e datastore. Outra parte importante, que o Kong é feito em cima de uma espécie de framework, de library, chamado OpenREST e o Nginx, o Nginx todo mundo conhece, é um web server, a gente percebe que o Nginx tem algumas características de rodar coisas mais estáticas, em geral, a gente carrega a configuração do Nginx, via arquivo de configuração e depois para fazer reload você tem que reiniciar, nesse caso, a lib do OpenREST é uma lib que facilita algumas coisas da configuração do Nginx, permitindo fazer reload, por exemplo, de uma configuração do Nginx e também permite que você rode scripts Lua, ou modos Lua em cima do Nginx, então, o segredo do Kong é o OpenREST que provê essa capacidade de facilitar o reload da configuração do Nginx e adicionar uma camada de runtime de Lua para o Nginx, e é baseado nisso que a gente tem a arquitetura de plugins, então, todos os plugins, ou a

**[05:29]** maioria dos plugins do Kong, OpenSource e Enterprise foram criados utilizando a linguagem Lua, por quê? Porque o OpenREST provê essa capacidade, então, começa o Nginx, depois tem o OpenREST para melhorar e terminar um pouco o Nginx, depois tem o módulo de clustering e datastore, ou seja, configuração do cluster do Kong, essas APIs gerenciam isso, a arquitetura de plugins para você estender o Kong e a de administração, então, só para a gente colocar aqui o vocabulário do Kong, quando você olhar a documentação do Kong, aliás, eu recomendo muito que você olhe sempre a documentação, lá é a fonte da verdade do Kong, mas vocês vão encontrar esse tipo de nomenclatura, downstream, em geral é o cliente, a aplicação ou quem está consumindo, o fluxo do request vem aqui, descendo para dentro, downstream, em geral, é quem está consumindo aquela API, o Kong aqui é o proxy, então, aqui o proxy é o Kong, vocês vão ver muito na documentação escrito Kong proxy, e aqui é o upstream, que é seu back-end, em geral, é seu serviço que prova uma API que é protegida ou configurada via proxy para os clientes acessarem, isso é bastante importante. Aqui é um modelo de plugins que eu falei, então, os plugins aqui, por exemplo, um plugin de buscar chaves de usuários, um plugin de transformação e um plugin de monitoramento. Perceba que a gente vai estendendo o Kong, adicionando plugins, então, se a gente

**[07:14]** for aqui no Kong plugins, a gente pode procurar aqui, Kong plugins, então, a gente vai encontrar aqui todas as configurações, todos os plugins, ou se você vem de Gateway Enterprise, as policies, você vai encontrar aqui, por exemplo, Authentication, temos aqui Basic Authentication, JWT, TI Authentication, LDAP Authentication, então, são esses plugins aqui que são aqueles comportamentos, é aquela parte de ser extensível no Kong. É claro que esses plugins aqui são oferecidos pelo Kong, e é importante ressaltar que o Kong tem um modelo de licenciamento, que a gente vai falar daqui a pouco, mas os plugins são denotados aqui por Enterprise Plus, e alguns aqui, sem essa labelzinha aqui, que, na verdade, esses são os plugins open source, esse é o plugin que você pode usar sem nenhuma restrição, então, isso é importante notar que quando o plugin tem a label Enterprise Plus, normalmente está relacionado ao modelo de subscrição. Então, essa parte é bastante importante para a gente entender, aqui lembra o Downstream, o Proxy, com algumas validações, por exemplo, Validar Autenticação, Transformação e Monitorar, e o Upstream. Lembre-se sempre dessa figura, o Kong é o Proxy, com capacidade

**[08:56]** de ser extensível utilizando plugins Tula. No próximo vídeo, a gente vai ver um pouquinho das modelos de subscrições que o Kong tem, e como a gente pode escolher a melhor subscrição para a gente.

---

← [Código-fonte](../m02-codigo-fonte/f307-m02-a01-codigo-fonte.md) · [Subscriptions](../m03-kong-api-gateway/f307-m03-a02-subscriptions.md) →
