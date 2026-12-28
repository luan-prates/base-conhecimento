---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Infra de Planos"
aula: 16
titulo: "Testando e validando os retornos do adapter de paginação"
duracao: "15:03"
status: parcial
conteudo_id: 13201
video_id: "546a631c-f147-44e3-80ae-58f2c0a2df5f"
temas: []
---

# Testando e validando os retornos do adapter de paginação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Infra de Planos](f340-m09-camada-de-infra-de-planos.md)

← [Trabalhando com o padrão adapter para paginar os registros](../m09-camada-de-infra-de-planos/f340-m09-a15-trabalhando-com-o-padrao-adapter-para-paginar-os.md) · [Validando e convertendo os items paginados em stdclass](../m09-camada-de-infra-de-planos/f340-m09-a17-validando-e-convertendo-os-items-paginados-em.md) →

## Transcrição

> A legenda da plataforma termina em 12:00 de 15:03. O restante está pendente.

**[00:00]** Então, continuando, agora o que a gente vai fazer? A gente já tem aqui esse teste, acho que ele já ficou ok. Onde a gente valida se realmente está tornando NULL. Vou fazer um commit para ele. E faço um teste. Beleza. Dois commits feitos, enviados para o GitHub para vocês acompanhando, comparando o código. O que pega agora? Eu vou criar um segundo teste, mas agora tem que retornar dados. Então, eu retorno allItems, allPlans.

**[00:57]** Beleza, vamos retornar os planos de forma posicional. Então, para isso, agora, eu vou vir aqui e vou criar 100 planos. Acho interessante, porque a gente tem dados para paginar, já que a gente leva em consideração que o valor default de paginação é 15 por página. Maravilha. Então, agora eu tenho 100 registros e, a partir desse momento, esse valor não pode ser falso mais. Não pode ser um array vazio, tem que retornar alguma coisa. Eu vou até fazer um dumper aqui, só para a gente ver. Por enquanto, vamos simplesmente rodar isso aqui. Ele vai falhar, esse segundo teste. Que legal, falhou. Tem que falhar mesmo, essa era a ideia. E, ok. Mas deixa eu ver se não tem um warning aqui. Fez para um array vazio, mas me retornou aqui.

**[01:44]** Veja que está retornando um objeto do módulo. A gente tem que fazer um casting ali. Beleza, maravilha. Então, ok, já falhou. Realmente tem que falhar. Agora, no items aqui, eu posso verificar se a quantidade de itens retornado é um total de 15. Poderia fazer um count aqui. Como estamos retornando esse valor, a gente agora pode validar item por item. Como a infinidade de testes agora é limitada. Por enquanto, eu vou comentar esse cara aqui. Eu vou criar outros testes. Então, eu vou pegar aqui agora o total. Qual que é o total? Até o método total. O total tem que ser 100.

**[02:31]** Esse cara aqui, para ver se passa. Perfeito, olha, já retornou o total certinho. Vamos pegar aqui o nosso adapter, ou a interface, tanto faz. Então, eu vou ler o total. O last page. Agora, o last page pode variar muito. Então, quando a gente não especifica a quantidade de default, o last page. A gente tem 15 dividido por 100, que dá um total de 6 páginas, 6 alguma coisa. Então, vai ter um total de 7 páginas, se eu não me engano. Last page, acho que vai ser 7. Vamos testar no A1 aqui. Podia dar um dump ali também, daquele response, que a gente teria essas informações. Olha só, não deu 7 páginas. Perfeito, é isso mesmo. O que mais a gente pode validar aqui? O first page.

**[03:20]** Tem que ser 1. Independente do caso, sempre vai ser 1. First page. É 1. Fazendo e testando, sempre. Opa, já falhou aqui, olha. Blanqueio nosso collection. First page não existe. Agora, tem que ver se meu erro está no repositório. O erro está aqui, teoricamente. First page, é first page mesmo. Mesmo, first page. First page não existe. Vamos ver se eu estou dando um erro aqui nele, ou lá no nosso adapter. Eu não encontrei o adapter.

**[04:11]** Se eu tenho muita informação, talvez eu não estou vendo aqui. First page, porque teoricamente o erro está sendo aqui. Certo? Vamos simplesmente fazer um bump desse cara, um DD dele, só para ver se o erro está realmente aqui. Coloco o valor ali, para ver. Teoricamente, first page não existe. Deixa eu ver se eu coloco ele como público. O paginator aqui, ele realmente tem esse first page. Ele tem sim, first page. Vamos ver o que é retorno. Não estamos falando o que é retorno.

**[04:58]** Mas é uma dúvida. Você pode ver que nesse link do paginator, a gente pesquisa, veja que ele extende várias outras coisas. Implementa várias interfaces. Ele pode estar em qualquer uma daquelas outras interfaces que ele extende aqui. Ou implementa. Vamos ver esse cara aqui. Enfim, se for navegar aqui, vai ficar a vida inteira e não vai achar onde está isso. Se não me engano, está certo. Depois a gente vê ele então. Então, por enquanto, não valido o first page. Porque teoricamente ele vai ser sempre 1. Então, por enquanto, eu pulo este. Vou deixar o comentário aqui. First page. 1. Aumento.

**[05:44]** Vamos para o próximo. A gente pula. O total perdido é 1. A gente pula. O total per page vai ser o valor default de 15. Também falhou. Está falando que o nosso total per page também não existe. O mesmo caso. Interessante. Não dá uma coisa batida aqui. Pagination. Certo. Não existe. Vou comentar ele e vamos para o próximo. Para entender o que está pegando.

**[06:30]** Porque o total e o last page trouxe certinho. 7. Próximo. Pagination. O próximo a gente tem que ir. Next page. Estou na página 1. Next page tem que ser 2. Não existe. Mesmo caso. Interessante. O próximo é o Previous page. Previous page a gente está na página 1.

**[07:18]** Previous page vai retornar NULL. Previous page. Pode retornar 1 também. Previous page. Next page.

---

← [Trabalhando com o padrão adapter para paginar os registros](../m09-camada-de-infra-de-planos/f340-m09-a15-trabalhando-com-o-padrao-adapter-para-paginar-os.md) · [Validando e convertendo os items paginados em stdclass](../m09-camada-de-infra-de-planos/f340-m09-a17-validando-e-convertendo-os-items-paginados-em.md) →
