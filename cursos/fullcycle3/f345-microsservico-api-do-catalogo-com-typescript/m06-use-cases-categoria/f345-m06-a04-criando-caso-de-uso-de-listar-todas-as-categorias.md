---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Use cases - Categoria"
aula: 4
titulo: "Criando caso de uso de listar todas as categorias"
duracao: "02:05"
status: transcrita
conteudo_id: 13800
video_id: "c1034834-7b09-4196-980e-198693cf1e78"
temas: []
---

# Criando caso de uso de listar todas as categorias

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Use cases - Categoria](f345-m06-use-cases-categoria.md)

← [Criando caso de uso de pegar uma categoria](../m06-use-cases-categoria/f345-m06-a03-criando-caso-de-uso-de-pegar-uma-categoria.md) · [Criando caso de uso de exclusao logica - parte 1](../m06-use-cases-categoria/f345-m06-a05-criando-caso-de-uso-de-exclusao-logica-parte-1.md) →

## Transcrição

**[00:00]** Salve, beleza? Continuamos a nossa API do catálogo. Agora vamos para o use case de listagem de categorias. Esse use case também é muito simples, não tem porque a gente fazer do zero depois de tudo que a gente aprendeu aqui na nossa trajetória do full cycle. Então já vamos aqui para a tela. Aqui eu quero relembrar de um detalhe que eu já comentei em aulas mais para trás no curso, que a gente não vai ter, como tem lá no administrativo, no microserviço administrativo 1 barra, em que a gente vai poder fazer um filtro pelo nome ou algo do tipo. Lá no front-end, nós vamos ter apenas um lugar lá.

**[00:45]** Acho que tem mais de um lugar, mas vai listar todas as categorias. Vão ser documentário, filme e tudo mais. Então, vai só pegar todas. Inclusive, não vão ter muitas. Então, a ideia é listar todas mesmo. Não tem nenhum filtro a ser passado. Não tem nada. a gente só vai listar as categorias ativas aí nós vamos usar o findby com a ordenação pelo campo nome name com um ESC aqui para poder ficar fácil para o usuário então um use case muito simples eu acabei criando aqui um teste de integração, também não vi necessidade de criar um teste de unidade, então já testa direto ali com o Elasticsearch e já vê aqui tudo certinho. É muito simples, cria as categorias, faz aqui a chamada e vê se os dados estão ok.

**[01:44]** A gente vai acabar depois voltando aqui por questões de exclusão que eu vou explicar nas próximas aulas. Mas aqui está o caso de uso, o código fonte está disponível aí para vocês, o importante é entender a ideia, não tem necessidade de busca. Show de bola pessoal, então vamos seguir a nossa saga, é isso aí e até a próxima.

---

← [Criando caso de uso de pegar uma categoria](../m06-use-cases-categoria/f345-m06-a03-criando-caso-de-uso-de-pegar-uma-categoria.md) · [Criando caso de uso de exclusao logica - parte 1](../m06-use-cases-categoria/f345-m06-a05-criando-caso-de-uso-de-exclusao-logica-parte-1.md) →
