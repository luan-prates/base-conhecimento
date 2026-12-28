---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - React.js (Front-end)"
modulo: "Upload"
aula: 7
titulo: "Upload Slice Update Progress"
duracao: "09:49"
status: transcrita
conteudo_id: 10415
video_id: "5cf0ec98-1ddd-4e03-b998-8ad25b962cca"
temas: []
---

# Upload Slice Update Progress

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - React.js (Front-end)](../f332-admin-catalogo-de-video-codeflix-react-js.md) › [Upload](f332-m07-upload.md)

← [Upload Slice Remove Upload](../m07-upload/f332-m07-a06-upload-slice-remove-upload.md) · [Upload Slice Handle Uploads](../m07-upload/f332-m07-a08-upload-slice-handle-uploads.md) →

## Transcrição

**[00:00]** Fala galera, como é que vocês estão? Espero que vocês estejam muito bem, eu estou muito bem. Sejam muito bem-vindos, sejam muito bem-vindas a mais uma das nossas aulas. Vamos dar continuidade aqui ao nosso slides, na criação aqui de cada item do nosso slides, para que a gente possa controlar aqui os nossos uploads, beleza? Então, vamos dar continuidade aqui. Deixa eu mudar minha câmera, galera. Olha só, a gente está aqui. Na criação a gente adicionou item, a gente colocou remove item. Agora eu quero setar o progress, então eu vou chamar aqui de set, upload progress. E aí, o ideal seria que a gente tivesse aqui um tipo para representar o nosso upload progress aqui, porque ele vai conter. Eu vou até criar esse tipo logo.

**[00:49]** Então a gente vai ter que type upload progress, e aí eu vou simplesmente colocar maiúsculo. A gente vai ter um id, e a gente vai ter o progress head number. Beleza. Aqui a gente vai ter o upload state, upload progress, na verdade. Fantástico. Vou fechar aqui. Beleza. Aqui o que a gente vai fazer, eu vou pegar o id e o progress do meu payload. Então a gente vai desestruturar aqui, passando o id e o progress, e aí eu vou dar um find nesse elemento. Então imagina só que no nosso array a gente vai ter vários elementos sendo feitos uploads ao mesmo tempo, em concorrência, em paralelo.

**[01:36]** E eu quero adicionar a possibilidade dele, dentro do meu state, ele vai pesquisar qual upload tem o id, baseado nesse id. Então eu vou até chamar aqui de upload. Eu não vou nem dar um find index, eu vou dar só um find, que ele vai buscar dentro do meu state. Então, caso esse upload exista, eu vou dizer que o progress é o mesmo, e aí a gente tem aqui um mecanismo que eu posso utilizar dentro do meu estado para atualizar a nossa barra de progresso. Eu vou exportar aqui essa função também, então a gente vai ter aqui o nosso setUploadProgress. Então, com isso a gente já tem meio que as ferramentas necessárias para o nosso upload.

**[02:27]** E aí, com isso pronto, com essas três funcionalidades prontas, a gente pode começar a pensar, como é que eu vou adicionar elementos aqui na minha lista, como é que eu vou removê-los e como é que eu vou apresentá-los. Então o próximo passo é a gente poder criar aqui o nosso selector. O selector vai ser responsável por trazer aqui um pedaço do nosso arquivo, o nosso selector vai ser responsável por trazer aqui um pedaço do nosso state para quem for requisitar. Então eu vou vir aqui, olha só, eu vou criar o selector. E aqui a gente vai ter o nosso slice, a gente vai pegar esse slice e a gente vai dar um select nele.

**[03:20]** Aqui eu não gosto de colocar ele, a gente já tem isso tipado, então a gente tem o nosso footstate. E aqui ele já vai dizer quais são os nomes dos slices que a gente pode estar utilizando. Então aqui a gente tem o nosso upload slice e agora quem estiver utilizando esse selector, já vai trazer especificamente esse pedaço aqui do nosso store. Então o nosso store está super simples, só tem API, que tem todos os nossos notations, tem todos os nossos queries e tal. E tem um slice só que é o nosso upload slice, que é representado aqui agora. Show de bola. E onde é que a gente vai usar isso, Vitor? Olha só, a gente tem aqui o nosso componente de upload, por enquanto a gente passou esses elementos aqui direto para o nosso componente.

**[04:05]** Então o que eu vou fazer, a gente vai vir aqui no nosso app, eu vou deletar esse aqui, esse aqui não vai vir mais daqui, então não vai existir mais aqui, e agora eu vou adicionar esses elementos por aqui. Tá vendo que eu já tenho até comentado, já era antecipando que a gente viesse para cá. Então o que eu vou fazer? Primeiro, esse elemento não vai receber mais ninguém. Segundo, a gente vai trocar upload por upload list. Aqui embaixo também, no nosso map. Aqui a gente vai ter que importar o nosso selector de use app selector. Não importa direto o selector do react, do redux do kit, porque ele não vai estar tipado da forma correta.

