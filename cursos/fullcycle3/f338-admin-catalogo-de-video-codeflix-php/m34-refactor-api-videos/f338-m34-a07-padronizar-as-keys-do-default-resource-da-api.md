---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Refactor api videos"
aula: 7
titulo: "Padronizar as keys do default resource da api"
duracao: "05:49"
status: transcrita
conteudo_id: 9321
video_id: "56e2cfbc-2e7e-43d6-9be0-52f21cccc325"
temas: []
---

# Padronizar as keys do default resource da api

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Refactor api videos](f338-m34-refactor-api-videos.md)

← [Usar api adapter em todos os responses](../m34-refactor-api-videos/f338-m34-a06-usar-api-adapter-em-todos-os-responses.md) · [Usar adaptador da api com status code personalizado](../m34-refactor-api-videos/f338-m34-a08-usar-adaptador-da-api-com-status-code.md) →

## Transcrição

**[00:00]** E agora, a gente vai pegar o nosso default resource e padronizar todos os retornos, então ou seja, onde tiver ali o padrão snack email case, nós vamos converter isso para o underscore. Então vamos deixar tudo minúsculo e cada derivação de nome a gente coloca o underscore. Então é assim que a gente vai fazer. Então ou seja, esse yearlounder tá errado, o creater tá errado, o castmembers tá errado, videofile e assim por diante. Então vamos resolver isso. Então como a gente jogou tudo pra cá, ficou mais fácil a gente trabalhar. Primeira coisa, aqui eu posso receber um array ou uma collection. Então na via das dúvidas, eu vou converter isso aqui para uma collection. Por que? Porque fica mais fácil de trabalhar. Não que eu receba uma collection, na verdade eu não recebo uma collection, recebo um objeto. Então de qualquer forma eu vou converter isso aqui para uma collection. Então o nosso toArray aqui.

**[00:47]** Então vou deixar esse array return aqui só pra gente demonstrar. Vou chamar aqui de collect. Beleza? Como eu convertei esse dado pra uma collection, agora eu tenho todos os metros de collection que eu largo pra usar. Então eu tenho um map. Eu posso tirar o map, mas temos esse aqui que é o que eu quero, que é o map.widthCase. Aqui a gente passa uma função de callback. Na função de callback, veja que o primeiro valor é o value, é o valor que tem em cada item. O que a gente tá fazendo? Percorrendo cada item que a gente tem. Ou seja, estou listando vários registros, então estou percorrendo cada registro ali. Vou passar a função de callback, aqui eu pego o nosso value, e nós temos o nosso key. Se eu tivesse o map, eu teria apenas o value.

**[01:33]** Beleza, aqui é só pra demonstrar o que eu vou fazer. Vou deixar assim pra ficar melhor. Ok. Então aqui eu só vou dar um dd na key pra mostrar o que nós temos. Podia dar um vardampo só pra gente ir entendendo aí de novo. Vou dar um dd na key pra saber o que tá chegando aqui, vamos rodar aqui, ctrl alt f, e veja que eu peguei o nosso id. Beleza, aqui agora, por hora, mesmo dando erro, eu vou colocar um echo, e aqui eu vou catenar só com PHP, beleza, só pra gente ter um debugzinho aqui. Então, agora aqui o teste novo, só pra mostrar o que nós temos.

**[02:21]** Deu uma porrada de erro, não tem problema. Deixa eu ver se tá em algum lugar o nosso debug. Ele não chegou a mostrar o que eu queria, mas não tem problema. Eu queria mostrar que aqui, na key, a gente tem as colunas, e no value, nós temos o próprio valor. Então, o que eu preciso fazer? Eu preciso trabalhar nessa key e convertê-la pro padrão que eu quero. Então, no final aqui, como a gente ensinou os map keys, eu vou retornar, se eu fizer isso aqui, eu posso retornar aqui, retornar aqui, e o value. Isso daqui não vai mudar nada, a gente fez o mesmo, ou seja, tá da mesma forma, simplesmente percorri item por item, mas não mudei nada.

**[03:09]** E aqui eu já posso retornar esse nosso collection direto. Deixa eu melhorar essa orientação. Beleza? Então tá feito. Já tô retornando direto, mostro até remove esse return aqui, e vamos testar de novo. Vai ter aquele errinho ainda, mas veja que tá exatamente como a gente precisa. Ou seja, tá percorrendo cada item ali. Fica só naquele nosso dump, que a gente deixou com o nosso próprio API. Cadê, cadê, cadê? Cadê o show? Aqui ó. Esse dumpzinho aqui que tá mostrando. Vou deixar ele aqui, porque ele vai ser necessário pra gente ver que realmente aplicou, no final do som descontecionado. Mas o que é que eu vou fazer? Vou converter essa key aqui pro padrão que eu preciso.

**[03:56]** Então, key, o que é que eu vou fazer? Eu vou reescrever essa variável key, mas vou tirar do início dela qualquer letras que tiver. Fica um trim, um ltrim no final, ou simplesmente um trim. Vou converter tudo pra minúsculo. Então, str to lower. E aí dentro eu vou aplicar uma expressão regular. Deixa eu copiar aqui pra adiantar pra gente. Vou pegar um pragmat. Tenho aqui um exemplo. Onde eu tô pegando aqui e simplesmente convertendo aqui, ou colocando o underscore. Uma expressão regular, você pôs um teste naqueles sites de expressão regular, enfim.

**[04:42]** E tá feito. Isso resolve pra gente esse caso. Vamos testar agora? Vamos dar um ctrl alt f aqui de novo. Vê que agora passou todos os casos, e aqui tá nosso response. A gente converteu a key exatamente como tem que ser. Simplesmente a gente fez um map aqui, só pra exemplificar. A gente fez um map, utilizando um map of keys. Pegamos o value. A gente não mudou nada no value, poderia mudar aqui o value, fazer o que eu quisesse, tirar espaço nisso, enfim. E na nossa key, eu simplesmente converti. Então, feito isso, resolveu o nosso problema. E a gente agora tem o nosso response exatamente como tem que ser. Ou seja, vou até dar um ctrl z aqui, pra mostrar aqui o nosso teste.

**[05:28]** A gente não mudou nada, pelo menos nesse teste aqui nessa parte. Ele continua exatamente como tem que ser. E a gente simplesmente trabalha o nosso resource pra atender o teste. Então, o nosso PassedEffector tá certinho. Veja que o nosso video API test, não tem nenhuma mudança nele. Então, a gente tá seguindo em base aqui exatamente como tem que ser.

---

← [Usar api adapter em todos os responses](../m34-refactor-api-videos/f338-m34-a06-usar-api-adapter-em-todos-os-responses.md) · [Usar adaptador da api com status code personalizado](../m34-refactor-api-videos/f338-m34-a08-usar-adaptador-da-api-com-status-code.md) →
