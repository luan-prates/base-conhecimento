---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Gateway de Categoria"
aula: 5
titulo: "Implementando o método save do gateway de categoria"
duracao: "02:56"
status: transcrita
conteudo_id: 11172
video_id: "720d25f1-3f16-47c8-9b01-b2c772d4b33e"
temas: []
---

# Implementando o método save do gateway de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Gateway de Categoria](f334-m07-gateway-de-categoria.md)

← [Testes integrados do método save do gateway de categoria](../m07-gateway-de-categoria/f334-m07-a04-testes-integrados-do-metodo-save-do-gateway-de.md) · [Testes integrados do método delete do gateway de categoria](../m07-gateway-de-categoria/f334-m07-a06-testes-integrados-do-metodo-delete-do-gateway-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje, a gente vai implementar o método save do nosso Gateway. E eu também parei pra olhar aqui esse Techtrace, que ele reclamou que tem um ponto, então eu acho que eu coloquei um ponto errado aqui e a gente vai aproveitar pra corrigir já. Então, vamos aqui fazer a implementação do método save dentro do nosso Category Elasticsearch Gateway. O que a gente precisa basicamente é dis.category repository.saveCategoryDocument.fromACategory. Apenas isso e a gente retorna a categoria, a mesma instância. E o que ele está reclamando é isso aqui, não deveria ter esse ponto.

**[00:48]** Coloquei esse ponto aqui errado, não deveria ter. Agora sim, vamos executar. Dessa vez a gente pode colocar aqui o breakpoint. Breakpoint bonitinho. Na verdade a gente pode até colocar aqui os dois breakpoints. E aí depois a gente deixa só esse daqui que vai de fato buscar no banco e vai devolver pra gente. Então, tá passando o nosso teste. F9 já foi salvar pro Elasticsearch. Voltou aqui, actual category, foi pro banco e voltou e tá correto como a gente esperava. Deixa eu ver se ele loga alguma coisa aqui. Acho que ele nem loga.

**[01:39]** FoldFlicks, Retrieve. Acho que ele nem loga nada no ponto de save, etc. Mas é isso. Se você estiver na dúvida e quiser ver funcionando, também é possível. Lembre-se que é um container por debaixo dos panos. Se você deixar o seu breakpoint aqui não finalizar, o container vai continuar de verdade. E é possível usar, por exemplo, aqui no workspace do FullCycle. É possível usar os métodos que eu já mostrei pra vocês, como por exemplo esse SearchAllCategory. Se a gente fizer uma execução aqui, vocês vão ver que ela foi persistir do CategoryDocument aqui, que é esse ID. 20.32.17 Se a gente pegar o ID aqui e tentar buscar aqui, é o mesmo ID. Então, tá funcionando corretamente. E aí depois que dropa, o container vai de ralo e depois o Ryuk vai de ralo também.

**[02:47]** Então, agora ele não tá funcionando mais. Então, tá integrado, tá funcionando bonito. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Testes integrados do método save do gateway de categoria](../m07-gateway-de-categoria/f334-m07-a04-testes-integrados-do-metodo-save-do-gateway-de.md) · [Testes integrados do método delete do gateway de categoria](../m07-gateway-de-categoria/f334-m07-a06-testes-integrados-do-metodo-delete-do-gateway-de.md) →
