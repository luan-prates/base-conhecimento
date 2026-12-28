---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Cache"
aula: 2
titulo: "Razões para nao cachear ou tomar cuidado com o cache"
duracao: "03:01"
status: transcrita
conteudo_id: 14862
video_id: "6bb13863-6209-4154-a527-e94826d94105"
temas: []
---

# Razões para nao cachear ou tomar cuidado com o cache

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Cache](f406-m08-cache.md)

← [Introdução ao cache](../m08-cache/f406-m08-a01-introducao-ao-cache.md) · [Tipos de cache](../m08-cache/f406-m08-a03-tipos-de-cache.md) →

## Transcrição

**[00:00]** Salve Daz, beleza? Nem sempre o cache é resposta para tudo. Existem situações que não devemos cachear a resposta ou que devemos tomar muito cuidado da forma que o cache é construído. Vamos lá. Imagine que você tenha um recurso acessado através do verbo GET que retorna uma resposta cacheada. Mas dependendo de uma regra de negócio, acessar uma informação que pode ter ficado obsoleta, como por exemplo um produto que teve o preço alterado, pode gerar consequências negativas para o cliente. Ou seja, podemos resultar numa operação de negócio com um preço errado, com cobrança a mais no cartão dele. Porque ele viu o preço abaixo do valor que tinha, ou que deveria ter visto, mas o valor do produto já tinha sido alterado.

**[00:52]** No resultado final do carrinho, mostrou o valor antigo, mas na regra de negócio, acabou cobrando com o valor novo. Claro que isso pode gerar um problemaço para a empresa. Assim também, como em aplicações financeiras, cachear o saldo do cliente pode não ser uma boa decisão. Temos que analisar se o cliente aceita uma resposta obsoleta ou que não esteja devidamente mostrada em tempo real. Outro problema é quando temos mais de um recurso manipulando as mesmas entidades de negócio. Exemplo, vamos supor que a gente tenha lá um barra orders, como nós temos na nossa aplicação, que permite ao cliente criar novos pedidos, ou também nós temos um barra admin barra orders, que permite ao administrador gerenciar os pedidos.

**[01:42]** Se usarmos cache nesse contexto, pode estar sendo mostrado um pedido inconsistente para o cliente ou para o administrador. Porque se alguém alterou o pedido, o status dele ou algo assim, e não invalidou o cache corretamente, outras pessoas podem ver o pedido no estado correto. Outro problema é que em certas situações podemos estar cacheando informações sensíveis ou privadas. O cache consegue trabalhar com criptografia para essas situações, mas se não for bem configurado, pode expor informações sensíveis e ainda em determinadas situações privadas que estão sendo cacheadas, pode estar rompendo com a legislação de proteção de dados local. E ainda, nós podemos ver problemas em cenários que a informação muda com muita frequência, então, cachear essa informação pode fazer que o custo de manter o cache seja maior do que processar a solicitação.

**[02:43]** Então, em muitos casos, o cache não é a bala de prata. Nós devemos analisar se ele cabe e se ele cabe, quais os efeitos colaterais para fazer as invalidações de forma correta. Então, pessoal, vamos seguir a nossa saga. É isso aí e até a próxima.

---

← [Introdução ao cache](../m08-cache/f406-m08-a01-introducao-ao-cache.md) · [Tipos de cache](../m08-cache/f406-m08-a03-tipos-de-cache.md) →
