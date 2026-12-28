---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "API Gateway"
modulo: "Kong API Gateway"
aula: 12
titulo: "Consumers"
duracao: "06:39"
status: transcrita
conteudo_id: 8397
video_id: "ae21da10-d150-4f7a-9b6b-47e94a3da835"
temas: []
---

# Consumers

[Full Cycle 3.0](../../00-full-cycle-3.md) › [API Gateway](../f307-api-gateway.md) › [Kong API Gateway](f307-m03-kong-api-gateway.md)

← [Response tranformer](../m03-kong-api-gateway/f307-m03-a11-response-tranformer.md) · [Basic auth](../m03-kong-api-gateway/f307-m03-a13-basic-auth.md) →

## Transcrição

**[00:00]** Bom pessoal, na aula anterior a gente viu a configuração de plugin, a gente viu várias configurações sobre plugin, a gente viu o heat limit, a gente viu o correlation ID, a gente viu o transformation e agora para os novos plugins que a gente vai configurar a gente precisa introduzir um novo conceito, um conceito que o Google chama de consumers. E o que é consumer? Se apresenta na verdade um consumidor, que pode ser um usuário ou um serviço da sua API. Lembra o Conga é uma API Gateway, mas para você controlar, fazer controle de acesso em geral você precisa de um ator, esse ator pode ser um usuário ou um serviço. E esse ator, em geral no Conga, os consumers, eles são utilizados para aplicar o plugin de segurança.

**[00:50]** Então, nos próximos passos a gente vai fazer configuração de plugin de segurança, mas para isso a gente precisa ter alguns consumidores, que são as pessoas que vão consumir. Lembra lá naquela figura, na figura do serviço, a gente tem o downstream, o proxy e o upstream. O upstream é o nosso back-end, o proxy é o Conga e o downstream é a nossa aplicação ou o usuário final da nossa API, desculpe, não é da aplicação, é da API. Então o downstream, em geral, são as pessoas que vão querer consumir a nossa aplicação. Então, do mesmo jeito que o Conga tem um serviço, uma rota e a configuração do plugin, ele também tem uma entidade consumidora.

**[01:45]** Então a gente vai lá, se a gente olhar aqui no Conga, no painel administrativo lá, a gente tem aqui o consumer. No meu caso, eu não tenho nada, nenhum consumidor, a gente não cadastrou isso. Então ele até fala que o consumidor é o objeto que representa o consumidor ou o user da API. Então, uma aplicação ou um usuário. A gente vai criar aqui dois consumidores, um usuário final e a outra que a gente vai utilizar para a nossa aplicação. Então, eu venho aqui no Conga, nos consumers e clico aqui no Create Consumer. Eu vou criar aqui um usuário para mim, eu não vou colocar nenhum username e eu não quero também colocar nenhuma tag, não poderia, ah, eu vou colocar user, uma tag user.

**[02:37]** Então eu vou submeter um consumidor. Então eu criei ele aqui, ele não tem nenhum, nada, e eu vou criar um outro consumidor que eu vou utilizar para a minha app, de, por exemplo, de aposta, para eu ter uma API de aposta, eu vou criar um usuário para o meu mobile, por exemplo, para a minha aplicação mobile. Então eu vou colocar aqui, eu vou colocar aqui uma tag app, para falar que isso aqui é uma app, não é um usuário, e vou fazer a criação desse consumidor. Beleza, então eu criei dois consumidores. Em geral, você vai querer colocar alguma configuração aqui relacionada ao password, por exemplo.

**[03:23]** Eu vou vir aqui, daí eu estou na telinha de consumers, eu seleciono o usuário aqui e vou fazer a configuração de um arquidencial do meu usuário, o Cloud ED. Então, consumidor é uma coisa, credencial é outra. Então eu vou lá, eu vou falar, ah, bom, eu vou fazer uma configuração basic de usuário, então eu vou lá, coloco um create credentials, o meu username, vou colocar o mesmo nome lá e vou colocar um password admin, então eu vou criar uma credencial do consumidor Cloud ED com username, Cloud ED password admin, e vou fazer a configuração aqui, e fiz lá a credencial relacionada ao meu consumidor.

**[04:10]** No app de apostas, eu também vou criar uma credencial, mas essa é de API Key, porque essa é a minha app e a gente vai usar em outro plugin, onde a gente vai fazer a configuração do plugin de Key, então eu cliquei aqui, vi em consumidor, criei o usuário, esse aqui não é o usuário, esse aqui é uma app, eu vou colocar uma credencial, vou colocar uma API Key, vou criar uma API Key aqui, e eu posso não colocar o valor que o Cong vai gerar para mim, então, beleza, eu criei uma API Key para eu habilitar no plugin de segurança mais para frente. Então veja como é simples eu gerenciar o consumidor dentro do Cong API Gateway. Lembrando que nesse caso, meu controle de usuários está dentro do meu API Gateway, e em alguns casos isso pode não ser o recomendado, por exemplo, ah, Cloud, mas eu tenho uma implementação de OpenID Connect dentro da minha empresa, é melhor você utilizar o OpenID Connect.

**[05:13]** Em alguns casos, é sempre recomendado você ter esse repositório central de controle de apps e de controle de usuários, por exemplo, usando o OpenID Connect, você tem um servidor chamado IDP, que é Identity Provider, que ele provê todas as credenciais para a sua empresa, e em alguns casos é recomendado que você tenha esse IDP central, mas se a sua empresa não tem esse IDP central, o Cong fornece o suporte inicial para você ter consumidores do API Gateway dentro do Cong API Gateway. Lembrando que, em geral, isso pode não ser uma boa prática, porque você causa lock-in com a ferramenta Cong e tudo mais, mas se você não tem um IDP na sua empresa corporativa, você pode dançar a mão de usar esses controles iniciais do Cong API Gateway, mas lembre que você vai, em algum momento, talvez, quando o seu ecossistema de API cresça, você precise de um controle central.

**[06:19]** Então, nesse vídeo, a gente fez a criação de dois consumidores, a gente vai usar eles daqui a pouco, então é bem simples utilizar o Cong API Gateway para gerenciar esses consumidores, então na próxima aula a gente vai ver como a gente utiliza o plugin de Basic Authentication apontando para esses consumidores. Então, até lá.

---

← [Response tranformer](../m03-kong-api-gateway/f307-m03-a11-response-tranformer.md) · [Basic auth](../m03-kong-api-gateway/f307-m03-a13-basic-auth.md) →
