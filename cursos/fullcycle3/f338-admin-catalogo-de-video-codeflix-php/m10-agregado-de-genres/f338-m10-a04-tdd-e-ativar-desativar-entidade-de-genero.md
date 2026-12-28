---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Agregado de genres"
aula: 4
titulo: "TDD e ativar desativar entidade de gênero"
duracao: "04:04"
status: transcrita
conteudo_id: 7930
video_id: "2c72573b-862f-4978-903f-5b078e53aca4"
temas: []
---

# TDD e ativar desativar entidade de gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Agregado de genres](f338-m10-agregado-de-genres.md)

← [Modelagem de atributos da entidade com php 8](../m10-agregado-de-genres/f338-m10-a03-modelagem-de-atributos-da-entidade-com-php-8.md) · [TDD e atualizar entidade de gênero](../m10-agregado-de-genres/f338-m10-a05-tdd-e-atualizar-entidade-de-genero.md) →

## Transcrição

**[00:00]** Então, agora a gente tem que fazer aquelas operações para, por exemplo, ativar um genro e também desativar ele, que são duas operações, a gente não muda diretamente a propriedade, mas a gente muda ali, de certa forma, a nossa entidade de forma geral, que é o comportamento dela, vou ativar, vou desativar, por algum motivo não quero mais vista ele, então a gente tem essa lógica que temos que implementar no nosso domínio, que é a nossa entidade. Então vamos lá, primeiramente a gente faz o nosso teste, fabrica o nosso teste, nosso teste unidade, que está aqui dentro de testes, e unit, então int, que é o nosso gênero, unit, teste. Então vamos testar primeiramente a nossa opção de desativar, porque o valor do input de uma entidade é ativa, então a gente vai testar tudo isso.

**[00:53]** Vou chamar de deactivate, então vou criar uma nova entidade, ou seja, um novo gênero. Então o valor de pool, quando eu crio, ele é ativo, vou testar isso, é nosso gênero, test, test, vou rodar aqui, tem que passar, perfeito, vou dar um CTRL B para fechar aqui, então beleza, estou validando que o valor de pool é ativo, e assim tem que ser.

**[01:46]** Agora eu vou desativar, a gente não tem essa operação ainda, não temos essa ação lá no nosso domínio, nossa entidade, então agora eu pego o nosso gênero, vou chamar um método, vou definir o nome do método através do nosso teste, uma deactivate, vai dar um erro obviamente porque esse cara não existe, se eu rodar o nosso teste de novo vai falhar, ele vai falhar mesmo, e depois que eu desativar, vou fazer um teste de novo, e o valor tem que ser falso, agora acerto falso, um ativo tem que estar falso. Vamos lá criar esse cara, vou abrir aqui o nosso gênero, deactivate, não sei exatamente qual é o nome que eu defini aqui, talvez esse nome aqui, deve ser deactivate, agora sim, e a gente já vai parar o erro, e basicamente o que a gente faz, pegamos o nosso deactivate e passamos o valor para falso, eu vou criar também o nosso que ativa, o activate, e vai passar o valor para full, vamos rodar esse teste aqui, tem que passar, passou, maravilha,

**[03:26]** eu já vou então criar o que desativa, e aqui para testar, eu vou passar aqui, o exective um falso, a gente já sabe o que vai passar, então acerto falso, eu vou ativar, e o valor vai ter que ser true, depois que eu ativo, rodo o teste, e voilá, está passando certinho, então nossa ação de ativar e desativar um gênero é ok.

---

← [Modelagem de atributos da entidade com php 8](../m10-agregado-de-genres/f338-m10-a03-modelagem-de-atributos-da-entidade-com-php-8.md) · [TDD e atualizar entidade de gênero](../m10-agregado-de-genres/f338-m10-a05-tdd-e-atualizar-entidade-de-genero.md) →
