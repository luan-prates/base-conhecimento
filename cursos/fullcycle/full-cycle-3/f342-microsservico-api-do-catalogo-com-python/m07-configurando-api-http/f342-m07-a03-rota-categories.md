---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Python ( Back-end )"
modulo: "Configurando API HTTP"
aula: 3
titulo: "Rota categories"
duracao: "06:14"
status: transcrita
conteudo_id: 14953
video_id: "bbf47644-5459-4e10-8db6-7a9aab6cb438"
temas: []
---

# Rota categories

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Python ( Back-end )](../f342-microsservico-api-do-catalogo-com-python.md) › [Configurando API HTTP](f342-m07-configurando-api-http.md)

← [Executando o servidor HTTP com Docker](../m07-configurando-api-http/f342-m07-a02-executando-o-servidor-http-com-docker.md) · [Teste e2e rota categories](../m07-configurando-api-http/f342-m07-a04-teste-e2e-rota-categories.md) →

## Transcrição

**[00:00]** E agora que a gente tem a nossa rota de listagem de categorias configurada, a gente pode efetivamente implementar essa rota. E para isso, felizmente, vai ser bem simples. Nada mais, nada menos, nossa rota tem que chamar o useCase e retornar a resposta desse useCase. Então, o nosso useCase, por exemplo, vai ser o listCategory, certo? Recebendo um repositório, que vai ser o nosso Elasticsearch Category Repository. E eu vou fazer uma resposta aqui, vai ser useCase.execute, com o nosso List Category Input, por enquanto vazio. Deixa eu colocar sim. E agora eu vou importar para verificar se eu digitei tudo certo. Ok, importei e importar o nosso ListCategoryInput.

**[00:47]** Beleza. E agora, olha que legal. A gente tem um ListCategory, tem a resposta. Eu posso simplesmente colocar ReturnResponse. E vamos ver o que acontece agora na nossa rota de categorias. Se o nosso Docker estava certo, ele vai ter já feito o reload desse nosso FastAPI. Tá bom? Porque a gente está rodando no modo de reload. E vamos abrir aqui o nosso navegador e dar um reload realmente em catégoras. É engraçado, parece que teve algum problema que ele não está dando reload aqui do nosso código. Deixa eu ver direitinho. Deixa eu ver o log do nosso FastAPI. Teoricamente, era para ele... Ah, we watch changes in this directory. Ah, eu acho que eu esqueci de alguma coisa.

**[01:34]** Eu acho que eu esqueci de mapear o volume. É, muito provavelmente eu esqueci de mapear o volume do nosso Docker aqui. Ah, nossa imagem FastAPI. É claro, faltou, óbvio, o volume. Então, o que estava acontecendo, ele basicamente não estava pegando, ou seja, mapeando o volume do meu container aqui, do meu container não, do meu projeto, para o nosso container. Então ele não estava verificando ou percebendo as mudanças no código. Deixa eu ver se agora vou rodar mais uma vez. Não, espera aí. Docker Compose Up Fast API. Ele vai recriar o nosso container. Ok. Vamos ver se agora... É, vai ter alterado a primeira vez. Você vai perceber que agora já está com data, meta, que é a resposta do modo que a gente espera. Mas vamos ver se realmente está mudando alguma coisa. Por exemplo, eu vou fazer o seguinte. Return lista vazia.

**[02:26]** Vou salvar e vamos ver o log. Eu acho que ele deu reload. Vamos ver. Deu reload. Perfeito. Então agora, enfim, só faltou mapear o volume lá do Docker, que eu esqueci de fazer. E agora a nossa aplicação está funcionando com hot reload. Vamos voltar aqui e voltar de onde estávamos. Perfeito. Tenho data e você percebe que agora esse data é realmente o que está vindo lá do nosso Elasticsearch. Ah, como que eu sei isso? Olha, você pode abrir o seu Elasticsearch e ver que realmente a gente tem esses valores aqui. Documentário, teste e filme. E são eles que estão sendo retornados aqui. Documentário, filme e teste. Perfeito? E perceba que está em ordem de nome aqui. Apesar de no Elasticsearch estar em ordem de inserção. Documentário, teste e filme. E no outro está documentário, filme e teste.

**[03:14]** Conforme o nosso use case, o caso de uso determinava. Ok? E uma coisa legal também que a gente pode ver é no Docs. Agora, eu não sei o quão inteligente ele é. Perfeito, não é tão inteligente assim. Ótimo. Você vai ver que ele continua sem nenhuma documentação interessante aqui. Por quê? Porque a gente não definiu a tipagem dos nossos valores. Aqui no nosso list category, a gente tem que falar pra ele que ele retorna um list category, ou melhor, um list output de category. Você vai ver agora que interessante, só em fazer isso aqui, ListOutput de Category, você vai perceber que a nossa documentação já muda, e você vai ver que ele já consegue dizer um exemplo de resposta automaticamente. Por quê?

**[03:59]** Porque ele está olhando para o tipo que a gente definiu aqui. Então, como a gente definiu que é um ListOutputCategory, ele consegue olhar e fazer uma inferência desses valores, desses tipos e dessas data classes aqui, ou desses Pidentic data classes, e dizer, olha só, essa é a sua resposta de exemplo. E olha que bacana, se você for mais para baixo, você vê que tem um esquema dizendo o que é um Category. Deixa eu dar uma Expansion aqui. o que é um category, deixa eu dar uma expansion aqui, olha só que perfeito. O id, createdAt, updatedAt, isActiveName, e dizendo o que é obrigatório e o que não é, através do asterisco, e dizendo o tipo de cada um deles, a descrição, dizendo qual que é o default, e dizendo que, olha, não pode ter nenhuma propriedade adicional, porque a gente colocou aquele forbidden lá no config dict da nossa entidade. Dict, da nossa entidade. Ele diz que tem um ListExputMeta, que tem página, perpage, sortDirection, e o ListExputCategory, dizendo que vai ser um data, que é um array de objetos, e esses objetos ele consegue pegar exatamente os atributos da categoria, e a mesma coisa para o meta. Enfim, você basicamente tem toda a documentação de graça, já gerada para você, baseada na tipagem.

**[05:05]** E eu acho isso fantástico. Com apenas isso aqui, fica muito claro o que está acontecendo, fica muito óbvio. E além disso, ainda fornece uma documentação sem você ter que ficar documentando duas vezes. Porque se você tem uma tipagem bem definida no seu programa, utilizando o Pydentic, por exemplo, ou até utilizando o Deira Classes, você já consegue agora expor essa tipagem para a sua API. Então, claro, mais uma vez, aqui a gente está expondo o domínio diretamente. Lembra que tem casos, tem vezes que a gente quer ter um objeto de domínio diferente do objeto de output que está sendo exposto. Aqui no nosso caso, como é uma API de listagem, o próprio objeto de domínio, a regra de negócio, digamos assim, já diz que é ele que vai ser exposto na nossa API, porque esse objeto poderia ser diferente do que está salvo lá no MySQL ou algo assim, mas para a gente por simplicidade, o meu próprio objeto de domínio, a minha entidade, já é a mesma que está sendo exposta na minha API então, nosso auto reload está funcionando nossa tipagem está funcionando, a gente já consegue executar o nosso código aqui usando realmente nosso use case e falta é claro a gente escrever alguns testes para a nossa API e isso a gente vai fazer na próxima aula.

---

← [Executando o servidor HTTP com Docker](../m07-configurando-api-http/f342-m07-a02-executando-o-servidor-http-com-docker.md) · [Teste e2e rota categories](../m07-configurando-api-http/f342-m07-a04-teste-e2e-rota-categories.md) →
