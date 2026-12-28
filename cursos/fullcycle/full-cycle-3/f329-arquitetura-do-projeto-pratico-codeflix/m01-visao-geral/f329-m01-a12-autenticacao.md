---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura do projeto prático - Codeflix"
modulo: "Visão geral"
aula: 12
titulo: "Autenticação"
duracao: "06:45"
status: transcrita
conteudo_id: 7616
video_id: "78fda0e9-2cb8-4c1e-90ad-9382196adbfa"
temas: []
---

# Autenticação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura do projeto prático - Codeflix](../f329-arquitetura-do-projeto-pratico-codeflix.md) › [Visão geral](f329-m01-visao-geral.md)

← [Dinâmica dos microsserviços](../m01-visao-geral/f329-m01-a11-dinamica-dos-microsservicos.md) · [Desenvolvimento e deploy](../m01-visao-geral/f329-m01-a13-desenvolvimento-e-deploy.md) →

## Transcrição

**[00:00]** Bom pessoal, agora a gente vai falar sobre um outro cara importante, que eu quero deixar mais claro possível aqui pra você, que é em relação à autenticação. Como você sabe, a gente vai trabalhar com o Key Cloak, então o processo de autenticação vai funcionar da seguinte forma. Imagina que eu tenho um camarada, um microserviço de assinatura, eu tenho meu Key Cloak. Então o que vai acontecer? Toda vez que eu registrar uma nova assinatura, eu vou armazenar esses dados no Key Cloak, o Key Cloak vai me retornar, opa, registrei, tá aqui no meu Key Cloak, legal? Então esse aí é um processo quando a gente tá trabalhando com autenticação. Agora, como que os microserviços, eles vão se autenticar?

**[00:46]** Até agora eu falei que eles iam usar a OpenID Connect, etc, mas como que esses caras se autenticam na realidade? Vai funcionar da seguinte forma, eu tenho o Key Cloak, eu tenho um front-end e eu tenho um back-end. Então isso pode ser tanto ali na assinatura, pode ser ali na administração do catálogo de vídeos, pode ser no próprio catálogo de vídeos ali pra gente. Então o que vai acontecer aí nesse nosso caso? O nosso front-end, ele vai fazer a autenticação no Key Cloak através do OpenID Connect, legal? Então o que que acontece? Ele vai entrar, ele vai clicar em login, vai ser redirecionado pro Key Cloak, vai entrar com usuário e senha e vai ser redirecionado de novo ali pro front-end.

**[01:33]** Aí o que que acontece? Quando ele recebe esses dados, esse redirecionamento, ele vai ter um JWT, um token, tá? E toda vez que o front-end precisar falar com o back-end, o que que vai acontecer? Ele vai passar esse token pro back-end e nesse token tem os dados de quem é o cara que tá autenticado ali naquele momento, legal? Então isso aí é um ponto importante pra gente se ligar. Aí, como que o back-end, ele sabe se o token que o front-end tá passando pra ele é válido? Então o que que vai acontecer? O back-end vai mandar esse token pro Key Cloak e vai falar, olha, recebi esse token aqui, eu queria saber se foi você mesmo que gerou, é isso mesmo?

**[02:19]** Ele fala, é, então eu dou acesso, legal? Agora, eu não sei se você percebeu que tem um problema aí, será que pra cada então requisição que o front-end fizer no back-end, o back-end vai ter que acessar o Key Cloak pra perguntar se o token é válido? Então isso aí é algo meio capcioso, é complicado, tá? Então o que que acontece aqui nesse nosso caso? Que vai ser o seguinte, a gente tem o problema dessa abordagem, a cada requisição o back-end precisa validar o JWT no Key Cloak, tá? Então como que a gente poderia melhorar esse processo e resolver um pouquinho isso aí? A gente poderia fazer da seguinte forma, eu tenho o Key Cloak, eu tenho o meu front-end, eu tenho o meu back-end.

**[03:09]** Então o front-end se autentica no Key Cloak, o front-end recebe o JWT, o front-end manda esse JWT pro back-end, mas agora aqui tá o pulo do gato, galera, por quê? Porque o que que vai acontecer é o seguinte, o Key Cloak ele tem uma chave privada que só fica dentro dele, e adivinha só, essa chave privada ele gera os tokens JWT usando essa chave privada, mas o mais bacana é que em conjunto com essa chave privada o Key Cloak ele tem também uma chave pública, e adivinha só o que ele faz? Ele compartilha essa chave pública pro nosso querido back-end, então o que que acontece?

**[03:57]** Como foi o próprio Key Cloak que gerou o token JWT através da chave privada, eu tendo a chave pública, eu consigo validar o JWT que o front-end tá me mandando agora, e saber se ele realmente foi do Key Cloak, por quê? Porque eu vou passar a chave pública nele, e se essa chave pública não corresponder à chave privada, significa que aquele token é forjado, agora se corresponder, eu sei que tá tudo ok, porque o Key Cloak que gerou aquele JWT, então eu posso fazer a autenticação daquele cara. Então nesse momento eu não preciso mais fazer com que o Key Cloak, ele precise, o Key Cloak não, o meu back-end precise acessar o meu Key Cloak o tempo inteiro, por quê?

**[04:53]** Porque a gente conseguiu validar o JWT através da chave pública, lembrando que a chave pública ela pode ficar distribuída em todos os microserviços, e se ela cair em mão de outras pessoas, também entre astros não tem problema, porque ela só vai poder validar se um token é válido ou não. O mais importante de tudo é a chave privada que tem que ser guardada, sete chaves, dentro do Key Cloak, por quê? Porque é essa chave privada que vai gerar novos tokens, então isso aí é o nosso ponto importante. Então uma vez que a assinatura foi verificada através da chave pública, eu consigo retornar a response para o nosso front-end.

**[05:39]** Então olha só que interessante galera, a partir desse momento, o meu back-end ele não precisa ficar acessando o Key Cloak o tempo inteiro, por quê? Porque ele tem uma chave para validar. Agora tem um ponto importante que você tem que levar em consideração aí, por quê? Porque toda vez que você gerar uma chave com JWT, você vai ter que colocar uma expiração nesse token. Por quê? Porque se esse token nunca expirar, ele sempre vai poder acessar no sistema. Então toda vez que o Key Cloak for gerar uma nova chave, coloque um tempo de expiração desse token, e tente colocar um tempo não muito grande, porque assim, toda hora ele vai ter que gerar uma nova chave ali para o front-end, ele vai dar um refresh token para garantir que aquela chave novinha em folha tem tempo para acessar, e se em algum momento o Key Cloak revogar aquela credencial, o cara ainda não vai ter acesso por muito tempo ali no sistema.

**[06:36]** Maravilha? Então é dessa forma que a gente vai trabalhar com autenticação de uma forma mais efetiva ali na nossa aplicação.

---

← [Dinâmica dos microsserviços](../m01-visao-geral/f329-m01-a11-dinamica-dos-microsservicos.md) · [Desenvolvimento e deploy](../m01-visao-geral/f329-m01-a13-desenvolvimento-e-deploy.md) →
