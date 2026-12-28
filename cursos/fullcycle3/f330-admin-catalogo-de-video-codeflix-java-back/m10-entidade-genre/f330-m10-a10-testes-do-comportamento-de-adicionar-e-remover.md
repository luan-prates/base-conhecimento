---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Entidade Genre"
aula: 10
titulo: "Testes do comportamento de adicionar e remover uma categoria"
duracao: "09:42"
status: transcrita
conteudo_id: 8646
video_id: "d7aa77ad-1a9b-42ae-a2a9-4ccbe0253ed3"
temas: []
---

# Testes do comportamento de adicionar e remover uma categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Entidade Genre](f330-m10-entidade-genre.md)

← [Explicação sobre relacionamento entre agregados de categoria e gênero](../m10-entidade-genre/f330-m10-a09-explicacao-sobre-relacionamento-entre-agregados.md) · [Implementando o comportamento de adicionar e remover uma categoria](../m10-entidade-genre/f330-m10-a11-implementando-o-comportamento-de-adicionar-e.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai implementar o comportamento de adicionar e remover uma categoria do nosso agregado de genre. Então o código estava aberto aqui. Na última aula a gente tinha feito uma validação, o self validate, no update. Nessa aula a gente vai fazer o TDD de adicionar e remover uma categoria. E já que já estamos mexendo no teste aqui, existe um teste que a gente precisa verificar, que é o seguinte. O que aconteceria se no update a gente passasse NULL como valor de listagem de categorias.

**[00:45]** A gente não tem esse teste, vamos ver aqui. When call update with NULL, categories receive OK. Então se a gente passar NULL, significa que em tese estamos querendo limpar a lista. Deixa eu mapear aqui, categoria IG. O nome vai ser ação mesmo. Beleza, e a gente não deveria retornar nenhum erro, a gente simplesmente deveria poder alterar passando NULL. Então, assert does not throw, legal.

**[01:32]** E aí vamos copiar os asserts, que a gente também precisa desses caras aqui. Estou de bola, então dessa forma a gente vai verificar assert NULL, beleza. Nem precisamos testar alterando status, não deixaria ativo tudo mesmo, o foco é esse aqui. Então, vamos executar esse teste pra ver o que acontece. Ele quebrou, tá vendo? Por que que ele quebrou?

**[02:17]** Porque a gente está lançando, toda vez que a gente chama o update, a gente instancia passando a lista aqui, o categories list pro newArrayList e esse cara, ele demanda um valor. Então, o que a gente tem que verificar? A gente tem que verificar, diferente de NULL, categories, dois pontos, empty list. Aí sim a gente roda o nosso teste. Opa, vamos ver. Ah tá, ele está esperando NULL aqui, expectedCategories, na verdade, não é isso, na verdade expectedCategories é newArrayList de categoryId.

**[03:04]** Aí a gente até pode usar var aqui, e aqui a gente passa NULL. Estou de bola. Aí, agora sim, corrigimos o comportamento. Bom, vamos lá, agora vamos para o teste principal, que é o teste de adicionar e remover categoria. Então, eu vou copiar e colar esse teste aqui, a gente vai editar o nome dele. Então, givenAvalidEmptyCategoriesGenera, então vai ser um gênero que não tem categoria algum. WhenCalled, addCategory, shouldReceive OK.

**[03:49]** Então, beleza. ExpectedName, ExpectedExecutive, ExpectedListCategories. Esse cara a gente vai mudar, esse cara a gente vai esperar que ele... ...from... ...1, 2, 3 mesmo. Então, vamos colocar esse cara para uma variável aqui. SeriesId, FinalVar, SeriesId. E vamos criar um outro também, não tem problema, vamos criar um outro MoviesId. E aí seria 4, 5, 6. Legal, então a gente tem esses dois caras, vamos mover aqui para cima.

**[04:38]** MoviesId, show de bola. Então, essas são as categorias que a gente espera que retornem. Então, deixa eu extrair, agora a gente não precisa mais disso. A gente pode chamar aqui addCategory, passando SeriesId, que a gente espera que seja o primeiro. Vamos duplicar esse statement passando MoviesId. Então, a gente está adicionando duas categorias diferentes aqui. E aí, o resultado que a gente espera. Inclusive, a gente pode fazer um assert aqui em cima, que é o seguinte. Assert="0.category.size".

**[05:25]** Então, a gente acerta que está vazio, antes de chamar o addCategory. E aí, depois a gente faz o assert da categoria aqui. E aí, também tem a mesma verificação do createdAt, igual aos outros. E aí, assim, a gente já está verificando que ao retornar, ele deveria ter essa lista de categorias, sendo Series primeiro e Movies depois. Show de bola. Agora, a gente pode fazer o método do delete. Então, give an invalid genre with two categories when call removeCategory should receive OK.

**[06:11]** Então, aqui a gente vai criar, o nosso gênero vai ter duas categorias logo de cara. Então, vamos chamar o método loopDate mesmo. A gente vai chamar o loopDate. Vamos fazer um count aqui. Esse count é importante. Então, a gente espera que tenha dois, logo depois do loopDate. E aí, aqui a gente vai chamar o removeCategory e a gente vai remover o SeriesId. Que, no caso, é o primeiro elemento. Depois de remover o SeriesId, a gente... Vamos fazer o seguinte. Vamos passar esses dois caras aqui direto e a gente vai remover o SeriesId.

**[06:59]** Então, o expectedCategories, que vai ser o cara que a gente vai comparar, vai ser apenas uma lista com o MoviesId. A gente imagina que só vai restar isso na nossa lista, né? Porque a gente tirou o SeriesId. Mas aqui no loopDate, eu passei para o loopDate uma lista contendo os dois caras, que vai ser a lista do mockup inicial. De acordo? Então, até a gente verificar que tem dois corretamente. Foi de bola. Uma das coisas que a gente pode fazer também é o teste agora do cenário infeliz. Um cenário é o seguinte. Vamos copiar o Edge e vamos modificar. Given a Invalid Empty Category... Isso aqui não tem problema em ser vazio. When Call Edge Category...

**[07:47]** Vamos mudar só isso aqui. Given a Invalid Null Pass CategoryId... When Call Edge Category Should Receive... Ok. Qual que é a ideia aqui? Se a gente passar Null aqui, por exemplo, não deveríamos ter uma exception lançada. A gente deveria apenas ignorar. Beleza? Então... Expected Categories... A gente não vai ser mais isso, né? Ele vai ser um NewArrayList de CategoryId. Porque a gente não vai manipular esse cara de fato.

**[08:34]** Então, a gente está passando um Null aqui. Foi de bola. E aí agora lá para o Remove a gente faz a mesma coisa, né? Vamos copiar e colar esse método. Given a Invalid Null Pass CategoryId... When Call Remove Should Be OK. Então... Aqui a gente tem Expected Categories. A gente até pode agora fazer desse jeito. Vamos deixar que existem duas categorias aqui no Update. Então agora ele está com duas categorias. A gente vai chamar o RemoveCategory. Mas em tese não deveria acontecer nada.

**[09:19]** E a gente deveria ter duas categorias aqui igual antes. Combinado? Bom, de TDD é isso. A gente fez os testes. Vamos então executar. Vai quebrar o primeiro passo do TDD. Beleza? Então na próxima aula a gente faz a implementação desses nossos dois métodos. É isso aí. Vejo vocês na próxima aula.

---

← [Explicação sobre relacionamento entre agregados de categoria e gênero](../m10-entidade-genre/f330-m10-a09-explicacao-sobre-relacionamento-entre-agregados.md) · [Implementando o comportamento de adicionar e remover uma categoria](../m10-entidade-genre/f330-m10-a11-implementando-o-comportamento-de-adicionar-e.md) →
