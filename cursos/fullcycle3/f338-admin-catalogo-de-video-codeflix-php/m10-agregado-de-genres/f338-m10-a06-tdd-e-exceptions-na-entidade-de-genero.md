---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Agregado de genres"
aula: 6
titulo: "TDD e exceptions na entidade de gênero"
duracao: "05:06"
status: transcrita
conteudo_id: 7932
video_id: "e5239272-e649-4bc8-964a-c5969ea92be0"
temas: []
---

# TDD e exceptions na entidade de gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Agregado de genres](f338-m10-agregado-de-genres.md)

← [TDD e atualizar entidade de gênero](../m10-agregado-de-genres/f338-m10-a05-tdd-e-atualizar-entidade-de-genero.md) · [Explicação sobre relacionamento entre agregados de categoria e gênero](../m10-agregado-de-genres/f338-m10-a07-explicacao-sobre-relacionamento-entre-agregados.md) →

## Transcrição

**[00:00]** O que ainda falta na modelagem básica da nossa entidade, é testar, senão ela fica com uma modelagem, ou seja, vai ficar uma entidade anêmica, não é isso que a gente quer, a gente quer uma entidade bem rica. Ela já está rica nos seus atributos em si, mas o comportamento que a entidade tem que ter é validar. É um ponto extremamente importante que a gente não fez ainda, vamos fazer agora. Primeiramente, abrir com o nosso teste, que é o nosso GenuineMuteTest. Se você olhar aqui no nosso categorio, eu fiz um teste diferente, ou seja, a gente jogou dentro de um QuickEdge. Legal, a gente validou certinho, mas agora eu vou mostrar uma abordagem diferente. Vamos testar agora as Acceptance.

**[00:55]** Então, se eu faço assim, Generate, Accept, New, Generate, e eu vou passar um Name com dois caracteres, um caractere principal. Vou pressionar um Exception, porque no caso eu quero que a quantidade mínima de caracteres para Admin seja, por exemplo, dois caracteres, uma opção. Então, nesse caso, eu tenho que gerar um Exception para Admin, só de vez que a gente tem que gerar esse Exception. Hoje eu poderia jogar aqui no QuickEdge, como a gente fez aqui no nosso categorio, mas outra opção também é você fazer um Invite, Expected, Acception. Você pode esperar um Exception Code, mas se a gente tem vários Exceptions, você pode tratar aqui.

**[01:43]** No caso, a gente fez esperar um Exception do tipo Domain, Exception. Vamos ver aqui, se importou certinho o nosso Domain, Exception. Não importou, não é esse Domain, Exception que eu quero, é esse aqui. Vou só ver o nome certinho, para não fazer errado. É esse Exception, Int Validate Exception. Então, se eu quero que quando eu faço isso, ele estoure um Exception, eu vou jogar o Exception antes. Int Validate Exception, perfeito, o nome ficou até melhor do que eu tinha imaginado. Se eu rodar, não vai passar, estamos na etapa Red, obviamente, porque não está estourando esse Exception, ele tem que estourar esse Exception.

**[02:32]** E esse Exception tem que estourar tanto no nosso momento de criação, que é o Red que eu estou usando aqui, e no Update também. Eu tenho que rodar as validações em ambos os cenários. Vamos abrir aqui o nosso Genre, e vamos implementar o nosso Validate. Eu faço o Disp Validate. Vou tentar o Validate aqui, e no Update também, já vou jogar aqui para não esquecer. Importante, se você lembrar, a gente teve um problema lá na nossa categoria, porque o nosso Validate, eu tinha jogado ele como Público. Então, bastante atenção nisso, senão vai dar um erro lá na frente.

**[03:17]** Vou ter que copiar ele aqui, para a nossa categoria. Vou botar aqui o nosso nome em Validation. Vou passar o NAME, a única coisa que eu preciso validar aqui é o NAME. Então, quantidade máxima de caracteres, quantidade mínima de caracteres, e perfeito. É só isso que eu preciso validar. Ok. Vou rodar o nosso teste de novo. Está passando. Maravilha. Vamos testar o nosso Update também. Vamos no Singular. Tomar de teste. Entity Update é certo. No caso aqui, eu vou testar a nossa ação de atualizar.

**[04:02]** Deixa eu copiar aqui de cima. A gente tem um procedimento de atualizar. Ou seja, simulando a necessidade que estava na empresa de um banco. Os valores estavam persistidos. Ok. E aqui eu vou atualizar. Mas, no momento que eu for atualizar, eu vou passar um caracter, posso passar muitos caracteres para testar todos os possíveis. Vou passar menos de um caracter. Porque no caso aqui, a quantidade máxima de caracteres que vai permitir é o Max Length. Vai ser o 255, se eu não me engano. 255. Ok.

**[04:48]** Tudo isso é customizável também. Pode abrir esse teste. E está passando também certinho. Então agora a nossa entidade realmente está mais rica. Não só rica em relação aos atributos dela, mas principalmente também em auto-se-validar. Ponto extremamente importante cumprido.

---

← [TDD e atualizar entidade de gênero](../m10-agregado-de-genres/f338-m10-a05-tdd-e-atualizar-entidade-de-genero.md) · [Explicação sobre relacionamento entre agregados de categoria e gênero](../m10-agregado-de-genres/f338-m10-a07-explicacao-sobre-relacionamento-entre-agregados.md) →
