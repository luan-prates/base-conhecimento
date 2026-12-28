---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Entidade Genre"
aula: 5
titulo: "Testes do comportamento de ativar e desativar um genre"
duracao: "06:35"
status: transcrita
conteudo_id: 8641
video_id: "4c6778dc-c836-419e-8913-a6b828d0b857"
temas: []
---

# Testes do comportamento de ativar e desativar um genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Entidade Genre](f330-m10-entidade-genre.md)

← [Implementando o genre validator](../m10-entidade-genre/f330-m10-a04-implementando-o-genre-validator.md) · [Implementando o comportamento de ativar um genre](../m10-entidade-genre/f330-m10-a06-implementando-o-comportamento-de-ativar-um-genre.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula e na aula de hoje a gente vai começar com o TDD, os testes unitários, no comportamento de ativar e desativar um gênero, beleza? Então, expandi aqui a minha abinha, vou direto para o nosso GeneraTest e lá embaixo a gente vai criar dois métodos novos que vão ser para fazer essa verificação de ativar e desativar o nosso queridinho gênero. Então, public void test, given an active gênero when call inactivate should receive, ok, então a gente vai criar esse nosso queridinho, esse nosso método aqui, então arroba teste, beleza, eu vou copiar esse cara aqui em cima, vou trazer aqui para baixo, a gente está criando ele ativo, beleza, e aí a gente vai fazer o seguinte, vamos verificar aqui, o expected vai ser falso, porque a gente vai inativar, então esse cara aqui, vamos deixar um assert

**[01:46]** true e verificar direto o isActive e fazer um assert null aqui, então a gente está verificando que ele está ativo, beleza, agora a gente vai chamar actualGeneral.inactivate, beleza, aí agora, agora a gente vai fazer o seguinte, a gente vai verificar que ele é assert not null, o deleted yet, e o expected isActive vai ser igual a falso, então igual a gente já estava esperando lá em cima, beleza, given inactive, inactive não dá, né, given inactive general, beleza, agora vamos fazer o teste oposto, né, given inactive general when call activate, could receive, ok, activate, deixa eu só ver como é que está na categoria, pra manter o mesmo padrão, activate, ah é deactivate, então vamos editar o de cima, é deactivate, deactivate, e aqui é o activate, beleza, então ele vai criar como falso e a gente vai esperar true, assert not null, assert false, a gente vai verificar que está

**[03:32]** falso logo de cara e vai verificar que não é null esse cara, vai chamar o activate, ele vai verificar que agora é assert null e vai verificar o isActive, cadê, cadê, o isActive, ok, beleza, e além disso, a gente também pode verificar que a data mudou, né, então a data mudou, a data do updated yet e o created yet se manteve o mesmo, então vamos fazer o seguinte, o actual general aqui, get, created yet, final, var, actual, created yet, igual a essa data e o updated yet igual a, acerta que o updated yet, não, o group test yet também precisa, beleza, aí a gente vai verificar aqui que é assert equals, agora a gente vai usar o equals e não o not null, o not null até pode ficar lá em cima inclusive, continuar verificando aqui que não é not null pro created yet, não, vamos remover porque a gente já verificou em outros lugares, ok, aí aqui a gente vai verificar, então o expected created yet é igual ao actual general.get created yet, a data não deve mudar de criação, agora, o actual updated yet is before actual general.get updated yet,

**[05:22]** assert true aqui, então a data de atualização deste momento deve ser antiga, deve ser anterior comparada a nova data que vai vir do activate, que vai ser uma nova data aqui, fez sentido? E se o seu computador for muito rápido e essas datas não derem diferença, você pode colocar um thread sleeper aqui de 1 milhas, sabe, ou 10 milhas para verificar fazendo diferença, a gente teve uma aluna que reportou esse problema, as vezes o computador pode ser tão rápido a ponto de manter no mesmo clock essa mesma passagem de instruções, vamos passar esses caras aqui para cima também, também faz sentido, deixar aqui e passar esses dois caras para cá, show de bola, bom, vamos rodar os testes, os testes vão quebrar o primeiro passo do TDD e na próxima aula a gente vai corrigir esse TDD, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Implementando o genre validator](../m10-entidade-genre/f330-m10-a04-implementando-o-genre-validator.md) · [Implementando o comportamento de ativar um genre](../m10-entidade-genre/f330-m10-a06-implementando-o-comportamento-de-ativar-um-genre.md) →
