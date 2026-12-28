---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Camada de infraestrutura categoria"
aula: 9
titulo: "Testar e implementar repository findall"
duracao: "09:20"
status: transcrita
conteudo_id: 7735
video_id: "09cfeaf2-10d0-4ea4-a662-c759c64bbd3f"
temas: []
---

# Testar e implementar repository findall

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Camada de infraestrutura categoria](f338-m06-camada-de-infraestrutura-categoria.md)

← [Implementar repository findbyid](../m06-camada-de-infraestrutura-categoria/f338-m06-a08-implementar-repository-findbyid.md) · [Testar repository pagination](../m06-camada-de-infraestrutura-categoria/f338-m06-a10-testar-repository-pagination.md) →

## Transcrição

**[00:00]** Continuando, bora fazer o nosso próximo teste. Primeiramente, então, a gente abre a nossa interface, a nossa categoria repositor interface. Vamos testar agora o find out, lembrando que tem que devolver aqui um array com os dados, ok. Vamos criar o teste para este cara daqui. Vamos ir indo de testes, feature, app, repositor, aloquente, categoria, aloquente, testes. Então, o nosso próximo teste é justamente o que recupera todos os itens do banco. Primeiramente, prefixo teste, find out. Por esse find out aqui, o que eu posso fazer? Importante, eu super recomendo sempre que eu for fazer esses testes. Faça dois tipos de testes quando você tiver dados. Faça um teste com os dados vazios para ver como que vai comportar e outro com dados. É importante isso, porque muitas vezes quando tem dados o comportamento é ruim, quando não tem nada, às vezes gera algum tipo de exception. Então, é importante esse tipo de teste. Especialmente para quando for fazer teste end-to-end, que ainda não é o caso ainda. A gente está fazendo de integração. Então, vou inserir registros no banco, categorias, agora para armazenar os registros, pego o nosso model, nosso model de categoria, sector, e aqui eu posso gerar uma quantidade de itens que eu quero, um count,

**[01:41]** vou gerar 10 registros, e create, vai gerar de forma dinâmica. Obviamente eu podia passar aqui, para coluna name, quero que gere com nome x, y, z, mas não precisa, porque o workflow vai me atender. O próximo teste que a gente vai fazer aqui, quero verificar se vai retornar todos os itens certinhos. Vou só fazer aqui, o response, se diz repositor, find all, lembrando que o find all aqui a gente pode até testar, isso aqui eu acho mais interessante, testar filtros, etc. Já no teste end-to-end, aqui simplesmente a gente vê se está retornando certinho, coisa mais relacionada a integração. O find all, esses parâmetros são todos opcionais, e ele tem, se faz isso aqui, filter, order, desk, etc.

**[02:41]** Então, ele tem um retornal tipo array, mas eu vou verificar a quantidade, por exemplo, como eu tenho 10 registros aqui, eu vou retornar todos, então eu tenho que retornar os 10 registros, aqui eu retorno, verifico isso, list, assert, count, vou verificar. Precisa de 10 registros, ou seja, a quantidade que tem retorno é 10, e aqui eu passo o interval. Então o interval, como aqui é um retornal array, eu posso simplesmente passar o array aqui. Se você retorna um tipo de array, ele já vai gerar um accept. Preciso dessa variável aqui, e o teste está ok. Simples, é um teste simples, realmente é um teste simples, e já vamos à implementação, já que o teste está bem simples, a gente não tem tempo ainda.

**[03:37]** Vamos lá no nosso categoria repositor, na realidade, na implementação mesmo, no app, repositor, eloquent, categoria repositor, e aqui no nosso find all, ao invés de simplesmente retornar um array vazio, a gente vai pegar todos os dados que estavam no banco, eu passo aqui model, get, pode utilizar o all também, e entra um ponto importante, aqui eu estou especificando que eu estou retornando um tipo array, quando eu passo aqui, você pode debugar esse valor, o Largo, o eloquent, está me devolvendo um tipo específico, que é justamente uma collection, que é uma collection de tipo array, então eu não posso devolver um tipo collection para minha camada de cima, para meus use cases, então o que eu tenho que fazer, eu tenho que converter isso daqui para array, para esse caso aqui de frente do paginator, ele é mais simples, basta simplesmente pegar o retorno que ele me deu, vou utilizar o get aqui, e aqui eu faço, agora true array, o Largo já tem um mecanismo que faz isso, ele vai converter esse retorno para um tipo primitivo array, isso é bem importante, porque eu não estou passando um dado específico do meu ORM, muita atenção nesses pontos, depois eu vou implementar também os filtros etc, para caso de algum bug de storage agora, aqui nós temos o filter, esse filtro eu posso passar um arqui, ver se o arqui passa a função calback, vou implementar o carry, vamos utilizar ele dentro da nossa função callback, e aqui eu passo um carry,

**[05:33]** filtro, eu vou filtrar, deixa eu ver aqui se eu passei o nome da coluna, não passei, vou filtrar pelo nome, meme, certo, estou filtrando pelo nosso filter, mas eu só vou filtrar se esse valor for diferente do valor de full, ou seja, se se filter, aí eu aplico esse filtro, caso contrário eu não vou aplicar nenhum filtro, e a gente pode usar o order aqui, já que eu tenho o order, não tenho a coluna de order, não tem problema, eu passo um order, vai, eu vou ordenar pela coluna id, um tipo de full de desk, ok, aqui está ok, agora é testar, ver se não ficou nenhum bugzinho aqui, nenhum erro, corta essa roda de teste, ctrl alt r, e uma falha, uma falha, porque aqui, aqui contém 10 registros, erro na linha 68, lá do nosso teste, find all, ctrl j aqui para fechar, deixa eu voltar para cá, volto aqui no nosso teste,

**[07:14]** certo, deixa eu dar um return aqui, deu return sim, deixa eu ver aqui que a gente vende dados aqui então, deixa eu dar um dump, olha, deu um ctrl alt r novamente, veja que ele converteu exatamente para um array, perfeito, exatamente como a gente precisa, o primeiro array, o array na posição 0, trouxe todos os itens que eu tenho no banco, o mesmo fez para os outros, legal, então vejamos, a gente está retornando os dados aqui, mas ele não está conseguindo fazer a interação deste array, este assert, ah, fez um assert contents, na verdade aqui eu tenho que fazer um assert, eu posso utilizar o assert count, ou eu também posso usar um assert equals, que eu faço diferente, para a gente ter outros padrões, vamos esperar aqui, vou pegar aqui, as categorias do banco, vou botar 10, vou fazer um count nisso, vamos esperar, vai ser 10 categorias, certo, o mesmo faço para cá, ctrl alt r de novo, e passou, beleza,

**[08:56]** projota, deixa eu ver se tem mais alguma coisa que eu posso testar, então basicamente eu tenho 10 registros no banco, e estou verificando se quando eu faço um findout eu estou retornando 10 registros, o legal deste jeito aqui, que se eu passar por exemplo 50 registros, nosso teste ficou dinâmico, ele vai funcionar da mesma forma, insere 50, e aqui verifica se retornou 50, ctrl alt r, e está funcionando da mesma forma, então deu certo.

---

← [Implementar repository findbyid](../m06-camada-de-infraestrutura-categoria/f338-m06-a08-implementar-repository-findbyid.md) · [Testar repository pagination](../m06-camada-de-infraestrutura-categoria/f338-m06-a10-testar-repository-pagination.md) →
