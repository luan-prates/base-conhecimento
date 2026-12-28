---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Autenticação"
aula: 7
titulo: "Melhorando e usando guardião na API"
duracao: "11:08"
status: transcrita
conteudo_id: 12211
video_id: "5479f57e-c3ca-474e-bb73-ddad5a6da184"
temas: []
---

# Melhorando e usando guardião na API

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Autenticação](f344-m27-autenticacao.md)

← [Gerando um certificado RSA próprio](../m27-autenticacao/f344-m27-a06-gerando-um-certificado-rsa-proprio.md) · [Criando permissão administrativa no Keycloak](../m27-autenticacao/f344-m27-a08-criando-permissao-administrativa-no-keycloak.md) →

## Transcrição

**[00:00]** Salve das belezas. Continuamos aqui com o nosso code FAPE do catálogo. Nessa aula, eu quero melhorar um pouco a lógica do Alphiguard para que ele consiga... Na verdade, ele já está pronto, só a questão de como a gente captura o Bearer Token. E aí, a gente vai ter mais segurança para... Se o formato do header authorization for passado totalmente atrapalhado, a gente não tem uma surpresa ali e consiga retornar, de fato, o 401. Porque quanto mais a gente conseguir retornar esse cara, vai ser melhor. Então, vamos aqui para o VS Code. A mudança que eu fiz foi, primeiro, em relação ao contexto, a mesma coisa lá do filter.

**[00:50]** A gente só vai usar isso em HTTP. É até legal, até seguro colocar isso aqui, que se eu estiver utilizando esse Alphiguard, às vezes, em um lugar que o contexto da execução não é HTTP, ele vai passar direto. E, às vezes, acontece um cenário assim, por exemplo... Posso estar utilizando alguma coisa do NEST, um consumidor do Kafka. A gente usaria a base do próprio NEST. Aí, eu criaria aqui um consumer e tudo mais, dentro de um próprio controller HTTP.

**[01:35]** Muita gente fazia assim com o NEST. Aí, eu posso ter um guardião de autenticação aqui em cima desse consumidor. O contexto aqui é Kafka, mas os outros vão ser HTTP. Mas aí, o Alphiguard acaba incidindo ali sobre aquele consumidor. Então, dessa forma aqui, a gente faz o skip. Então, chegou ali a mensagem do Kafka, não tem que fazer essa autenticação. Então, ela torna mais seguro. Outra coisa também que eu acabei fazendo foi em relação... A extração do token ali do header authorization. Então, eu criei um método, é melhor. Fica até mais fácil para poder testar.

**[02:21]** Eu passo a request do Express. Aí, eu verifico se eu tenho authorization, porque ele pode não ser passado. Então, isso aqui pode ter um undefined. Mas se ele tiver alguma coisa, eu vou tentar fazer o split, mas também ele pode ter um undefined. Se eu tiver um undefined, vou ter um array vazio. E aí, eu coloco aqui o type e o token. Aí, no final das contas, se eu tiver um type igual a bearer, você retorna um token, se não, um undefined. E esse undefined aqui vai acabar retornando um 401. Então, isso aqui melhora a nossa lógica. Vamos só brincar com isso aqui. A gente tem a API já rodando.

**[03:09]** Meu token de 24 horas já está criado. Se quiser criar um novo, é só fazer um generate token. Aí, eu faço uma requisição. Na verdade, eu perdi meu token. Eu poderia colocar, inclusive, em uma variável. Vamos fazer aqui. Vou gerar um novo token. Aí, eu posso colocar ele aqui em uma variável. Coloca três hashtags. Token. Vou colocar JWT token.

**[03:58]** Daria para ter o endpoint ali também, né? Beleza. Então, aqui a gente passa o token. E vamos fazer a request depois que eu rodar o meu servidor. Se não, não vai ter jeito. Será que ele identificou o token certinho aqui? Vamos ver. Beleza. Vamos fazer aqui um request para ver como ele pegou esse token. Ah, tá. Detalhe de não usar as aspas aqui.

