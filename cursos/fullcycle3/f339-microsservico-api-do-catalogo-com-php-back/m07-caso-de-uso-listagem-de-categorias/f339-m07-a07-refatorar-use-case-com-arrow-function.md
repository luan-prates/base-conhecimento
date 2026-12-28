---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Caso de uso listagem de categorias"
aula: 7
titulo: "Refatorar use case com arrow function"
duracao: "01:18"
status: transcrita
conteudo_id: 10973
video_id: "aac14c64-5a48-403f-8a25-ffc89b3045fa"
temas: []
---

# Refatorar use case com arrow function

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Caso de uso listagem de categorias](f339-m07-caso-de-uso-listagem-de-categorias.md)

← [Melhorar o dto de output](../m07-caso-de-uso-listagem-de-categorias/f339-m07-a06-melhorar-o-dto-de-output.md) · [Refatorar test com arrow function e coverage](../m07-caso-de-uso-listagem-de-categorias/f339-m07-a08-refatorar-test-com-arrow-function-e-coverage.md) →

## Transcrição

**[00:00]** Então agora a gente vai fazer mais uma refatoração simples, mas a ideia é justamente deixar esse código mais legível ainda. Já está um código interessante, simples, mas a gente pode evitar esse for-it. Com isso a gente pode utilizar aquela própria função arraymap do php. Então eu faço arraymap, vou utilizar ela aqui, arraymap, beleza, então a gente passa primeiramente uma função de callback para fazer alguma operação, que no caso vai ser para fazer isso daqui. E no segundo parâmetro a gente passa um array que a gente vai lidar. Então eu vou pegar esse array de categorias, e o que eu vou fazer? Aqui para não ter que passar uma função inteira, posso trabalhar com o arrow function, com o fn, vou receber para cada item, ou seja, para cada categoria, a nossa categoria, deixa eu chamar de item, deixa a categoria ficar mais interessante, e aqui eu utilizo a nossa arrow para apontar e fazer isso daqui.

**[00:52]** E no final das contas fez o mesmo que isso daqui, em uma única linha, perfeito? Então é só isso que eu preciso, e o que a gente faz para validar? Roda aqui os nossos testes. O teste passou, então a nossa refatoração funcionou e funcionou muito bem. Vou deixar assim, eu praticamente gosto de um espacozinho, enfim, então é isso aí e bora para a nossa próxima aula.

---

← [Melhorar o dto de output](../m07-caso-de-uso-listagem-de-categorias/f339-m07-a06-melhorar-o-dto-de-output.md) · [Refatorar test com arrow function e coverage](../m07-caso-de-uso-listagem-de-categorias/f339-m07-a08-refatorar-test-com-arrow-function-e-coverage.md) →
