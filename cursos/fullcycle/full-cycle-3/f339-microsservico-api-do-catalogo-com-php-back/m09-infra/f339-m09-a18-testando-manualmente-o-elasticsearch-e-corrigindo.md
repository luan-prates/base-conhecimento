---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Infra"
aula: 18
titulo: "Testando manualmente o elasticsearch e corrigindo bugs"
duracao: "03:41"
status: transcrita
conteudo_id: 11159
video_id: "e6759494-89a6-4869-b058-2794f6622cbe"
temas: []
---

# Testando manualmente o elasticsearch e corrigindo bugs

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Infra](f339-m09-infra.md)

← [Teste de integração do caso de uso de recuperar categoria](../m09-infra/f339-m09-a17-teste-de-integracao-do-caso-de-uso-de-recuperar.md) · [Boas-vindas ao módulo de graphql na prática](../m10-graphql/f339-m10-a01-boas-vindas-ao-modulo-de-graphql-na-pratica.md) →

## Transcrição

**[00:00]** A gente fez algumas modificações bem críticas aqui no nosso projeto, a gente trabalhou com a inversão de dependência, criou um driver aqui pra adaptar a lib, ou seja, o nosso pacote que faz a conexão com o Elixir Search, então a gente mudou toda a nossa dinâmica, porém a gente não testou de forma efetiva, por quê? Tanto no nosso teste unitário quanto no nosso teste de integração, no teste de integração a gente criou um stub e no teste unitário a gente simplesmente criou um mock, beleza, então tá aí tudo certo. Porém agora falta fazer um teste pra gente validar isso se não quebrou nada, então pra facilitar aqui ó, o que a gente faz só pra encerrar esse capês, então o que eu posso, só pra mentir da brincadeira, injetar o nosso use case, que é o que eu vou fazer depois, vamos pegar o nosso use case, vou deixar o repositório, vou fazer o use case também a gente vai testar mais um passo, que é o nosso find all categories, use case, e aqui eu vou dar um db, pego o nosso use case, o nosso meta execute, aqui no execute a gente passa o nosso fill, input, categorize it all, passando um filter, vazio, maravilha.

**[01:23]** Pra testar isso eu volto aqui na ROM do nosso projeto, ele tá rodando na boca roxa 8.1.0.1 ó, deu um erro aqui falando que driver não existe, app drivers, elastic driver, vamos testar e resolver isso, vou conferir aqui se o namespace desse cara tá certo, app drivers, aqui tá ok, elastic driver, o nome do arquivo tá ok, vamos ver se a gente importou isso lá no nosso provider, é danado pra esquecer isso, então app service provider, e o elastic driver, vamos abrir ele aqui, tá bem certinho, vamos ver porque que eu não consigo fazer esse bind, é importante a gente debulgar, com o elastic client interface, tá aqui tá ok, nosso driver tá implementando a interface, vamos conferir se o nome tá certinho, elastic drive, drivers, namespace app drivers, ok, elastic driver no construtor, retornou aqui a conexão, então ele faz a conexão, quando faz o bind ele já fez a conexão, é realmente difícil que não tá encontrando esse cara, driver, deixa eu ver aqui de novo o namespace,

**[03:05]** drivers, tem que corrigir aqui também, aqui de novo, atualizo e trouxe certinho, trouxe todos os dados aqui certinho do nosso use case, trouxe todos os nossos gtos bonitinhos e um total, então tá funcionando, embora a gente achou um bug aqui na questão do namespace, a questão de inversão de dependência funcionou certinho, é isso aí e bora pra nossa próxima aula.

---

← [Teste de integração do caso de uso de recuperar categoria](../m09-infra/f339-m09-a17-teste-de-integracao-do-caso-de-uso-de-recuperar.md) · [Boas-vindas ao módulo de graphql na prática](../m10-graphql/f339-m10-a01-boas-vindas-ao-modulo-de-graphql-na-pratica.md) →
