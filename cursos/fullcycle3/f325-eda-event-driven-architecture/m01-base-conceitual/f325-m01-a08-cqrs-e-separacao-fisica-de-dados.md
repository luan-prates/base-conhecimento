---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Base conceitual"
aula: 8
titulo: "CQRS e separação física de dados"
duracao: "05:07"
status: transcrita
conteudo_id: 10066
video_id: "1d0f3469-d5f0-45f6-939a-30566621de1e"
temas: []
---

# CQRS e separação física de dados

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Base conceitual](f325-m01-base-conceitual.md)

← [Entendendo CQRS](../m01-base-conceitual/f325-m01-a07-entendendo-cqrs.md) · [Event sourcing vs Command sourcing](../m01-base-conceitual/f325-m01-a09-event-sourcing-vs-command-sourcing.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente falou sobre as principais motivações quando a gente está falando de CQRS, legal? Vamos continuar ainda falando sobre isso, porque tem bastante coisa interessante quando nós temos que trabalhar com a CQRS. Primeira coisa aqui, quando nós estamos falando de CQRS, a gente está falando que eu tenho comandos que vão fazer escrita e consultas que vão fazer leitura. Agora uma coisa muito louca disso aqui é o seguinte, nesse caso, se eu quiser, eu posso ter bancos de dados separados, gravação e um banco de dados para leitura, legal?

**[01:01]** E o mais louco de tudo isso é o seguinte, por que eu estou falando dessa forma? Perceba que primeiro eu falei a motivação do CQRS, agora eu estou falando para você que a gente pode trabalhar e guardar os dados fisicamente de forma diferente. Como assim? Vamos imaginar que para gravar os dados, eu tenho aqui, eu vou falar, id igual a 1, deixa eu aumentar essa fonte aqui somente para ficar melhor para você ver. produto igual a 2, categoria igual a 3, vou imaginar que eu estou gravando os dados dessa forma, mas toda vez que eu gravo dessa forma, eu posso gerar um evento que numa base de leitura, o que eu vou ter?

**[02:01]** Ao invés de ter a informação dessa forma, eu vou ter assim, produto, carrinho, categoria, brinquedo. Por que eu estou dizendo isso? Porque se eu for ler essa informação, eu consigo ter essa view materializada, tá? Como assim? Na hora que eu for fazer uma consulta, ao invés de eu fazer um monte de join, procurar um monte de banco de dados ou qualquer coisa desse tipo, eu já tenho a minha view materializada aqui, legal? Essa view materializada pode fazer parte do mesmo banco de dados de gravação ou essa view materializada, ela pode fazer parte de um outro banco de dados que foi feito especificamente para a gente conseguir ter essa informação, legal?

**[02:52]** Essa view aqui, esse banco de dados pode ser um NoSQL, tá? Esse cara aqui pode ser um SQL ou vice-versa, tá? Não interessa. Por quê? Porque o meu sistema, ele está partido no meio, ele está partido entre gravação e consulta. E uma vez que essas partes estão feitas dessa forma, eu não preciso mais me prender ao mesmo tipo de banco de dados. E eu sei que, em algum momento, você já escolheu um banco de dados que é muito fácil gravar e é difícil consultar. Ou você já escolheu um banco que é muito fácil consultar, mas gravar é muito difícil porque você tem que ficar dando um monte de voltas.

**[03:37]** Eu vou dar um exemplo pra você, tá? Imagina que você está trabalhando com o MongoDB da vida. O MongoDB, ele é muito, muito bacana de se trabalhar. Ele é muito rápido de fazer muita coisa nele, tá? Porém, dependendo do tipo de consulta que você vai fazer, onde essas consultas têm que utilizar vários objetos, várias coleções, documentos, etc., fica muito complexo. Entendeu? Às vezes, nesse caso, um banco relacional era mais fácil. Ou, às vezes, eu precisava de um banco de grafos. Entende? Então, se eu tenho essa liberdade aqui, eu não amarro mais o meu modelo de consulta com o meu domínio. E aí, nesse caso, eu tenho essa liberdade aqui pra trabalhar.

**[04:29]** Legal? Então, vamos pensar sempre nessa forma. O CQRS, ele não vai te obrigar a você usar bancos de dados separados de leitura escrita. Mas, partindo do princípio que você está separando os seus comandos das suas consultas, você pode fazer essas mudanças e, muitas vezes, vai ser mais do que recomendável de acordo com o desafio que você tem aí no seu dia a dia. Beleza? Bom, galera, é isso aí. Vamos continuar. Próximo vídeo, vamos continuar falando mais ainda sobre CQRS.

---

← [Entendendo CQRS](../m01-base-conceitual/f325-m01-a07-entendendo-cqrs.md) · [Event sourcing vs Command sourcing](../m01-base-conceitual/f325-m01-a09-event-sourcing-vs-command-sourcing.md) →
