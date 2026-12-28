---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres API - Interface Adapters"
aula: 26
titulo: "Testando a Ordenação do ListGenres"
duracao: "08:04"
status: transcrita
conteudo_id: 8816
video_id: "cdde2963-58b7-4d66-8587-68e4da0ae0ba"
temas: []
---

# Testando a Ordenação do ListGenres

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres API - Interface Adapters](f336-m10-genres-api-interface-adapters.md)

← [Testando a busca textual do ListGenres](../m10-genres-api-interface-adapters/f336-m10-a25-testando-a-busca-textual-do-listgenres.md) · [Testando o retorno dos relacionamentos](../m10-genres-api-interface-adapters/f336-m10-a27-testando-o-retorno-dos-relacionamentos.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E bom, vamos lá para o seguimento então. Nessa aula aqui, a gente vai então fazer a questão da ordenação. E novamente, a gente vai pegar de uma boa base o nosso teste de integração, que já foi feito, né? Vamos pegar aqui, esse carinha, e ver como que foi feito aqui a ordenação. Ordered, e aqui, vou pegar novamente esses caras, ok, pegar aqui esses dois carinhas, Ok, aqui ele gera exemplo list, belezinha. Aqui a gente não vai trabalhar com as nossas categorias ainda. Ah, vamos ver, ok. Vou precisar também, né, para a ordenação aqui, a gente tem um carinha, que foi esse cara, né?

**[00:48]** Fixer, Clone, Generalist, Ordered. E aí, a gente acaba testando um pouco diferente. Mas vamos primeiro então focar ali no Arrange, né, e no Act. Então, vamos voltar aqui, List, API Test. E esse carinha, eu vou duplicar. E aqui, então, vai ser o nosso List, Ordered. Está ordenado, ok. Vou tirar aqui esses carinhas aqui. Opa! Não era para tirar esse aqui não. Vamos voltar aqui. Tirar esses carinhas. E colocar os nossos parâmetros. E tirar também esses parâmetros aqui, e colocar aqueles que a gente pegou lá.

**[01:35]** Perfeito, é só isso que a gente vai precisar aqui, por enquanto. Aqui, então, eu vou gerar, na verdade, 10 randômicos, ok, 10 itens randômicos. A página, bom, pode ser a página mesmo, vou pegar, já que eu vou gerar 10 itens, vou pegar os 10. Só quero validar a mesma ordem ali. O Search aqui, eu já não preciso mais dele. Na verdade, o que eu vou precisar vai ser do Order aqui, na verdade, do Direction, Dir, ok. E esse Dir, ele vai ser baseado no nosso Order, né, no Search Order. Então, o que eu poderia fazer aqui é o nosso Order igual, igual a Ask, vai acabar chamando, né, o nosso Search Order ponto, opa, ponto, tem que trazer ele, beleza, Search Order ponto aqui, vamos ver se ele traz, ponto Ask, né.

**[02:38]** Do contrário, é o Search Order ponto Ask. Search Order ponto Ask, beleza. Então, ok, e também, qual é o campo que eu vou estar filtrando? Então, vai ser o Input ponto o nosso Search, que é o campo, ok, que vai ser o nosso Order, na verdade, Order By, perdão, Order By, certo. Então, ok, já tenho esses dois caras, vou mandar lá no General, ele vai me retornar. Então, aqui o total, eu já sei que vai ser 10, ok, aqui também vai ser 10, belezinha. E, bom, o que eu preciso mesmo agora é fazer aquela ordenação que a gente tem lá. Vamos pegar aqui, vir aqui no nosso ListGeneralTest e copiar esse cara.

**[03:28]** Copiar esse cara e também copiar esse carinha aqui. Ok, vamos voltar aqui. Aqui, então, a gente vai lá na nossa fixer, que é essa fixer aqui, ok, acessar ela. Perfeito, já tem aquele método que a gente colocou aqui, vamos colocar novamente esse novo método. Perfeito, uma List, né, clona a General List Order, ela vai clonar a General List Ordenada. Aqui eu vou chamar o Search Order. Ok, aqui é o que estava fazendo ali mesmo, está tranquilo, a gente não precisa checar muito, beleza. Então, aqui, a gente já está trazendo esse cara, a gente precisa agora puxar ele ordenado, né.

**[04:17]** É esse carinha aqui mesmo. Vixe, não, na verdade é nesse carinha aqui do final. Esse carinha aqui, né. Então, até aqui tudo certo. Aqui, na hora que eu vou fazer a verificação, então, eu trago os carinhas ordenados. Então, vai ser assim. var spec.order.list e aqui eu passo o nosso, ah, esse OrderEnum, na verdade, esse carinha que eu fiz aqui, eu vou pegar ele no OrderEnum, que vai ficar mais fácil. Aqui, var order enum, igual esse cara, beleza. E aqui eu passo o OrderEnum, então. E aqui eu passo o OrderEnum também.

**[05:06]** Ah, já vai estar, né, ok. E bom, uma vez que eu peguei ordenado, na sequência, eu vou fazer igual a gente fez aqui também, né. Eu não vou fazer aquele carinha que a gente tem lá. Vai ser um carinha assim. Ok. Então, esse OutputItem vai dar erro, né. Na verdade, eu preciso fazer isso aqui. var OutputItem igual a o nosso expected. Minto, na verdade, o nosso OutputData, né. Output.Data. E eu pego aquele item específico que está ali no índice. Ok.

**[05:52]** E vou bater ele aqui pra checar, fazer a checagem. Vou apagar esse ponto em virgula também. Vou passar o 1 a 1 testando. E vamos ver se vai dar certo agora. Vamos lá, vamos rodar. Esse carinha aqui, o nosso TestListOrdered. E vamos ver. Opa, teve um pequeno erro. Vamos ver o que houve. Ah, claro, né. Aí, agora sim. Vamos ver.

**[06:46]** Já pararam pra rodar. Ok, rodando. Perfeito. Passando, passando, passando e passando. Perfeito, então. Ah, na verdade, SearchByText, que eu acho que ficou errado, né. Esse cara aqui, na verdade, é o nosso...

**[07:32]** Se eu clicar em um aqui, eu posso ver que ele foi o CreatedAsk e o Ask, né. Eu apenas esqueci de alterar aqui em cima o nome dele. ListOrdered. Bom, é perfeito, então. Bom, a nossa lista está ordenada também, testada. Ok, na próxima aula a gente testa ali também pra ver a questão. Bom, vamos criar uns itens com relacionamento e checar se o retorno deles estão trazendo o relacionamento certinho também. Beleza? Muito obrigado por estar comigo mais nesta aula e até a próxima, hein. Valeu, abração.

---

← [Testando a busca textual do ListGenres](../m10-genres-api-interface-adapters/f336-m10-a25-testando-a-busca-textual-do-listgenres.md) · [Testando o retorno dos relacionamentos](../m10-genres-api-interface-adapters/f336-m10-a27-testando-o-retorno-dos-relacionamentos.md) →
