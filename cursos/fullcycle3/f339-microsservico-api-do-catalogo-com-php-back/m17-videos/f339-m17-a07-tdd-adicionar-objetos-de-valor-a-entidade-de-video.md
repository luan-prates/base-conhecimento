---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Videos"
aula: 7
titulo: "TDD adicionar objetos de valor a entidade de video"
duracao: "10:33"
status: transcrita
conteudo_id: 11688
video_id: "31e7664f-aecc-4d1f-b849-b5eb614e982e"
temas: []
---

# TDD adicionar objetos de valor a entidade de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Videos](f339-m17-videos.md)

← [Testar os métodos de adicionar e remover itens relacionados da entidade](../m17-videos/f339-m17-a06-testar-os-metodos-de-adicionar-e-remover-itens.md) · [Alterar e testar o estado da entidade](../m17-videos/f339-m17-a08-alterar-e-testar-o-estado-da-entidade.md) →

## Transcrição

**[00:00]** Um comportamento bem comum nessa nossa entidade de vídeo aqui é, por exemplo, a gente cria a nossa entidade com as opções, as informações realmente são obrigatórias, por exemplo essas aqui, mas, depois que essa entidade é criada, por algum motivo a gente precisa sim adicionar essas nossas outras informações, como por exemplo a thumb, a thumbhav, o banner file, o trailer file, o video file e por aí vai. Então o que a gente tem que fazer? Eu tenho que ter métodos aqui para adicionar isso, ou seja, para adicionar essas opções. Vamos começar aqui pelo nosso teste, aqui ó, teste de, por exemplo, edge, o primeiro objeto de valor que eu vou trabalhar aqui, thumbfile, então edge, thumb, file, e vídeo.

**[00:55]** Então a gente adiciona a thumb, como faço aqui ó, diz, vídeo, vamos ter um método edge, thumb, file, e aqui eu preciso passar um objeto de valor, que é justamente o nosso image, e o que o nosso objeto de valor espera? Um path, nesse path eu passo o path de imagem, então path barra image.cng, beleza, uma vez que eu ccei, o que é que eu vou fazer? Vou fazer um teste antes, para ver o que estava vazio, expect, passo diz, o jeito é criar um acessório, ou seja, um método para retornar isso para mim, um get, retorna justamente a thumbfile, vídeo, thumb, file, subi, no, depois que eu vou adicionar, aqui o que eu espero, eu espero nesse caso, que seja um instanceof, uma instância de image, nosso objeto de valor, ou seja, tem algum valor aqui, e se eu tento acessar esse cara, thumbfile, dentro ele tem um path, um método path, esse cara tem que ser uma, vou verificar se é string, porque até um teste eu falei que era string, mas eu vou verificar se é retornar

**[02:37]** exatamente a imagem que eu passei, maravilha, vamos testar esse aqui, olha, falhou, provavelmente porque a gente não criou o nosso método edge, thumb, file, então vamos definir esse nosso método aqui, edge, thumb, file, vamos ver aqui no final, a gente já definiu o que eu vou ter que ter aqui, posso até falar o nome do parâmetro que eu vou receber, por exemplo, pode ser thumbfile, eu falo que a gente vai ter um parâmetro do tipo image, que é nosso objeto de valor, com o nome de thumbfile, assim que o teste definiu, agora faço um teste, thumbfile recebe thumbfile, rodou esse teste, verifico se passou, passou, maravilha, agora vamos ver para os outros também, agora a gente adiciona o thumbhouse, beleza, e o

**[04:20]** pass, beleza, vai falhar, porque não existe esse método, olha aqui, falhou, tem que falhar mesmo, eu venho aqui e crio o método, thumbhouse, eu volto aqui, passou, e por último, não por último, mas agora os demais, vamos adicionar agora o banner, na mesma pegada, tem que ser nu, vamos adicionar o nosso banner, beleza, então esse é o nosso banner, rodou, provavelmente vai falhar, mas se eu vier aqui agora e adicionar o nosso headbanner, aqui já deve passar, perfeito, agora falta só fazer para vídeo, posso copiar aqui,

**[06:05]** vídeo, agora no caso é de mídia, o próximo é o trailer, é de mídia, trailer, primeiramente eu pego o nosso vídeo, é um pouco diferente esse caso aqui, vamos adicionar agora o nosso trailerfile, o nome do nosso banner vai ser trailerfile, agora vamos adicionar um novo mídia, que é de valor mídia, com mídia as opções são diferentes, o que com mídia a gente passa, no primeiro parâmetro a gente passa o filepath, o próximo é o mídia status, a gente passa o status completo, maravilha, e por último é o encoded path, que é opcional, eu posso passar um path, perfeito, adicionamos aqui, posso acessar a instância de mídia,

**[07:48]** vou ver se adicionei, tem que ser uma instância de mídia, e se eu tentar acessar o path, no meu caso eu tento acessar aqui, o filepath, tem que devolver exatamente esse filepath daqui e posso acessar os outros também, vou testar aqui o mídia status, o mídia status tem que devolver exatamente o mídia status que eu passei, completo, e o encoded path, tem que ser esse daqui, provavelmente vai falhar, porque esse método não existe, falhou, vamos aqui adicionar o nosso novo método, addTrailerFile, a gente recebe o mídia, o nome do parâmetro é definido como TrailerFile, perfeito, eu volto aqui de novo, passou, aqui basta simplesmente duplicar, e agora a gente vai adicionar a mídia vídeo, o nome do parâmetro aqui mesmo, da propriedade é VideoFile, vamos adicionar aqui um novo VideoFile, recebe o meu mídia, só mudar esse status aqui para

**[09:41]** ser diferente, muda ele para um Dente, beleza, aqui está certo, agora é só criar um método aqui na nossa entidade. Passei todos os testes agora, deixa eu rodar aqui todos os testes, o vídeo vai passar tudo certinho, é isso aí, então a gente criou esses novos recursos aqui para adicionar as mídias ao vídeo, então não só mídia de forma geral, mas mídia e imagem, ou seja, adicionar esses objetos de valores.

**[10:32]** É isso aí, e bora continuar.

---

← [Testar os métodos de adicionar e remover itens relacionados da entidade](../m17-videos/f339-m17-a06-testar-os-metodos-de-adicionar-e-remover-itens.md) · [Alterar e testar o estado da entidade](../m17-videos/f339-m17-a08-alterar-e-testar-o-estado-da-entidade.md) →
