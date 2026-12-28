---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Apresentação"
aula: 9
titulo: "A pirâmide de testes"
duracao: "02:40"
status: transcrita
conteudo_id: 7506
video_id: "9ef3ac13-57d7-42af-b844-8e3f0533c2a4"
temas: []
---

# A pirâmide de testes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Apresentação](f338-m01-apresentacao.md)

← [Apresentação das features](../m01-apresentacao/f338-m01-a08-apresentacao-das-features.md) · [Código-fonte](../m02-codigo-fonte/f338-m02-a01-codigo-fonte.md) →

## Transcrição

**[00:00]** tem uma excelente notícia pra você. É o seguinte, a gente vai trabalhar com a cobertura total de testes no projeto. Isso é bem importante porque a gente vai garantir com isso a qualidade máxima do projeto. Então eu vou mostrar aqui na prática como que a gente vai aplicar os testes, ou seja, qual a teoria de testes a gente vai aplicar aqui. E aí vamos também utilizar o framework de testes, justamente o phpUnit. Você pode utilizar outros frameworks de testes, tanto faz. Tem o phppest também que é muito bom, muito bem recomendado também, muito bem avaliado, mas nesse curso aqui eu vou utilizar o phpUnit. O importante é só que a gente entenda quais tipos de testes a gente tem que fazer e eu vou mostrar na prática. Perceba, no nosso projeto a gente vai fazer 3 tipos de testes pra ter uma cobertura total. Temos o teste unidade, onde a gente pega cada unidadezinha do nosso tempo, por exemplo, uma entidade. Vou fazer todos os testes dela pra testar o comportamento daquela entidade. Então vamos fazer o teste pra isso. Aí, depois eu te convido a pesquisar no Google mais, não vou mostrar que foi questão de direitos autorais, pra você ver quando fala de teste de integração. Se a gente, por exemplo, testou uma entidade, testou uma unidade, testou outra unidade, ambos funcionam de forma isolada muito bem. Quando você faz o teste de integração, você pega, que talvez o exemplo mais clássico é da gaveta. Você tem uma gaveta, ela funciona, tem outra gaveta, ela funciona, você fez o teste de unidade, essa que funciona, essa que funciona, e elas estão assim. Então quando você, por exemplo, quer fazer o teste de integração, você vê que um se um abriu, o outro não consegue abrir.

**[01:28]** Então veja que isoladamente ambos funcionam, mas em conjunto não funcionam. Então por isso entra o teste de integração. Esse é um dos vários exemplos que tem. Dá uma pesquisada no Google mais que você vai ver vários exemplos bem legais. E também, seguindo aqui a pirâmide de testes que a gente tem que ter no projeto, pra ter uma cobertura de testes bem interessante, temos o teste de unidade, que é um teste bem rápido, que vai testar cada unidadezinha do nosso sistema, de forma individual, o teste de integração, para testar uma ou mais unidades, como elas se comportam juntos, e teremos também o teste end-to-end. Esse que é basicamente o teste para validar, por exemplo, o comportamento do usuário. No caso a gente tem um API, então eu vou testar, por exemplo, quando eu bato no endpoint de categorias, ele me retorna as categorias? Se eu tiver 10 categorias, ele me retorna 10 categorias? Se eu tiver 10 genres, ele me retorna os 10? Retorna 2? Se eu filtro, ele me retorna esses dados filtrados? Se eu deletei, ele vai deletar? Então a gente tem que ter toda essa cobertura de testes. Teste na unidade, na integração, e no topo, que é o teste mais lento, mas ele faz o teste real do comportamento geral da aplicação, que é o nosso end-to-end. Então a gente vai ver isso na prática. Para mim, a melhor forma de aprender qualquer coisa é na prática, e a gente vai entender isso aqui na prática.

**[02:38]** Então é isso aí, e bora para a prática.

---

← [Apresentação das features](../m01-apresentacao/f338-m01-a08-apresentacao-das-features.md) · [Código-fonte](../m02-codigo-fonte/f338-m02-a01-codigo-fonte.md) →
