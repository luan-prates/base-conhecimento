---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Entidade Video"
aula: 8
titulo: "Implementando o comportamento de update do video"
duracao: "06:35"
status: transcrita
conteudo_id: 9375
video_id: "19df5f8e-f7aa-4232-8fbf-e7adfc17e92f"
temas: []
---

# Implementando o comportamento de update do video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Entidade Video](f330-m22-entidade-video.md)

← [TDD do comportamento de update do video](../m22-entidade-video/f330-m22-a07-tdd-do-comportamento-de-update-do-video.md) · [Testes dos objetos de valor](../m22-entidade-video/f330-m22-a09-testes-dos-objetos-de-valor.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer o método de update do nosso vídeo, né, pra gente poder fazer, continuar, pra gente poder deixar de quebrar esses testes aqui. Então, bora lá, vamos até o nosso vídeo, né, a gente tem aqui bastante coisinha já, temos alguns setters aqui que a gente pode já remover, né, então esses caras aqui a gente não vai precisar deles, afinal o comportamento ele é encapsulado no método update. Esses caras aqui a gente não precisa, a gente não quer alterá-los, o banner sim, o banner a gente vai de fato precisar.

**[00:55]** Então, toda vez que alterar o banner, a gente precisa alterar o updated at, né, então, instantutils.now. A mesma coisa aqui pro thumb, a mesma coisa aqui pro thumbholf, a mesma coisa aqui pro trailer e a mesma coisa aqui pro vídeo, beleza. Setcategories a gente vai deixar privado, quer dizer, o setcategories, é, vamos deixar privado porque ele tem um comportamento aqui, setgenerals privado também, esse cara privado também. Eu vou mover o get do castmember lá pra cima junto com os outros getters aqui e a mesma coisa de categorias, categorias aqui antes e o de generals, beleza.

**[01:57]** Vou deixar o sol, apenas os setters aqui juntos. Generals, ok. Getbanner, getthumb eu vou subir também, então getbanner, getthumb, getthumbholf vou subir também, gettrailer por sua vez também sobe. E por último o getvideo vou subir também. A ordem aqui não importa, tá galera, é que, como eu falei pra vocês, já o meu toque ele faz, me obriga a corrigir esses caras, né, então.

**[02:44]** Como os getters não importam tanto, eu vou deixar os que alteram o comportamento mais aqui em cima, tá. Tirando esses aqui, claro, porque eles são privados, tem que ficar lá embaixo, infelizmente, mas é isso, esses caras vão ficar aqui embaixo, perfeito. Agora sim, então, validate, já temos os setters aqui dos recursos, agora falta o nosso querido, importantíssimo, update, né, eu vou duplicar um setter aqui e vou chamá-lo de update.

**[03:30]** Eu vou copiar os parâmetros lá debaixo do new e vou usar como parâmetros lá em cima do update, porque no fim vão ser os mesmos parâmetros. Beleza. Basicamente, então, agora a gente vai, o updatedGet eu vou deixar, 10.7categories, eu já vou pôr que é mais fácil. Genres, 10.7castmembers, beleza, então esses caras eu vou chamar os setters deles, que tem um tratamento que a gente tá encapsulando e precisa chamar, opa, que é members.

**[04:25]** E o resto, tanto faz, o resto é padrão mesmo. Deixa eu copiar esses caras daqui, ó, mais fácil. Beleza, esses caras aqui não precisa. Perfeito, todos estão sendo utilizados, e o nosso update é basicamente isso, os setters aqui, os getters, ok, return is never used, ok, como esses caras a gente não usa, a gente pode deixar ele como void mesmo, que é um padrão, normalmente os setters são voids mesmo, e tá tudo bem, não tem problema, show de bola.

**[05:18]** Vamos voltar aqui no nosso vídeo teste, vamos rodar todos os testes pra ver se os updates estão funcionando corretamente, e estão, muito bem, então já estamos atualizando corretamente o cara. Tem algumas pessoas que estão assistindo o curso que tiveram problema aqui nos updates, por exemplo, aqui ó, assert true, a video updated at is before actual. Tem gente que tem um computador tão rápido e a precisão de 9, de nanoscale pra data do instant, que as vezes esse cara fica dando false, porque passa muito rápido pelas instruções e num único clock de CPU.

**[06:06]** Então se isso estiver acontecendo com você, a gente pode, eventualmente aqui antes do end, chamar um thread sleep de, sei lá, 1, de 10 milis, por exemplo, que aí já vai fazer com que não dê igual, tá, então é uma dica que eu dei pra galera lá que trouxe a pergunta na plataforma. Mas é isso, né, espero que vocês tenham gostado desse vídeo, vejo vocês na próxima aula.

---

← [TDD do comportamento de update do video](../m22-entidade-video/f330-m22-a07-tdd-do-comportamento-de-update-do-video.md) · [Testes dos objetos de valor](../m22-entidade-video/f330-m22-a09-testes-dos-objetos-de-valor.md) →
