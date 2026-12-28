---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Introdução aos modelos de autorização"
aula: 1
titulo: "Introdução aos modelos de autorização"
duracao: "05:56"
status: transcrita
conteudo_id: 15781
video_id: "5089992f-63e5-4a21-9021-89889de4a2da"
temas: []
---

# Introdução aos modelos de autorização

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Introdução aos modelos de autorização](f428-m07-introducao-aos-modelos-de-autorizacao.md)

← [Vantagens e desvantagens ao usar cookies](../m06-jwt-em-clientes-frontend/f428-m06-a14-vantagens-e-desvantagens-ao-usar-cookies.md) · [O que é RBAC](../m07-introducao-aos-modelos-de-autorizacao/f428-m07-a02-o-que-e-rbac.md) →

## Transcrição

**[00:00]** Vamos começar um outro pilar aqui do curso, que é a parte de autorização. Então, nós vamos começar falando sobre a teoria. Daqui a pouco eu vou falar sobre esses pontos que estão aqui na tela. E depois nós vamos ter a parte prática. Quando nós estamos falando de autorização, nós temos um pré-requisito que já foi estabelecido aqui no curso. Eu preciso estar autenticado para que eu possa autorizar, preciso ter a identidade estabelecida. E eu posso autorizar usuários ou sistemas a acessarem determinadas funcionalidades em sistemas. Mas a autorização não se limita somente a sistemas como a gente tem essa visão ali de um sistema web que está sendo executado.

**[00:48]** Você tem autorização agora aí no seu sistema operacional, em determinada área, em pastas do seu sistema operacional, você não tem autorização para escrever nessas pastas ou talvez até para ler arquivos. Então, isso entra nesse assunto também. Então, circula completamente qualquer tipo de sistema, seja o seu sistema operacional, um sistema desktop ou um sistema web. Uma autorização poderia se resumir apenas em vários ifs que nós espalhamos por meio do código para verificar se o usuário tem a permissão ou não. Mas nós devemos entender primeiramente a autorização não como algo tecnológico, mas como algo de negócio. Porque quando eu estou definindo essas regras do que o usuário e os sistemas podem fazer ou não, primeiro isso parte de uma decisão gerencial, que vai acabar se resultando numa implementação tecnológica.

**[01:52]** Quando eu falo que somente gerentes podem aprovar empréstimos no valor de 100 mil reais ou mais, aí já está embutido uma autorização. Porque no momento de aprovar esses empréstimos, então, eu vou ter uma regra que vai ter que verificar se o usuário é um gerente. Então, primeiramente, nós vamos ter essas decisões feitas através da gestão dos departamentos, e vou ter uma lista dessas permissões, do que o usuário pode fazer ou não, e aí vai ter a parte de implementação. Mas mesmo assim, partindo de uma decisão de negócio, a implementação é muito importante, porque dependendo da forma que você faz, você pode tornar a implementação mais burocrática e menos sustentável para que ela suporte as mudanças ao longo do tempo.

**[02:55]** E com certeza vão acontecer mudanças. lá atrás, porque uma implementação mal feita, no caso de uma autorização, pode degradar não somente a autorização e trazer insegurança para a aplicação, mas ela pode atrapalhar o core business do negócio. Porque dependendo de como você organiza e usa ela, ela se mistura com o meio do seu core business e traz bugs e uma série de outras consequências. Por isso que o uso da nossa cabeça com ifs e coisas desse tipo, isso só serviria para situações muito triviais, muito simples.

**[03:41]** Nós temos os chamados modelos de autorização, justamente que são, considere isso como design patterns, para que a gente possa fazer a implementação da autorização baseada nesses padrões. Cada um desses padrões aqui que nós temos, eles têm vantagens e desvantagens. Inclusive, esses padrões aqui em várias situações, eles fazem parte de certas ISOs. Então, se você tem um software para uma determinada área de mercado, para que ele seja homologado, vai se pedir, talvez, que você trabalhe aqui com RBAC, ou a gente pode chamar também de RBAC.

**[04:29]** Então, não é somente algo padronizado, mas é algo reconhecido de mercado. A gente não precisa reinventar a roda. Esses padrões aqui, eles já estabelecem as soluções que nós precisamos. Portanto, antes de se preocupar com a implementação, nós temos que entender a teoria por trás desses modelos, porque a escolha do modelo mais adequado vai fazer total diferença para a sua aplicação. Mas não é necessário apenas escolher um modelo para o seu sistema. Nós podemos, na verdade, escolher mais de um. Todos esses modelos aqui, eles podem trabalhar em conjuntos de forma combinada, mas para isso você precisa entender de fato como funciona cada um desses.

**[05:28]** Então esse é o nosso objetivo aqui no capítulo. Já adiantando o que nós vamos fazer aqui de forma teórica, na parte de docs eu acrescentei um documento que mostra a definição de cada um desses padrões e alguns exemplos. Então, você pode usar esse documento como referência para um estudo fora aqui das videoaulas que nós temos.

---

← [Vantagens e desvantagens ao usar cookies](../m06-jwt-em-clientes-frontend/f428-m06-a14-vantagens-e-desvantagens-ao-usar-cookies.md) · [O que é RBAC](../m07-introducao-aos-modelos-de-autorizacao/f428-m07-a02-o-que-e-rbac.md) →
