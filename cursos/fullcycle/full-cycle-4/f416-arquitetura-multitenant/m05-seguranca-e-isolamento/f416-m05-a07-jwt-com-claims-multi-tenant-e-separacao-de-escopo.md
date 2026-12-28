---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Arquitetura Multitenant"
modulo: "Segurança e isolamento"
aula: 7
titulo: "JWT com claims multi-tenant e separação de escopo"
duracao: "05:58"
status: transcrita
conteudo_id: 16334
video_id: "352b1d62-b303-4879-8496-471954ba0e37"
temas: []
---

# JWT com claims multi-tenant e separação de escopo

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Arquitetura Multitenant](../f416-arquitetura-multitenant.md) › [Segurança e isolamento](f416-m05-seguranca-e-isolamento.md)

← [Implementando RLS dinâmico com PostgreSQL e tenancy-aware query building](../m05-seguranca-e-isolamento/f416-m05-a06-implementando-rls-dinamico-com-postgresql-e.md) · [Estratégias de hardening para ambientes multi-tenant](../m05-seguranca-e-isolamento/f416-m05-a08-estrategias-de-hardening-para-ambientes-multi.md) →

## Transcrição

**[00:00]** Olá pessoal seja bem-vindo a nossa aula 4.7 nessa aula vamos falar sobre o nosso token JWT usando claims multi-tenant e como é que é a separação de escopo desses dados tudo bem vamos lá vamos falar aqui como é que funciona os contextos de um token JWT JWT tokens para informações seguras e contextuais. Ele tem três partes. Ele tem a parte primeira, que é o header, onde diz aqui o algoritmo e o tipo do token. Nós temos aqui o payload, que são os dados que vêm no meu token. Vai ter o ID do usuário, nome, se é de mim, etc. E também vai ter a parte da assinatura, a forma que foi feita a criptografia lá daquele token, tá certo?

**[00:46]** Ele é ideal para APIs RESTful e microserviços stateless, tá bom? Como é que eu faço para inserir o Tenant ID como um claim, tá? O Tenant ID no payload, ali na parte de dados. Essa vai ser a fonte da verdade, tá? Onde vai ter o Tenant. Então, eu trouxe aqui um exemplo ali daquela parte data do meio eu vou ter um exemplo aqui que é o aí de do usuário nome dele ou tem gente aí de neste caso é essencial tá e também aqui uma data de expiração tá no momento ali da parte de processar aplicação que que ela vai fazer validar essa assinatura e vai extrair se tem gente aí para começar os filtros né que aquele tenant se aware building. Normalmente ali na entrada, na porta de entrada, provavelmente vai ter um middleware. Você vai extrair esse cara e vai injetar no teu contexto e daí para frente você vai ter o tenant disponível em toda a tua aplicação.

**[01:36]** Beleza? Quais as vantagens do contexto do tenant dentro do JWT? do tenant dentro do JWT. O contexto é por requisição. Cada vez que você faz uma requisição, o tenant ID vai estar disponível instantaneamente, porque vai estar ali no claim do teu JWT. A segurança desse token é protegida por assinatura criptográfica, então é uma assinatura muito boa. Ele é um código simples, através de midranges intercept, você consegue extrair dados desse token de uma forma bem tranquila e também reduz as consultas adicionais no banco, né? Se você já tem dados ali dentro daquele teu crachá, você não precisa ir buscar dados importantes dentro do teu banco para poder fazer uma operação. Diminui essa chamada, diminui o uso de recursos e tudo mais. Está latente, demora de responder, vai ficar muito mais rápido você pegando direto no token JWT e aí você consegue operar diretamente, tá?

**[02:27]** Então aqui é um exemplo de um tenant requisito apresentado no teu crachá, vai ter um middle ali que vai extrair esse tenant ID que vai fazer a chamada ali no teu banco de dados, por exemplo. Tá bom? E como essa questão de autorização granular, que é o scoop e permissões no JWT, além do começa a questão de autorização granular, que é o escopo e permissões do JWT. Além do tenant ID, a gente também pode incluir permissões específicas do tenant. Eu trouxe um exemplo aqui de roles e permissions. Ele pode ler produtos, ele pode escrever produtos, mas não pode fazer nada mais. Deletar, por exemplo. E aqui o roles, ele tem a regra de admin e gestão de produtos, mas ele não pode fazer venda, não pode fazer compra, e o escopo dele. Então você consegue também, dentro do seu JWT, como eu falei, você consegue colocar dados a mais, onde você não precisa ir toda vez consultar alguma coisa desse teu usuário.

**[03:18]** Então vamos dizer que você tem microserviços apartados, um microserviço de vendas, um microserviço de compras ou produtos. Então você não precisa ir no outro microserviço pra saber o que ele tem lá, ou ir lá no serviço de autorização pra saber quais são as permissões que ele tem, porque você já tem isso no escopo do seu JWT. Tá certo? Isso é muito legal, facilita muito o nosso trabalho e você vai ver que vai diminuir a quantidade de código e de files no seu sistema. Como é que consome esse cleanse para a questão de autorizar? Vai ter provavelmente um middle ali que vai extrair esse tenant ID, ele vai injetar esse tenant no seu contexto da requisição, Java e Go, e aí a lógica de negócio vai verificar. Esse tenant ID corresponde aos dados que você vai validar, ao isolamento? Se sim, ele vai passar para a próxima, que é validar a autorização.

**[04:07]** Você tem permissão de fazer tal operação? Se sim, ele continua. Se não, ele já é negado ali de frente. Então, é muito mais fácil e muito mais tranquilo você entender esse fluxo. Você garante uma robustez nos seus dados. Como é que eu faço também aquela parte da emitir e verificar JWTs, então normalmente quem é responsável por gerar esses tokens é o teu provedor de identidade, seu IDP pode ser o AltZero ou o KCock ou o Cognito, certo? e como é que funciona a validação na aplicação normalmente a gente usa bibliotecas específicas, então você valida assinatura, valida o tempo de expiração, valida a audiência, valida o emissor também, e valida o tenant ID e outras coisas essenciais, tá?

**[04:52]** Muitas pessoas fazem essa validação não dentro do seu microserviço, e sim na camada mais exterior, que no caso é o API Gateway, tá? Tem pessoas que plugam o API Gateway direto com seu IDP e na hora que recebe a requisição, o próprio API Gateway já faz todo esse tipo de validação e nem passa para o microserviço a chamada, dali mesmo se tiver alguma coisa errada ele já bloqueia e já responde o usuário com alguma mensagem tratada ok? Nessa aula falamos sobre os mecanismos eficientes de transportar dados do contexto do tenant e permissões para as camadas da aplicação e por que isso é importante? Para garantir o isolamento de dados e a autorização precisa. Ou seja, eu vou ter aquela informação que eu preciso de forma ali instantânea. Eu não preciso ir buscar esse dado em algum local.

**[05:40]** Então a gente viu os escopos, viu como funciona o JWT, sabemos como ele é gerado, sabemos como utilizar ele e como utilizar ele até mesmo na nossa camada de aplicação. Tá bom? Próxima aula vamos falar sobre estratégia de hardening para ambientes multi-tenant, tá ok? Obrigado pessoal e até a próxima aula.

---

← [Implementando RLS dinâmico com PostgreSQL e tenancy-aware query building](../m05-seguranca-e-isolamento/f416-m05-a06-implementando-rls-dinamico-com-postgresql-e.md) · [Estratégias de hardening para ambientes multi-tenant](../m05-seguranca-e-isolamento/f416-m05-a08-estrategias-de-hardening-para-ambientes-multi.md) →
