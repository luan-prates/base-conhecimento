---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Autenticação"
aula: 6
titulo: "Gerando um certificado RSA próprio"
duracao: "10:11"
status: transcrita
conteudo_id: 12210
video_id: "71da9d0c-795d-48ac-8b25-e0c4e6ceb26a"
temas: []
---

# Gerando um certificado RSA próprio

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Autenticação](f344-m27-autenticacao.md)

← [Usando chave pública do Keycloak no Nest](../m27-autenticacao/f344-m27-a05-usando-chave-publica-do-keycloak-no-nest.md) · [Melhorando e usando guardião na API](../m27-autenticacao/f344-m27-a07-melhorando-e-usando-guardiao-na-api.md) →

## Transcrição

**[00:00]** O Paulo das Belezas continua a nossa saga aqui no nosso CodeFix, assistindo o catálogo. Nós vamos entender nessa aula, como eu já venho falando nas últimas, que a gente não precisa ficar mexendo com o QCloak para que nós possamos continuar desenvolvendo essa aplicação. Por autenticação se dar apenas pelo JWT, não tem nenhum motivo para que eu me conecte no QCloak, que eu faça uma chamada HTTP para ele e ele permite isso, ele tem ali uma API REST administrativa, eu posso me conectar lá, criar usuários e tudo mais, não tem nenhuma necessidade de trabalhar com isso. Como é apenas o JWT, eu posso gerar um certificado qualquer nesse mesmo formato que utiliza o RS-256 e a gente consegue desenvolver, rodar os nossos testes trabalhando com a autenticação.

**[00:54]** Eu posso ter o QCloak ali de forma separada, como a gente fez rodando de vez em quando para poder avaliar alguma coisa, mas o nosso desenvolvimento também tem que ser produtivo. Então, nessa aula, eu quero mostrar aqui como criar um certificado RSA com o Node, que ele suporta fazer essa criação de forma bem simples, e como também gerar tokens. Utilizando esse certificado, nós vamos gerar dois comandos, dois scripts ali, ao rodar, a gente já vai ter o certificado ou o token, conforme a gente quer. Então, bora lá, pessoal. Eu criei esses dois arquivinhos aqui que vão ficar na raiz, que vocês podem pegar. Então, o primeiro deles vai ser a criação do certificado público e privado.

**[01:43]** Então, eu posso usar a base do crypto do Node, aí nós vamos gerar o par, o keypar, que vai ter esse certificado RSA. Então, eu passo qual é o tamanho, aí como vai ser a codificação do certificado público, que a gente vai usar o SPKI, no formato PEN, que é um formato bem comum, para o caso do privado, o PKCS8PEN também. Isso aqui é bem comum para poder gerar esse RSA. Aí, no final das contas, esse formato do certificado, ele vai acabar tendo ali muitas linhas com a codificação de um barra N, então, eu estou fazendo aqui um replace para que a gente não tenha problema na hora de usar esse certificado.

**[02:45]** Então, olha só o que vai acontecer aqui. Eu vou fazer um Node create RSA. Então, ele vai gerar para mim os dois certificados. Está vendo que ele está usando um barra N? No final de cada linha, no meio do certificado também, a gente vai ter vários barra N. A mesma coisa para o certificado público. Aí, nesse formato de certificado, fica correto de colocar ele em variável de ambiente. Tem que tomar muito cuidado como você coloca esse certificado em variável de ambiente, porque se ele tiver algo incorreto, as libs ali que vão trabalhar com esse certificado não vão conseguir entender como codificá-lo. Então, eu posso ter esse certificado que é a mesma coisa lá do RSA, do QCloak.

**[03:37]** Então, eu posso pegar aqui essa variávelzinha e colocar ele aqui. E o que eu copiei primeiro foi o privado, que eu coloquei o private key. Então, a gente copia para cá. Mas eu acho que parece que ele é um pouquinho maior do que o QCloak. E aqui vem o do público. Pronto. Está aqui, não é? Mas eu vou guardar esse certificado do QCloak se a gente quiser usar ele de alguma forma.

