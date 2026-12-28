---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - React.js (Front-end)"
modulo: "Upload"
aula: 2
titulo: "Upload List"
duracao: "07:39"
status: transcrita
conteudo_id: 10377
video_id: "83cfd2c1-7038-4f4e-859a-d5af79801c60"
temas: []
---

# Upload List

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - React.js (Front-end)](../f332-admin-catalogo-de-video-codeflix-react-js.md) › [Upload](f332-m07-upload.md)

← [Upload Accordion](../m07-upload/f332-m07-a01-upload-accordion.md) · [Upload LinearProgress](../m07-upload/f332-m07-a03-upload-linearprogress.md) →

## Transcrição

**[00:00]** Fala galera, como é que vocês estão? Eu espero que vocês estejam muito bem, eu estou muito bem, sejam muito bem-vindos, sejam muito bem-vindas a mais uma das nossas aulas. Galera, a gente vai dar continuidade aqui do tópico de upload que a gente já tinha iniciado na aula passada. O que a gente vai fazer agora é ver como é que vai ficar os componentes internos ali para a parte do upload em si. O que a gente tem que fazer agora é preparar o nosso arquivo aqui para ele renderizar uma lista e essa lista a gente vai ter dois comportamentos muito importantes. Se não houver nenhum upload, a gente não vai retornar nada, então a gente tem que preparar o componente para não existir, caso não exista nenhum upload na minha lista. E o que a gente tem que levar em consideração também é, no mobile, a gente quer tomar o maior espaço possível e a gente também quer sequencializar os itens de forma correta. Então, dito isso, vamos aqui comigo que a gente vai codar agora.

**[00:54]** Então, olha só, a gente parou aqui nessa última aula o nosso componente aqui. Então, vamos começar a fazer modificações desse componente para que ele fique mais adequado. Primeiro que o nome dele não é Acordeon, né? A gente vai chamar... nós teremos aqui uploads. Então, aqui eu vou ter uploads. Outra coisa que eu acho bem legal, se eu vier aqui e, vamos dizer que eu venha para um mobile da vida, ter aqui um tamanho muito pequeno, onde a gente vai ter aqui o nosso... tá vendo? Tem muito espaço aqui que não está sendo utilizado, né? Se não dá para ver, eu vou aumentar aqui, tá? Mas, basicamente, a gente tem todo esse espaço aqui do canto da página que não está sendo utilizado, isso não é ideal. Então, a gente tem que fazer uma modificação aqui para levar em consideração também o mobile. Então, para isso, eu posso simplesmente adicionar aqui uma condição de media query. Então, eu posso vir aqui e adicionar uma media query, por exemplo, para quando a gente tiver em qualquer outro tamanho acima de 600 pixels, eu vou dizer que, olha, eu vou colocar assim, qualquer tamanho acima de 600 pixels vai ser o tamanho em si do meu upload, vai ser 450 e aqui eu vou retirar essa opção, deixando o tamanho 100%. Então, o que isso vai fazer? Quando eu tiver com qualquer tela maior que 600 pixels, a gente vai ser 450 por padrão e, caso eu estiver no mobile, eu vou tomar o tamanho da tela inteira porque isso é mais conveniente, a gente tem menos espaço ali para preencher.

**[02:25]** Show de bola! Dito isso, outra coisa que a gente pode fazer, né? A gente pode remover essa ID aqui, a gente não vai utilizá-la. Outra coisa é, a gente pode remover aqui essa area control, a gente pode chamar de upload content. E aí, aqui na parte da tipografia, o que a gente vai fazer? A gente vai ter que ter uma lista e, para isso, eu vou vir aqui e vou trazer o componente list. Dentro do material UI, a gente também tem esse componente de lista, tá? Então, aqui dentro da documentação, a gente pode pesquisar por list e, olha só, é justamente para quando a gente quer listar elementos. Então, aqui o material UI tem itens que possam ser tratados como lista, é muito importante já porque ele já vem tanto acessíveis como eles também tem outros componentes para lidar com questões de responsividade. Então, para isso, olha só como ele lida. Ele tem o list e eu posso escrever como é que a minha lista vai ser apresentada e, dentro dela, tem um list item. Então, com isso, eu tenho aqui dentro de um list, eu poderia ter um list item aqui, por exemplo.

