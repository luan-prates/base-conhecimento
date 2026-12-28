---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "PostgreSQL para desenvolvedores"
modulo: "Avançando"
aula: 12
titulo: "Jsonb"
duracao: "04:02"
status: transcrita
conteudo_id: 18682
video_id: "a8659e31-1a8d-4981-ad29-c67cf3c6bdbb"
temas: []
---

# Jsonb

[Full Cycle 4.0](../../00-full-cycle-4.md) › [PostgreSQL para desenvolvedores](../f426-postgresql-para-desenvolvedores.md) › [Avançando](f426-m02-avancando.md)

← [Hands on 4](../m02-avancando/f426-m02-a11-hands-on-4.md) · [Operadores](../m02-avancando/f426-m02-a13-operadores.md) →

## Transcrição

**[00:00]** Bom pessoal, vamos falar aqui então do nosso módulo 6, sexto módulo do curso de Postgres e nesse módulo a gente vai falar sobre o JSONB. A gente comentou sobre ele lá no módulo anterior que a gente falou sobre tipos avançados que o Postgres oferece. A gente até mostrou um dos operadores que a gente pode usar com o JSONB, que é a setinha, o traço e as duas setinhas, os dois sinais de maior, que extrai um dos campos como texto, então a gente viu esse operador, mas ele é um tipo muito, muito útil, e eu acho que faz todo sentido a gente dedicar um módulo mais detalhado sobre o JSONB, certo?

**[00:51]** O que o JSONB oferece? Ele oferece flexibilidade. É um pouco do que a gente falou lá no módulo de tipos. O Postgres é um banco de dados relacional. Ele é, ele tem todos os conceitos de um banco relacional, ele segue os padrões do SQL, a gente já entendeu isso. Mas ele entende que nem todos os dados são relacionais. Então, a gente ter o JSONB, a oferta desse tipo, facilita muito e amplia muito... as possibilidades de uso dentro do nosso banco de dados. Vamos falar sobre alguns conceitos aqui. Qual é a diferença crucial, então, entre o JSON e o JSONB?

**[01:37]** O JSON, ele armazena o dado como texto puro. Ele é um texto. Assim, a grossíssimo modo, é como se fosse um varchar. Então ele é lento para fazer consultas. Geralmente a gente tem muita informação no JSON e ele acaba sendo lento. O JSONB armazena no formato binário o JSON. Então o que ele faz? Ele remove espaços em branco, duplicações de chaves, o que torna ele mais compacto. E o mais importante, ele permite criar índice. O JSON não permite que a gente crie um índice específico para ele. Um índice específico para ele. Então a gente consegue fazer filtro, utilizar índice, ele se torna muito mais rápido. Ele é ideal para campos de configuração, por exemplo, logs de evento, ou até dados de API mesmo.

**[02:34]** Porque ele permite que você evolua o esquema de dados sem que você precise fazer um ALTER TABLE em toda a tabela. Então essa é a flexibilidade do NoSQL na robustez do SQL, como a gente falou um pouco antes. O JSONB, sempre ele vai ser utilizado, não tem por que a gente utilizar o JSON tendo ele como uma possibilidade. Ao menos que a ordem das chaves seja crucial, mas acho muito improvável... disso ser necessário a ordem de um JSON fazer diferença no seu processamento. Bom, beleza.

**[03:24]** Com o JSONB, como ele é como se fosse um NoSQL dentro da nossa tabela que está em um banco relacional, ele exige que a gente utilize operadores especiais para consultar os dados que estão aninhados dentro dele. Então, no próximo vídeo aqui... A gente vai falar um pouco sobre operadores e também sobre a criação de índice, tá? Eu já comentei algumas vezes antes aqui do índice que se chama GIN, G -I -N. A gente vai falar um pouquinho do GIN e também sobre os operadores de consultas aqui no JSONB, certo? Então, até o próximo vídeo.

---

← [Hands on 4](../m02-avancando/f426-m02-a11-hands-on-4.md) · [Operadores](../m02-avancando/f426-m02-a13-operadores.md) →
