---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 79
titulo: "Implementando o update com relacionamentos de gêneros"
duracao: "07:56"
status: transcrita
conteudo_id: 10150
video_id: "b031cbd1-0c4e-4036-a63b-20eea929d6a4"
temas: []
---

# Implementando o update com relacionamentos de gêneros

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Testando o Update com relacionamentos de gêneros](../m16-videos-use-cases/f336-m16-a78-testando-o-update-com-relacionamentos-de-generos.md) · [Testando o caso de id de gênero inválido](../m16-videos-use-cases/f336-m16-a80-testando-o-caso-de-id-de-genero-invalido.md) →

## Transcrição

**[00:00]** Opa! Pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Na tal, a gente vai dar para o segmento, na última aula a gente fez ali todos os preparativos para a gente trabalhar com o relacionamento dos germs IDs aí, do nosso update vídeo. E agora, então, a gente vai fazer de fato. Vamos então começar pelos erros aqui que estão dando de compilação. O primeiro é o update vídeo, porque ele não recebe um germ repository, a gente vai mudar isso agora. Vamos lá, então. A gente vai fazer esse cara receber um germ repository também. Vamos só quebrar para ficar melhor. E, e, germ repository, a gente chama de germ repository mesmo. E aí, a gente coloca aqui mais um cara que é o germ repository.

**[00:47]** Aqui. Germ repository. Ok. Opa! Só que esse cara é germ repository, né? Germ repository. Beleza. Bom, certinho aqui, então. Venho aqui, instancivei, e germ repository igual a germ repository. Belezinha. Então agora, o carinha que a gente estava tendo problemas aqui, já não vamos ter mais, né? Só ver o que ele está reclamando. Cannot convert from germ to Unit of Work. Eita. É, na verdade, vou alterar a ordem aqui. Vamos deixar os repositórios juntos, né? Beleza. E boa. Então, germ repository. Ok, deu certo esse. Vamos ver o outro aqui.

**[01:37]** Update Input does not contain a constructor that takes 9 arguments. Não tem um construtor aí que pega 9 argumentos, porque o nosso genraids ainda não existe lá. A gente vai lá agora, então, criar ele, já que não existe. Vamos lá. Ok. E o que a gente coloca, né? Vai ter uma lista de lists. List. List, né? Que vai ser o nosso genraids. E vai ser nullable. E por default vai ser null. Ok? Então, opa. Então agora a gente tem, né? Agora parou de dar o erro. E agora, em tese, ele vai, pelo menos, rodar o teste. Mas a gente vai ter alguns problemas com o teste, né? Porque algumas coisas ali que a gente colocou não é disso que está acontecendo. Vamos lá.

**[02:29]** E boa. Update Videos with Genraids. Ok. Genraids. Get Ids Listed by Ids. Aí vem a lista, né? Count 5 Ids. Aí o Id ali. É. Isso que ele está falando, né? Que não chamou, né? This setup was not meted. Esse setup aqui não foi chamado. Então, vai ser uns problemas que a gente tem, né? Então, para de fato implementar isso, cara, a gente vai pegar ali. Vamos lá no nosso create novamente. No nosso use case de create vídeo aqui. E a gente vai até pegar exatamente a ideia que a gente colocou aqui. Que é a ideia do validate and add relations. A gente vai pegar esse cara. Validate and add relations. E a gente vai levar para o nosso update vídeo.

**[03:18]** O nosso update vídeo aqui. E a gente vai criar um método privado. Validate and add relations por hora. Só o Genraids. Então, a gente arranca toda essa galera aqui. A gente pode até. É. Vamos arrancar mesmo que vai ser mais fácil. Vai ser melhor. Porque a gente vai refazendo. Arrancamos. Ok. E aqui ele vai pegar o vídeo, né? E aí para validar. Porém aqui, domain entity de vídeo. Eu acho que pode ser o vídeo direto. Acho que ele não vai pegar, né? Vamos tentar com o vídeo direto. Não vai pegar. Então, vamos criar aqui um domain entity. Mas só entender aqui o que ele está pegando. Vídeo. É o vídeo porque ele vai adicionar, né? Include Genraids e aí vai adicionar o vídeo.

**[04:17]** E aqui a gente tem um vídeo também, né? A gente só precisa chipar ele. Então, vamos lá. Domain não está aqui ainda. Use domain entities igual. Aí em vez de use case application a gente pega o domain.entity. Domain.entity. Boa. Ok. Então, agora aqui, né? Validate Genraids. Ah, sim. Esse cara ficou em uma função a parte. Vamos entender como que dá no Create Video esse carinha para o Outreach. Ah, verdade. Tem um cara a parte. É o cara que vai fazer a validação. Vamos pegar esse cara aqui também. E criar esse cara a parte aqui também. Opa. Na verdade eu acabei pegando o validate do categoria, né? Vamos voltar lá e pegar o validate Genraids.

**[05:17]** O cara de cima. Também aqui. Coloca em cima desse cara. Ok. Validate Genraids Ids. Persistent Ids. Genraids Impositores. Get Ids. Issue Ids. Genraids Ids. Release. Ok. E aí eu vou lá no Impositores e verifico. Eu verifico o que está batendo. Impulso Genraids Ids com os nossos Ids persistidos. Faço um Find All caso ele não encontre ali. É, isso. E na verdade eu dou a mensagem. Related Genraids Ids are Ids not found de acordo com o que veio. Então, beleza. Ok aqui também. Estou validando. Estou chamando o cara certinho. Estou colocando lá no vídeo se estiver tudo validado. Então, o que eu faço aqui vai ser logo depois do update. Vai ser isso. E aí a gente passa o input.

**[06:17]** Aí também a gente passa o nosso Cancelation Token, mas antes o vídeo. Vídeo e Cancelation Token. Vamos ver se tem um Update. Belezinha. Ah tá. Eu tenho que mudar né. Aqui já não é o Create Video é o Update. Que boa. Na verdade eu pus só Genraids, mas a gente vai mudar para Genraids Ids. Vamos lá no nosso Update Video Input. E aqui. Ah, mas não. O que a gente fez? Ah é. Genraids Ids. Beleza. Ok. Genraids Ids. Esse Input aqui está reclamando. Ah é. Novamente a mesma coisa que o Update.

**[07:05]** Bom, e em tese é isso. Vamos ver aqui se vai passar esse teste. Vai rodar. Vamos ver. E passou. Tudo que eu esperava que ele chamasse, ele acabou chamando. Ok. Na próxima aula a gente faz um teste só para validar essa questão do nosso Validate Genraids Ids aqui quando não der certo. Só para a gente confirmar que está tudo certinho. E aí depois na outra aula a gente parte para o Categories e também para o Cache Members. Bom, muito obrigado por estar comigo em mais uma aula e até a próxima. Abração. Valeu.

---

← [Testando o Update com relacionamentos de gêneros](../m16-videos-use-cases/f336-m16-a78-testando-o-update-com-relacionamentos-de-generos.md) · [Testando o caso de id de gênero inválido](../m16-videos-use-cases/f336-m16-a80-testando-o-caso-de-id-de-genero-invalido.md) →
