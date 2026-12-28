---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Use cases - Categoria"
aula: 3
titulo: "Criando caso de uso de pegar uma categoria"
duracao: "04:50"
status: transcrita
conteudo_id: 13799
video_id: "0836d98c-f328-40de-8194-db18ef41e39f"
temas: []
---

# Criando caso de uso de pegar uma categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Use cases - Categoria](f345-m06-use-cases-categoria.md)

← [Criando caso de uso de salvar categorias](../m06-use-cases-categoria/f345-m06-a02-criando-caso-de-uso-de-salvar-categorias.md) · [Criando caso de uso de listar todas as categorias](../m06-use-cases-categoria/f345-m06-a04-criando-caso-de-uso-de-listar-todas-as-categorias.md) →

## Transcrição

**[00:00]** Bom, beleza? Continuamos a acessar aqui a nossa API do catálogo. Agora vamos para o caso de uso de pegar uma categoria. É um caso de uso muito simples também. Eu já quero deixar ele criado aqui e a gente vai se concentrar em criar os outros do zero que vão ter algumas novidades. Então, bora aqui para o código fonte. Então, nós vamos ter um caso de uso. Esse aqui vai ser usado lá pela nossa API, que a gente vai ter o exemplo em HTTP e GraphQL. Então, eu quero pegar uma categoria. Tem lá a interface do... Aí tem o input e o output. No caso do input aqui, o que eu recebo? Apenas o ID. Muito simples.

**[00:49]** Então, eu recebo o repositório, quero o meu objeto de valor e faço a consulta. E aqui a gente tem que ficar ligado com uma coisa agora. Essa API que vai consultar, essa API está servindo o usuário assinante. Então, aquela informação de estar ativa ou não na categoria, ela justamente está posicionada para que, por algum motivo, eu possa desativar essa categoria, por qualquer motivo, enfim, isso é algo bem pertinente. eu possa desativar essa categoria por qualquer motivo, enfim. Isso é algo bem pertinente. Então, na hora que eu vou fazer a consulta, eu não vou usar aquele findById.

**[01:39]** Nós vamos usar o findOneBy, por isso que a gente criou esse método aqui, que recebe os dados. Na verdade, a gente até colocou específico para só receber o CategoryID e o Exactive. Então eu vou passar o ID e ela tem que estar ativa. Caso ele não encontre essa categoria, retorna-se o erro e se mapeia os dados de retorno. e aí se mapeia os dados de retorno. Então, bem simples. Aí temos o teste de unidade, isso aqui é muito parecido com o que a gente fez no curso anterior. Tem o repositório em memória, aí ele tem que dar um erro se caso não conseguir encontrar a categoria, caso a categoria aqui não existir. Até não coloquei um método de teste aqui mas seria interessante acrescentar uma categoria que não está ativa e também ele vai ter que lançar o not found error porque a gente fez essas implementações aqui nesse in-memory repository nós fizemos essas implementações aqui também.

**[02:49]** E aí, o teste ali é o retorno da categoria. Gera uma categoria com o teste Data Builder, executa o caso de uso e valida os dados. No caso, teste de integração, usa-se o helper. Aí, vou testar aqui para ver se não está quebrando nada ali na hora de chamar o repositório com o Elasticsearch e testo o retorno da categoria. da aplicação anterior então se você também encontrar algum erro de gramática pode mandar lá para o repositório que a gente faz a aplicação da PR também, aqui eu coloquei, aqui já estava certinho assim o S, né, tá então o nosso caso de uso está aqui, tem o output também que eu já tinha mostrado na aula anterior tem o teste dele, que é só para poder passar ali a categoria criada e ver se a gente tem o objeto conforme tem que ser, enfim que a gente já tinha feito também, então algo bem simples, mas que não precisa a gente criar do zero.

**[04:05]** Show de bola, pessoal. Então, com esses dois casos de uso aqui, vão restar agora o caso de uso de listar várias categorias, que até confirmar a gente tem esse caso de uso sim, e o caso de uso de exclusão, aí vai entrar em exclusão lógica, aí já vai mudar totalmente a nossa forma de trabalhar, vai entrar aquele criteria pattern nós vamos trabalhar com a exclusão lógica dentro, como que a gente vai manusear isso dentro do Elasticsearch, enfim ser mudanças que vão ocorrer ali no repositório, a gente está fazendo isso nesse momento para poder fazer sentido e ir ganhando conhecimento e entendimento desse domínio que nós estamos aqui. Então vamos seguir a nossa saga é isso aí e até a próxima.

---

← [Criando caso de uso de salvar categorias](../m06-use-cases-categoria/f345-m06-a02-criando-caso-de-uso-de-salvar-categorias.md) · [Criando caso de uso de listar todas as categorias](../m06-use-cases-categoria/f345-m06-a04-criando-caso-de-uso-de-listar-todas-as-categorias.md) →
