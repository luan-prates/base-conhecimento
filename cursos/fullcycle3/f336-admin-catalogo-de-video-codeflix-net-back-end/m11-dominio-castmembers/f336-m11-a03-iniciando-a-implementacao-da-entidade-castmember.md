---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domínio - CastMembers"
aula: 3
titulo: "Iniciando a implementação da entidade CastMember"
duracao: "11:01"
status: parcial
conteudo_id: 8849
video_id: "51a08191-6337-4359-b7df-13196b35c158"
temas: []
---

# Iniciando a implementação da entidade CastMember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domínio - CastMembers](f336-m11-dominio-castmembers.md)

← [Iniciando o teste da entidade e raiz de agregação CastMember](../m11-dominio-castmembers/f336-m11-a02-iniciando-o-teste-da-entidade-e-raiz-de-agregacao.md) · [Implementando a validação do Name](../m11-dominio-castmembers/f336-m11-a04-implementando-a-validacao-do-name.md) →

## Transcrição

> A legenda da plataforma termina em 06:57 de 11:01. O restante está pendente.

**[00:00]** Opa! Fala galera, beleza? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E nessa aula aqui a gente vai partir para a implementação do nosso Cache Member. Então, aqui a gente fez os testes. Belezinha, tá quebrando o que a gente esperava mesmo. Vamos lá partir para a implementação, né? Vou ver aqui no Service, Domain e nos nossos, nas nossas entidades, né? Vou criar aqui uma nova entidade. Que vai ser a nossa Cache Member. Cache Member, né? Nossa entidade e raiz de agregação Cache Member. Ok? Vou remover toda essa galerinha aqui. E esse carinha? Ele vai implementar a Aggregate.

**[00:48]** Na verdade, deixa eu só confirmar aqui, né? Qual que é o... Aggregate Root, na verdade, né? Aggregate Root. Que é a classe abstrata que eu vou trazer. Belezinha. A gente lembra que a Aggregate Root, a gente não colocava o ID nela aqui ainda, então. Na verdade, deixa eu ver. Ela vem da gente. Ela, na verdade, coloca assim. A gente já tem um ID, ok? E, por padrão, ela já vai gerar um New Guide aqui para a gente. Então, eu não preciso. Eu vou criar aqui o construtor. Na verdade, primeiro, as propriedades, né? OpG. Que vai ser as propriedades que vão ficar privadas para alteração e públicas para leitura.

**[01:35]** Para os clientes dessa classe conseguirem ver as propriedades, porém, não alterar. A gente deixa encapsuladinho. Ok? Então, primeiramente, a gente vai ter o nome, né? Que vai ser uma String. String. Name. Ok. A gente também vai ter o type, mas daqui a pouco a gente trabalha com o type. Outras coisinhas que a gente vai ter vai ser o createdAt. Então, vai ser também um propG. Que vai ser um DateTimeCreatedAt. Bom, o ID a gente não precisa porque o ID já está na entidade que a gente herda aqui, né? Que é a Aggregate Root, que é a herda de entidade, que já tem o ID. Então, até aqui é isso que a gente vai precisar. Ok? Bom, então agora entrando aí para o type, né?

**[02:22]** CacheMemberType, a gente vai precisar de um enum, né? CacheMemberType enum. Que a gente vai criar aqui também, né? Aqui no nosso domínio mesmo, a gente cria uma pastinha chamada... Opa! AddFolder. Essa pastinha vai ser chamada enum mesmo. Ok? E aqui dentro do enum a gente cria o nosso CacheMemberType. Vamos lá. Na verdade não é class, eu acabei clicando ali, mas aqui eu venho para enum. Bom, não temos enum aqui. Bom, eu vou criar como class, mas a gente muda ali o nome dele. CacheMemberType. Ok. Isso aqui é um enum.

**[03:09]** É um enum público mesmo. Aqui a gente tira esses carinhas. Certo até aqui. Então public enum CacheMemberType. E aí a gente coloca aqui os valores, né? Que vai ser primeiro o actor, vai ser um. Ou director, que vai ser dois. Isso. Actor um, director dois. Ok. Perfeito, está aqui o nosso CacheMemberType. Vamos dar um Ctrl C nele. Voltando ali no nosso CacheMember, né? A implementação que a gente está fazendo. Vamos colocar o tipo aqui também. Então vai ser um próprio e. Que vai ser CacheMemberType. E vai ser o type. E realmente também um get público, né?

**[03:58]** Em um set privado. Vamos trazer aqui também o enum. Perfeito. Então é isso. O id a gente já tem na nossa base, né? A gente já está herdando o id. Então por enquanto é isso aqui. Vamos criar o constructor desse cara. Generate constructor. Ok. O Generate constructor aqui. A gente já chama o base também. Base. Pra ele rodar, né? O nosso Gid, né? Se eu vier aqui o base. E o base desse cara. Ele já faz aqui o id igual ao novo Gid. Ok. Belezinha. Então está aí. Name, type e create get. É o que a gente precisava. Vamos ver agora se o nosso teste vai passar.

**[04:44]** Já está ok? Opa! Algo deu errado. Vamos ver o que? Entity CacheMember is a namespace by the type. Entity CacheMember. Ah tá. Na verdade eu errei aqui. Eu deveria ter entrado no CacheMember. Mas eu acho que ele não compilou. Por isso que ele está dando ruim. Deixa eu voltar aqui no meu domain primeiro. Compilar ele. Rebuild. Perfeito. Buildou, né? Deixa eu voltar aqui agora. Então é pra ele encontrar o nosso carinha. Bom, vou forçar aqui. Cache. Ah, acho que talvez deixei internal o CacheMember.

**[05:29]** Perdão. Vem aqui. É public. Public. Bom, na verdade dependendo. Você pode trabalhar com internal também. Só que aí você tem que fazer umas configurações da DLL. Pra ela ser visível também no teste. Mas nesse caso aqui é public. Porque outras camadas da aplicação também vão precisar da nossa entidade. Então, ok. CacheMember. Encontrou. Na verdade eu acho que agora eu nem preciso desse cara, né? Vamos ver. Isso. Ok, tá dando erro aqui. Não vai mostrar o erro aqui? Então vamos por aqui. CacheMember is a namespace that is used like a type.

**[06:14]** Ainda é esse erro, certo? Vamos rodar novamente. Tentar rodar o teste aqui. Não sei se é algum tipo de cache que ele ainda não limpou. Mas não, deu sim. Isso mesmo. The operator must be used with a reference type. New Random. Ah, tá. Acho que aqui eu não consigo fazer assim. Mas eu consigo fazer assim, né? Eu venho aqui. E dou um cache assim. Ok. É, o Wes é só com referência, né? Eu acabei vacilando aqui. Beleza. E esse carinha aqui ainda tá falando que ele... Bom, CacheMember. Agora é pra tá ok. O Name e o Type. Ah, tá. Tá.

---

← [Iniciando o teste da entidade e raiz de agregação CastMember](../m11-dominio-castmembers/f336-m11-a02-iniciando-o-teste-da-entidade-e-raiz-de-agregacao.md) · [Implementando a validação do Name](../m11-dominio-castmembers/f336-m11-a04-implementando-a-validacao-do-name.md) →
