---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Entidade categorias"
aula: 13
titulo: "Criando a interface do Gateway de category"
duracao: "06:12"
status: transcrita
conteudo_id: 8333
video_id: "cac8517b-50d6-4f8a-a391-bfff14fc3d92"
temas: []
---

# Criando a interface do Gateway de category

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Entidade categorias](f330-m03-entidade-categorias.md)

← [Implementando update de uma category](../m03-entidade-categorias/f330-m03-a12-implementando-update-de-uma-category.md) · [Revisão do módulo](../m03-entidade-categorias/f330-m03-a14-revisao-do-modulo.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje, a gente vai implementar a última parte que falta aqui pra gente fechar o nosso packaging de domain sobre a categoria, que é implementar o gateway. O gateway fica aqui no domínio, beleza? O gateway, ele é um cara muito simples. Ele é uma interface, pelo menos do ponto de vista do domínio. Por quê? Porque a gente não importa, neste exato momento, de onde vai vir a informação, se ela vai vir em memória, se ela vai vir de um banco de dados, se ela vai vir de um, sei lá, um DynamoDB. Isso é um detalhe, tá? A gente não estamos nos importando com isso agora. A gente vai expor a interface, o qual os casos de uso e as outras entidades poderão utilizar pra obter essa nossa entidade, essa nossa agregada. Então, vamos lá. O que a gente vai fazer? Aqui dentro de category mesmo, a gente vai criar uma interfacezinha. Então, aqui ó, comand-n, javaclass interface e vamos criar aqui, ó, category gateway, tá? Esse cara, o que ele vai conter?

**[01:07]** Ele vai conter alguns métodos que a gente sabe que a gente vai utilizar no decorrer do nosso microserviço. O primeiro deles, ele vai ter um retorno, né, category e ele vai se chamar create. Então, a gente vai criar uma nova categoria e ele recebe como parâmetro, né, a category. Ele recebe uma categoria como parâmetro, persiste essa informação em algum lugar, né, cria essa informação de fato e devolve a informação persistida. O segundo método, né, então se eu criei, eu consigo deletar. Vamos colocar aqui um deleteById, né, ele vai receber um categoryId, um unid, né, então vai excluir por id, né. O terceiro, cara, se eu criei, se eu deletei, eu também posso encontrar, né, então vai ser um findById e esse cara ele vai retornar um optional de category, tá? Então, eu vou passar um id, eu vou tentar buscar essa informação e pode ser que essa informação não exista, né, então a gente retorna um opcional, né, um optional. Pode ser que não existe. Depois disso, eu crio, se eu deleto, se eu busco, por id eu também posso atualizar, né, então update, passando a mesma categoria e devolvendo uma categoria. E por último, que é, né, a gente tem uma listagem de categorias na parte administrativa, então seria o findAll, né, então o que que o findAll vai retornar? Por ser uma listagem paginada, ele deve retornar um cara chamado pagination de category, tá? Inclusive, ele vai ter um parâmetro aqui, que é tipo uma busca, né, os

**[02:51]** parâmetros da busca da listagem. A gente vai chamar carinhosamente de categorySearchQuery, né, então keyword. Ok. Esses caras vão vir da onde? A gente vai criar, né, então vamos criar aqui um package novo chamado pagination. Nesse package a gente vai criar um record, tá? Ele é um novo tipo aqui do Java, né, talvez você já conheça. E agora a gente tem record, classes, field classes, e o objetivo do record é ser um objeto, um DTO imutável para passar a informação de um lado para o outro, beleza? E o que que o nosso pagination vai ter? O nosso pagination, ele vai ser dinâmico, né, então a gente vai colocar aqui um parâmetro que é o parâmetro do generics, ele vai ser de T, né, qualquer entidade, vai ser da categoria, vai ser do genre, vai ser dos vídeos, então esse aqui é o genérico, então eu vou deixar um parâmetro T. E o que que ele vai ter de atributo? Ele vai ter primeiro o int currentPage, que vai indicar qual é a página que essa paginação pertence, ele vai ter um int perPage, tá, então quantas informações a gente tem na nossa lista, né, pelo menos deveria ter se ela estiver completa. A gente vai ter um long total, né, quantas informações eu tenho no banco e depois a gente vai ter uma lista de T, né, que vão ser os itens, combinado? Então esse é o nosso pagination por agora, vamos importá-lo aqui. Agora a gente vai criar a nossa busca, né, então uma

**[04:38]** aqui dentro de categoria, eu vou criar aqui essa nossa classe, e vai ser um record também, então o que que esse nosso record vai ter? Ele vai ter o int page, né, então qual a página a pessoa está querendo, né, vai ter um int perPage, né, que é aquilo que eu já mencionei, então quantos elementos por página essa pessoa está querendo, vai ter um string terms, né, então de repente ela pode estar querendo filtrar por algum termo específico, então eu quero filtrar por fio, então vai buscar só o termo, só as coisas com o termo fio, né, que seria filmes, por exemplo. A gente vai ter também o string sort, né, que é por qual atributo essa pessoa quer que a lista venha ordenada, e o último, cara, que é um string direction, tá, que é, beleza, eu tenho a ordenação e qual direção, eu quero ascendente ou descendente, né, e aí a gente já tá aqui, né, com esse cara, e por hora é só, tá, então a gente criou o nosso gatorizinho, selamos o nosso módulo de domênio, tá, a gente não precisa adicionar teste aqui pro gator, porque ele é só uma interface, e essas outras classes são classes do tipo record, né, então não tem comportamento, e agora estamos prontos para já ir avançar para o próximo módulo, que é o módulo de direction, né, criar os casos de uso da nossa aplicação. Combinado? Te vejo na próxima aula.

---

← [Implementando update de uma category](../m03-entidade-categorias/f330-m03-a12-implementando-update-de-uma-category.md) · [Revisão do módulo](../m03-entidade-categorias/f330-m03-a14-revisao-do-modulo.md) →