**[04:52]** Aqui dentro de Rux a gente já tem o nosso use app dispatch e o nosso use app selector já tipado. Por isso que a gente utiliza eles, tá bom? Depois eu vou importar o meu selector em si, que é select aqui. Como eu mudei de nome eu vou vir aqui, e a gente tem o nosso select uploads. E a gente vai vir aqui no nosso select uploads, e agora ele vai representar o nosso selector. Ou seja, quando eu tiver um item dentro do meu state, ele vai aparecer aqui. E quando não houver, a gente não vai mostrar mais ninguém. Vou salvar, e olha só. Então aqui, pode não estar aparecendo, mas olha, o nosso elevator já está escondido. Então a gente criou o selector e representa a nossa parte do estado.

**[05:43]** E a gente já está utilizando ele aqui dentro. Outra coisa que eu fiz, comparado a aula anterior, eu trouxe o linear progress pra cá. Então o nosso linear progress eu deletei, aquele export com os números lá mudando, porque a gente não vai precisar, a gente só vai precisar exportar esse componente aqui. Eu trouxe ele pra dentro da nossa list. Outra coisa que eu posso fazer aqui, agora eu tenho acesso ao nosso upload field. Então quando eu adicionar um item pra cá, ele vai aparecer dentro da nossa listagem. Vamos voltar aqui no nosso create. Eu tinha deletado, eu vou retornar nosso mock só pra gente ver ele funcionando. Então olha só, o que vai acontecer? Eu vou fazer o seguinte, pra fazer o mock do progress, eu vou adicionar um upload.

**[06:35]** Então a gente vai aqui em mock, progress. E aí a gente vai colocar aqui no timeout. E aí no lugar de add upload, o que a gente vai fazer? Eu vou importar ele aqui como setUploadProgress. E essa é a função que eu quero disparar aqui a cada segundo. Só pra gente dar a forma correta, a gente vira aqui e tipar ele. Então aqui o nosso upload progress a gente vai ter o nosso id e o valor do nosso progress.

**[07:21]** Eu posso simplesmente criar uma variável aqui, eu chamo ela let progress igual a zero. E aqui eu vou iterar essa variável. Vai ser progress mais 10. E aí, por último, depois de 3 segundos eu vou remover. Então por um segundo aqui eu vou chamar o meu progress pra 100% na verdade. E depois eu vou removê-lo. Então vamos ver o que isso vai criar aqui na nossa interface. Adicionei um item, adicionei o progress 100%, removi o item.

**[08:07]** Fazer isso de novo, vamos rápido. Olha só. Então agora a gente tem aqui todos os nossos actions trabalhando de forma conjunta. Pra que a gente possa, de fato, ter ali a progressão dos nossos uploads. Então a gente pode simplesmente até vir aqui, eu poderia mostrar um slide aqui pra gente voltar. Está na nossa interface, olha só que legal. Por isso que eu gosto muito do Redux, ele permite que a gente faça essa parte de viagem aqui no tempo. Olha só. Eu adicionei o upload, foco aqui, deixa eu aumentar aqui o tamanho. E aí, um segundo depois, olha só. Eu fui de 0 a 100%, que foi o progress, eu coloquei o progress todo.

**[08:52]** E depois quando eu removi esse arquivo, quando o arquivo terminou o download, depois de remover, o componente já sabe como renderizar e ele já sabe que ele deve desaparecer. Perfeito. Então, com isso a gente já tem aqui os nossos seletores e as nossas funções trabalhando aqui de forma conjunta. A gente molcou elas aqui só pra testar, pra ver como é que ficaria a utilização de vocês. Eu mostrei até como é que vocês poderiam utilizar o Redux pra fazer esse debug, tá bom? E aí agora, o que a gente vai fazer, na próxima aula a gente vai começar a ver como é que eu vou, de fato, conectar isso com o meu formulário e depois como é que eu passaria isso pra uma API, beleza? Então é isso galera, eu espero que vocês tenham gostado dessa aula. Se ficou alguma dúvida, não deixe de mandar sua dúvida, tá? Isso é muito importante.

**[09:39]** Manda feedback também, eu fico muito feliz de saber do que você tá achando das aulas. Eu vou ficando por aqui e eu vejo você na próxima. Até mais.

---

← [Upload Slice Remove Upload](../m07-upload/f332-m07-a06-upload-slice-remove-upload.md) · [Upload Slice Handle Uploads](../m07-upload/f332-m07-a08-upload-slice-handle-uploads.md) →
