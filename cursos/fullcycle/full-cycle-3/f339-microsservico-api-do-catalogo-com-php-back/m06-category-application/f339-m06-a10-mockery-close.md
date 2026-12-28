---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Category Application"
aula: 10
titulo: "Mockery close"
duracao: "01:19"
status: transcrita
conteudo_id: 10885
video_id: "efab0c90-484d-4636-a288-1d67dfdfbce3"
temas: []
---

# Mockery close

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Category Application](f339-m06-category-application.md)

← [Trabalhar com spies nos testes](../m06-category-application/f339-m06-a09-trabalhar-com-spies-nos-testes.md) · [Definir caso de uso para listar todas as categorias com TDD](../m07-caso-de-uso-listagem-de-categorias/f339-m07-a01-definir-caso-de-uso-para-listar-todas-as.md) →

## Transcrição

**[00:00]** Há um ponto que é bem comum acontecer quando a gente utiliza aquele mockery, que é o seguinte, se a gente abrir o nosso GetCategoryUserCaseUnitTest, a gente trabalha com o mockery aqui em vários momentos, mas, algo que a própria documentação manda é fazer no final, aí eu podia utilizar o before, ou seja, o after all, os hooks aqui, after all, e aqui eu poderia passar uma função de callback, assim, e fazer um mockery close, que é o que a documentação manda fazer, só rodo isso aqui, vai passar, só fiz tudo certo, opa, implementei errado ali, um ponto e vírgula sobrando, fiz isso, já deu certo, então, não esqueça de fazer esse mockery close no final, porque se a gente fez a abertura do mockery aqui, e se eventualmente eu esqueço esse mockery em algum lugar, ou seja, fechar ele, isso aqui pode dar problema, porque ele pode impactar o mockery de outro teste, então, às vezes você fez um teste tudo bonitinho, tudo certinho, exatamente como eu fiz, mas por algum motivo não está funcionando, normalmente pode ser isso aqui. Então é isso aí, e bora para a nossa próxima aula.

---

← [Trabalhar com spies nos testes](../m06-category-application/f339-m06-a09-trabalhar-com-spies-nos-testes.md) · [Definir caso de uso para listar todas as categorias com TDD](../m07-caso-de-uso-listagem-de-categorias/f339-m07-a01-definir-caso-de-uso-para-listar-todas-as.md) →