**[04:32]** Então, está aqui o nosso certificado. Eu posso colocar um comentário aqui. Certificado... Vou colocar QCloak public search. Agora, deixa eu tirar aqui. Eu acho que eu quebrei alguma coisa ou não. Tem essa aspas aqui no final. Então, eu vou colocar aqui QCloak. Public search. E aqui nós temos as nossas duas...

**[05:18]** Não, espera aí. Esse aqui é o do QCloak, não é? Esse aqui é o nosso, porque o do QCloak termina com QAB. Vamos só fazer uma chamada só para dar uma adição Tomei aqui. Certificado termina com... Não, espera aí. Tem coisa errada aqui. Esse aqui que eu quero que seja do QCloak. E esse aqui é o nosso que termina com... É o nosso que termina com QAB. É o nosso que termina com QAB, beleza.

**[06:09]** Isso aqui pode ficar até como referência para as nossas variáveis. Vamos colocar aqui tudo já. Se alguém quiser um certificado novo, pode se gerar. Isso aqui não vai ser usado em produção. Não pode ter risco nenhum de utilizar aqui nas nossas variáveis de exemplo. Agora, usando isso aqui, a gente vai ter o benefício justamente de conseguir gerar tokens utilizando o certificado, a parte privada. Então, eu acabei criando aqui um outro script que vai ser o GenerateToken.

**[07:04]** Ele vai usar o JSONWebToken que já está instalado na NodeModules para a gente usar o NestJSJWT. Também o .env que está instalado por conta do configmodule do Nest. Leio a variável de ambiente que está aqui em env. E depois eu vou gerar um novo token. A gente vai falar sobre isso aqui depois, mas não vamos nos importar com isso agora. Isso aqui vai ser para poder formar o payload. Mas eu passo aqui o certificado privado, aí coloco o tempo de expiração e qual é o algoritmo que seria o mínimo que se espera desse token. Então, a gente faz aqui o Node.GenerateToken.js aí ele acabou gerando esse novo token para a gente.

**[07:52]** Por que tem um console.log? Eu acho que eu devo ter feito alguma coisa em algum lugar aqui. Mas o que importa para a gente é esse token aqui. Então, vamos fazer um teste agora? Esse token tem 24 horas, posso aumentar até. Então, tem bastante tempo para poder usar. Pode trocar o token uma vez por dia. Então, pronto. Consegui acessar normalmente. Se eu não passar aqui um token só para fazer um desencargo aqui, eu não consigo acessar. Então, fica bem interessante quando a gente trabalha com essa chave privada local, que nós temos o controle, não precisa ficar rodando ali o key cloaking.

**[08:42]** Consegui gerar esses tokens ali nos testes. E isso vai acontecer muito, porque os casos de uso não vão precisar de autenticação. Mas na hora que a gente for fazer os testes end-to-end, é o lugar onde a gente vai precisar estar autenticado. E eu vou precisar gerar esses tokens ali em tempo de execução. Uma outra estratégia seria gerar um token de duração infinita e colocar em uma variável de ambiente. Enfim, a gente tem várias estratégias, mas de forma dinâmica dá mais flexibilidade. Ficou de bola, pessoal. Então, fizemos essa configuração aqui. Deixa eu só deixar uma coisa clara, que o que importa para a gente não é o formato do token import, que a gente está gerando um certificado RS256, que é o mesmo lá gerado pelo key cloaking.

**[09:36]** A gente já fez isso, mas o que vai importar para a nossa aplicação em validar esse token, após verificar que ele foi assinado lá pelo key cloaking, é o payload, porque é o payload que tem a parte de autorização. E aí não importa, a gente vai utilizar aqui o formato mínimo necessário para poder lidar com essa autorização do token. Então, a gente está emitindo aqui um token que vai estar no mesmo formato lá do key cloaking. O que interessa para a gente é isso. Vai ficar bem claro na hora que a gente terminar essa implementação. Então, vamos seguir na nossa saga, é isso aí e até a próxima.

---

← [Usando chave pública do Keycloak no Nest](../m27-autenticacao/f344-m27-a05-usando-chave-publica-do-keycloak-no-nest.md) · [Melhorando e usando guardião na API](../m27-autenticacao/f344-m27-a07-melhorando-e-usando-guardiao-na-api.md) →