**[03:38]** Não vai importar. E esse list item aqui, a gente pode dar uma tipografia para ele. Agora, esses itens aqui, eles vão aparecer na lista, tá? Se eu vier aqui e repeti-los várias vezes, olha só que legal, a gente tem aqui uma lista na forma que a gente está precisando. Beleza. Dito isso, o próximo passo é, simplesmente, agora, pegar essa lista aqui e renderizá-la de acordo com a propriedade do meu upload. Então, já para preparar isso, o que é que eu vou fazer? Eu vou criar uma interface aqui, um tipo, né? Type upload, aliás, props. E aí, eu vou deixar ele aqui sem ninguém, por enquanto.

**[04:27]** Vou chamar só, tipo, upload. Vai ser, tipo, upload. A rede uploads. Ele pode ou não existir. Então, a gente tem que colocar aqui como opcional. E aqui, eu vou ter que ter o type upload. E, por enquanto, o que a gente vai precisar, no caso, é só o nome. E eu vou chamar, props. Esse aqui vai ser modificado, então, não se preocupe com isso. Como esse aqui é um componente funcional, a gente vai inferir as propriedades, né, de acordo. Então, a primeira coisa que eu vou fazer, eu vou tirar, não vou exportar como function, vou exportar como constante. E aqui, a gente dá um reactfc de funcional component, passa nessas props e agora eu tenho acesso aqui a uploads.

**[05:16]** Show! Com isso, a validação que eu vou fazer, antes de mais nada, é caso não exista nenhum upload. Então, a gente pode ver aqui, caso, se eu não tiver nenhum upload, vou retornar NULL. Então, se eu não tiver nada nessa minha lista de uploads, se essa lista de uploads não existir, ou se ela for zero também, né, no caso, aqui a gente poderia fazer essa verificação, a gente vai retornar NULL. E por que que isso é legal? Porque agora a gente pode enterar, né, vou fakear aqui alguns uploads e trazê-los aqui. Então, eu vou fazer o seguinte, eu vou vir aqui, remover esses itens, e agora a gente vai meio que percorrer o nosso uploads.map e agora eu tenho como vir aqui e trazer um ListItem passando aqui, aqui eu vou passar o upload.name e com isso, a gente já está percorrendo a lista corretamente.

**[06:25]** Show! Eu vou testar agora esse componente, eu vou passar aqui pra ele alguns uploads. Então, agora a gente vai vir aqui no nosso app e eu vou dizer que eu tenho um upload com o nome 1, 2, prontinho. E aí, agora aqui na nossa aplicação, olha só, eles estão sendo renderizados com uma lista da forma correta, da forma que era pra ser. E agora a gente pode passar eles como props. E isso é o que é mais importante agora nessa aula. Então, a gente já está fazendo a verificação, a gente já está cuidando do mobile também e a gente já está fazendo a nossa loop entre esses arquivos. O que a gente vai fazer agora é tratar do componente interno que a gente vai precisar utilizar pra mostrar o progresso, beleza?

**[07:11]** Então, na próxima aula a gente vai cobrir isso e eu acho que é isso, pessoal. Vou ficando por aqui, se tiver alguma dúvida, manda essa dúvida pra gente, é muito importante pra mim, é muito importante pra você. Então, por favor, não fica lá, mande aí as suas dúvidas, sugestões, me fala o que você está achando dessa aula, me segue em todas as redes sociais, Victor, MLK em todas elas, vou ficar muito feliz com o seu follow, com a sua mensagem, com o seu feedback. Eu vou ficando por aqui e eu vejo você na próxima. Até mais!

---

← [Upload Accordion](../m07-upload/f332-m07-a01-upload-accordion.md) · [Upload LinearProgress](../m07-upload/f332-m07-a03-upload-linearprogress.md) →
