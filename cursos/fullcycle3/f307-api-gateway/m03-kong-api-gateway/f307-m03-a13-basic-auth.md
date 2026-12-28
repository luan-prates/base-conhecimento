---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "API Gateway"
modulo: "Kong API Gateway"
aula: 13
titulo: "Basic auth"
duracao: "06:16"
status: transcrita
conteudo_id: 8398
video_id: "aa559444-d535-4f41-955c-86d110eee972"
temas: []
---

# Basic auth

[Full Cycle 3.0](../../00-full-cycle-3.md) › [API Gateway](../f307-api-gateway.md) › [Kong API Gateway](f307-m03-kong-api-gateway.md)

← [Consumers](../m03-kong-api-gateway/f307-m03-a12-consumers.md) · [Key authentication](../m03-kong-api-gateway/f307-m03-a14-key-authentication.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo passado a gente viu como fazer a configuração de um consumidor para a nossa aplicação e agora que a gente sabe o que é um consumidor, a gente vai fazer uma... vamos começar a mexer com segurança no API Gauge. Então, a primeira coisa que a gente vai fazer, a gente vai utilizar o plugin de aquele plugin que você envia no header, o cabeçalho authorization, utilizando a palavra BASIC, basicamente uma string encoded de usuário dois pontos password. A gente vai ver como fazer isso e como aplicar isso dentro do Cong API Gauge. Então, esse modelo é um modelo bastante inicial de autenticação, mas que se você não tem nada de autenticação, isso já ajuda. Mas lembra que esse é o princípio, é o início de quando você trabalha com autenticação de API. Bastante início é ali.

**[01:00]** Pode ser um nível bem baixinho ali de segurança, mas que já é alguma coisa se você não tem nada. Então, basicamente o Authentication vai olhar os consumidores do Cong API Gauge e vai tentar fazer o match com as tendenciais que você está enviando no SQL HTTP. Então, a gente está aqui na página do Basic Authentication, a gente está vendo aqui configuração, referência e como fazer a configuração. Vamos dar uma olhada aqui, é feito pelo Cong também, ele está em categoria Authentication, ele está na versão 2.8.x para a gente. Então, é isso que a gente precisa. Tem algumas informações aqui, você pode criar um consumo e como usar ele. Então, uma vez que a gente tem os nossos consumidores, agora a gente vai usar uma autenticação Basic Auth de usuário. Então, a gente vai usar o username claudioed. Beleza? Vamos lá no meu serviço, tem aqui o BEX, plug-ins, não tenho nenhum plug-in de autenticação. Então, se vocês olharem aqui, eu não estou enviando autorization, não estou enviando e estou recebendo 201 aqui, está tudo certo. Vamos lá fazer a configuração do Basic Auth. Eu não vou querer informar isso aqui, eu também não e vou querer para não esconder a credência. Lembrando que ele vai usar o nosso código de dados do Cong.

**[02:23]** Então, eu adicionei o plug-in aqui, pronto. Uma configuração bastante simples, eu não preciso usar nenhum parâmetro, porque ele vai olhar o meu usuário, meus consumidores. Então, Basic Auth está aqui ligado. Então, se eu tentar fazer o inverso e eu não enviar o header de autorization, olha o que acontece comigo. Eu estou tomando 401 aqui, que é não estou autorizado a ver isso. Por quê? Porque, lembra, eu coloquei segurança e uma das principais funcionalidades que a gente quer do API Gateway é colocar segurança. No nosso caso, a gente está começando do nível mais baixo lá, que é o Basic, beleza? Quando a gente pensa em usuário final, esse é o modelo mais básico, porque se a gente for olhar, se eu pegar esse authorization aqui, vamos pegar, eu fiz encoded.

**[03:15]** Lembra, quando você está usando o Basic Authentication, existe um padrão para você enviar a requisição, que basicamente, essa requisição, vamos dar uma olhada aqui, basic64, encode, só para propósitos de interpretação melhor. Se eu ver aqui, esse é o padrão, usuário 2.senha. Então, se a gente olhar aqui, usuário 2.senha, I think eu estou mandando lá. Qual que é o problema disso? Se algum atacante tiver acesso a esse header, ele sabe a minha senha, e não é muito adequado isso, não é muito o que a gente gostaria. Então, por isso, esse é um modelo bem básico de segurança.

**[04:01]** Então, eu vou lá, ainda estou tomando o 401, porque eu não estou enviando o header authorization. Agora, eu vou enviar o header authorization, então se a gente for ver aqui, beleza, legal, eu consegui autenticar a minha aplicação, já estou recebendo o 301, como criado, então a minha aplicação está entendendo, o API Gateway lá, o meu Kong API Gateway, entendeu que esse é um usuário válido, e que tudo está certo, então eu posso deixar a requisição. Se eu trocar aqui, vai mudar a senha, e daí eu já vou tomar o authorization, porque o Kong interpretou que esse não é uma credencial válida, porque eu coloquei um aqui, se eu colocar de novo aqui, outro um aqui, eu não vou poder, vou tomar um authorization, se eu apagar os uns aqui que eu coloquei, e fazer isso daqui, agora chegou o rate limit, o rate limit está funcionando também, então veja como que eu já consegui colocar o rate limit, já tenho a autenticação mesmo que básica, já tenho os headers de 3, enfim, olha que legal, eu consegui fazer com poucos cliques aqui, entendendo os plugins, a gente já fez um esquema de API legalzinho já, já é um básico já, então o Basic Authentication, ele ajuda você a trabalhar com essas configurações de usuário e password, utilizando o modelo Basic. Bom pessoal, é isso que a gente tinha para falar do plugin Basic, lembrando sempre, eu volto a falar, esse é um modelo bem básico de segurança, atualmente não se utiliza mais, isso não é uma boa prática, atualmente se utiliza o Auth, ou o

**[05:43]** Branding Connect, para proteger suas APIs, justamente porque daí você manda um token e você não manda mais usuário, sem assim como o Basic Auth, a gente vai ver isso, como fazer isso daqui a pouco, mas por agora é bom você entender esse modelo, porque em alguns casos de uso, isso pode te ajudar, mesmo que seja uma autenticação inicial. Então pessoal, na próxima aula a gente vai ver um pouquinho de como habilitar segurança utilizando chaves de API e fazer essas configurações. Então, até lá pessoal.

---

← [Consumers](../m03-kong-api-gateway/f307-m03-a12-consumers.md) · [Key authentication](../m03-kong-api-gateway/f307-m03-a14-key-authentication.md) →