**[04:46]** É importante. Às vezes, eu me pego com muitos erros esquecendo. Eu sempre tenho esse pensamento de programação de envolver o string com aspas, para ela ter um começo e ter um fim. Então, já deu certo aqui. Agora, vamos pegar o módulo de autenticação. E ele está chiando aqui comigo por conta de quê? O algoritmo aqui tem que ser... Vamos colocar um sn para ver se ele para de chiar aqui. Aqui está correto o que a gente está passando. Eu deixei a configuração antiga, se vocês quiserem brincar com ela.

**[05:33]** E agora, vamos usar isso pela primeira vez num endpoint que nós temos aqui do CodeFlix. Para a gente poder utilizar isso aqui, nesse caso, vale a pena tornar o que eu tenho nesse módulo global. Então, agora o meu ALFguard, ele está acessível em qualquer lugar no meu projeto. Ele vai ser um serviço shared, que eu posso chegar agora no meu controller de categoria e colocar aqui um ALFguard.

**[06:20]** Vou passar ALFguard como serviço, porque ele tem dependência, não posso fazer um nil. Então, aqui eu estou protegendo todas as minhas rotas. E aí, a gente vê aqui um pouco de como isso é organizado utilizando-se de metodologias como Clean Architecture. Eu deveria colocar autenticação dentro do meu caso de uso? Não. Seu caso de uso parte do pressuposto que quem está tendo acesso a ele, está devidamente autorizado. Não é da alçada, não faça essa mistura, porque senão nós estamos tendo aí uma mistura de conceitos que vai acabar trazendo muitas responsabilidades para o seu caso de uso, fazendo a sua aplicação se perder.

**[07:14]** Não é responsabilidade do caso de uso. Ah, mas e se eu precisar do usuário? Se você precisar do usuário, sabe o que você faz? Você passa ele no seu input aqui. No máximo, numa situação muito específica, você poderia acessar o serviço de autenticação para poder pegar esse usuário. Desde que esse serviço não fique ligado necessariamente ao HTTP, porque eu posso ter várias formas de autenticar o usuário, mas quanto menos você livrar seus casos de uso dessa questão de autenticação, vai ser melhor. E agora a gente consegue pegar aqui o usuário se a gente quiser. Vamos primeiro...

**[08:04]** pegar esse token aqui. Agora, como esse arquivo está um pouquinho grande, eu não sei se eu jogo esse token lá pra cima também, mas agora se eu tentar fazer aqui um GET das categorias, eu preciso tornar isso aqui global. O JWTCS também deu um erro ali. Então aqui também vai ser global. Beleza. Ele ainda está cheando comigo? Vamos fazer aqui a delimitação do que eu quero.

**[08:58]** Na verdade, não está certo aqui, porque eu tenho que fazer aqui um EXPORTES do ALFGUARD. O ALFCESS também poderia ser exposto, né? Esse é o que eu acabei não fazendo. Vamos colocar aqui um GET. Ele vai ficar cheando ainda por conta... ...JWTCS. Então eu vou voltar pra cá. Esse global que eu coloquei aqui não tem sentido. Ele é usado aqui também.

**[09:51]** Na verdade, o global que importa vai ser esse aqui de fora. Pra ele ser global. Aí, vamos voltar pra cá. Agora sim. Então, a configuração aqui agora pra isso funcionar, o serviço do JWT precisa ser global, e o nosso ALFGUARD precisa estar exposto, pra gente possa utilizá-lo. Na verdade, eu acho que ele até funciona sem estar exposto. Funciona. Então agora, a gente vai ter que passar sempre em todos os endpoints de categoria.

**[10:37]** Vamos colocar aqui AUTHORIZATION, BEARER, mais TOKEN. Se ele for definido lá embaixo, ele vai aceitar aqui. Ah, deu certinho. Então eu já estou com a minha autenticação pronta, simples. Agora é só colocar isso aqui em todo o controller, que eu já estou devidamente protegido com o meu guardião de autenticação. Então pessoal, vamos seguir a nossa saga, é isso aí, e até a próxima.

---

← [Gerando um certificado RSA próprio](../m27-autenticacao/f344-m27-a06-gerando-um-certificado-rsa-proprio.md) · [Criando permissão administrativa no Keycloak](../m27-autenticacao/f344-m27-a08-criando-permissao-administrativa-no-keycloak.md) →
