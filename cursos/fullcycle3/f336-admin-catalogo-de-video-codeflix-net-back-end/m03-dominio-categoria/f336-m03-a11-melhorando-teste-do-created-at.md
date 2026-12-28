---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domínio Categoria"
aula: 11
titulo: "Melhorando teste do created at"
duracao: "03:15"
status: transcrita
conteudo_id: 7583
video_id: "26a4840f-271c-40ba-9aed-07a5e28e39b3"
temas: []
---

# Melhorando teste do created at

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domínio Categoria](f336-m03-dominio-categoria.md)

← [Refatorando testes com fixture](../m03-dominio-categoria/f336-m03-a10-refatorando-testes-com-fixture.md) · [Refatorando testes com dados randômicos](../m03-dominio-categoria/f336-m03-a12-refatorando-testes-com-dados-randomicos.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal! Beleza? Seja muito bem-vindo, muito bem-vinda a mais uma aula. E bom, na última aula a gente fez a questão da fixture, né? Adicionou fixture aos nossos testes e acabou que a gente verificou que em alguns momentos, alguns testes ali falharam. Mas falharam de maneira, não de maneira contínua, falharam de maneira transitória. Às vezes falhou, às vezes não. E foi por causa da questão da data, né? A gente está utilizando aqui o DateTimeBefore e o DateTimeAfter. Então, às vezes, o processamento é tão rápido que ele pega no mesmo número de segundo e acaba sendo igual. Então, o que a gente vai fazer para corrigir isso, sem ter nenhuma perda no teste, vai ser aqui, eu vou dar um Add Second e vou adicionar um segundo.

**[00:45]** Um segundo é o suficiente. Eu ainda garanto que aconteceu naquele momento, porque, poxa, um segundo de diferença para acontecer é exatamente naquele momento ali, não tem perda no meu teste. E também esses carinhas aqui, a gente vai alterar de menor e maior aqui para igual. Verificando aqui em alguns projetos que eu atuei, onde a gente tinha essa validação, realmente a gente precisou fazer isso porque às vezes é tão rápido que vai ser no mesmo TimeStamp ali, no mesmo milissegundo, na verdade, e acaba que aí o teste falha. Mas, bom, aqui também a gente faz um Add Second, só para garantir. Um segundo, e aqui também vai ser igual, igual. Perfeito. Essa aula era mais para fazer essa pequena correção aqui.

**[01:31]** Você vê que aqui ele já está marcando que ele falhou, em algum momento aqui ele falhou este carinha, e falhou justamente por causa disso, porque o Category Created Adds não era menor que o DateTimeAfter, porque não era menor, porque é exatamente igual. Então, após essa alteração que fizemos, eu posso vir aqui, rodar, ok, rodar novamente, enfim. E agora não vai acontecer mais alguma falha transitória, porque eu realmente fiz essa pequena correção ali. Na verdade, como vocês viram, não acontece tão frequente, de certa forma, raro às vezes ele ia bater no mesmo milissegundo, mas aconteceu ali, então a gente já corrigiu, melhor. E com certeza agora o teste está mais confiável até.

**[02:18]** Apesar de que esse é um falso positivo, na verdade um falso negativo até, porque ele estava pegando certinho ali a data, exatamente aquele Time, só que acabou que a comparação que eu havia colocado aqui estava se era menor, e na verdade pode ser igual também, que é o que a gente fez agora, e para garantir, a gente adicionou um segundinho aqui. Então, bom, já fica aí de conselho também, quando você for fazer essa questão de verificar o Time, se aconteceu naquele momento, é legal por essa questão aqui. E é legal fazer após, não fazer nesse carinha aqui, porque vai que, por algum motivo, isso aqui demora mais de um segundo. Então, pelo menos após, eu tenho certeza que ele já saiu daqui, já estanceou, e eu ainda adicionei um segundo ali, que é também muito pouco tempo, então não vai perder no teste. Beleza? E bom, é isso aí então, acredito que a correção está feita, e vamos continuar com a refatoração.

**[03:09]** Na próxima aula, a gente vai atacar uma refatoração um pouquinho mais ilegal. Beleza? Abração e até a próxima aula.

---

← [Refatorando testes com fixture](../m03-dominio-categoria/f336-m03-a10-refatorando-testes-com-fixture.md) · [Refatorando testes com dados randômicos](../m03-dominio-categoria/f336-m03-a12-refatorando-testes-com-dados-randomicos.md) →
