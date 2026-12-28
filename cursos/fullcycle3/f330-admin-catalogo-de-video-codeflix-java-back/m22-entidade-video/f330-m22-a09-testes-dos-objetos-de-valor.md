---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Entidade Video"
aula: 9
titulo: "Testes dos objetos de valor"
duracao: "09:50"
status: transcrita
conteudo_id: 9376
video_id: "ad1d2fc3-afc5-4664-94d1-1027be5c0c58"
temas: []
---

# Testes dos objetos de valor

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Entidade Video](f330-m22-entidade-video.md)

← [Implementando o comportamento de update do video](../m22-entidade-video/f330-m22-a08-implementando-o-comportamento-de-update-do-video.md) · [Criar a interface do gateway de video](../m22-entidade-video/f330-m22-a10-criar-a-interface-do-gateway-de-video.md) →

## Transcrição

**[00:00]** Olá! Sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer os testes de outras classes de objetos de valor que a gente andou criando por aí e que são importantes de testar também de certa forma. Como é a primeira vez que a gente está fazendo algo mais rico do ponto de vista do domínio, então a gente tem a classe do áudio-vídeo-mídia e imagimídia, seria legal a gente também testar esses caras. Então, bora lá! Eu vou criar aqui dentro dos testes do pacote de vídeo, vamos criar um novo cara que é o melhor. Para ser mais fácil, deixa eu copiar esse cara aqui.

**[00:47]** Vira aqui, create a test file, ele já vai criar lá onde eu quero, imagimídia a mesma coisa, perfeito. Eu vou colapsar para a gente focar aqui no centro da tela e fazer os nossos testes. Vamos começar com o imagimídia teste. Test public void given valid params when calls new image should return instance. Vamos lá!

**[01:57]** New location barra images barra alguma coisa. Vamos colocar BC vai. When imagimidia.if expected checksum, expected name, expected location, final var, actual image. Perfeito! Assert not null, e aí vamos para os asserts equals da vida, então expected checksum to be actual checksum. Checksum, name, expected location, então esse aqui é name, location, perfeito.

**[02:52]** Além desse teste, é legal a gente testar o equals, então given to medias when calls equals should return true, equals to images with same location, checksum, and location when calls equals should return true. Então, vamos fazer o seguinte, vamos criar duas imagens aqui, imagem 1 e imagem 2. A 1, checksum vai ser o mesmo, location o mesmo, a única coisa vai ser o name que vai variar.

**[03:49]** Então o nome desse é random, e o nome desse vai ser simple. When, então, vamos tirar o when de vez aqui e vamos direto para o demo. Assert equals expected checksum, na verdade nem é checksum, é image 1, image 2. E aí vamos usar um assert false, image 1 igual a image 2. Ou seja, com base no equals, que ele compara o checksum e o location, eles vão ser a mesma coisa.

**[04:41]** Mas eles não são a mesma referência de objeto, claro? Perfeito. E o último teste é o teste de instância, então given invalid params when calls with should return error. Então esse cara a gente vai fazer um teste mais simplista mesmo, só para garantir o que é obrigatório e o que não é. Então vamos lá, assert false, no pointer exception.class, e aí a instanciação aqui.

**[05:28]** Então deixa eu quebrar uma linha para que vocês possam ver melhor. Então, ou seja, vamos primeiro testar o primeiro parâmetro e passar no que acontece, barra images. Depois a gente testa o segundo, então passando o checksum abc e o nome nulo, e agora abc e o location nulo. Deve já retornar 1 no pointer. Vamos rodar todos os testes, e excelente, todos os testes passaram aqui. Agora eu vou copiar e colar esses 3 testes aqui e vou passar aqui para o áudio e vídeo, porque vai ser muito parecido.

**[06:18]** O que muda agora são os propriedades que a gente seta. Então, áudio, vídeo, checksum, name, agora aqui é raw location, encoded location e status. Então, media, status como png, encoded location, vamos por aqui, encoded. Beleza, áudio, vídeo, media. O if, checksum, expected raw location, expected encoded location, expected status. E aí vou mudar o nome aqui de actual media para actual video.

**[07:09]** Expected raw location igual a raw location, expected encoded location igual a encoded location, e expected status igual a status. Beleza, então vou até rodar esse teste, a gente já verifica. Perfeito, então esse teste nada mais é que pegar todas as propriedades e setar aqui no if. O de baixo, comparando se eles são iguais ou não, então vamos fazer a mesma coisa aqui. Checksum e raw location.

**[07:54]** Então aqui o nome vai ser random, raw location, e o encoded e o status vai ser um qualquer. Esse cara não importa muito pra gente, simple. O que importa é o checksum e o raw location também, perfeito. E agora o teste de if two videos, agora o teste dos parâmetros inválidos. Então checksum, random, raw location, videos.

**[08:43]** Além do raw, ele precisa deste e precisa deste aqui. Beleza, deixa eu copiar todos pra cá e a gente vai mudando um por um porque vai precisar de mais. Vai precisar de cinco aqui porque são cinco parâmetros. Então quando o primeiro for nulo, checksum, ele vai retornar porque não pode. Depois quando tiver checksum, mas o nome for nulo, ele vai retornar porque não pode. Depois quando o raw location for nulo, não pode. Agora quando esse cara for nulo, não pode. Quando esse cara for nulo, também não pode. Perfeito, vamos rodar todos os testes aqui.

**[09:33]** Excelente, então já estamos cobrindo toda a nossa classe aqui também. Bom, é isso, espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Implementando o comportamento de update do video](../m22-entidade-video/f330-m22-a08-implementando-o-comportamento-de-update-do-video.md) · [Criar a interface do gateway de video](../m22-entidade-video/f330-m22-a10-criar-a-interface-do-gateway-de-video.md) →
