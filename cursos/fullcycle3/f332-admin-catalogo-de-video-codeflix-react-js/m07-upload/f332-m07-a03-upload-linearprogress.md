---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - React.js (Front-end)"
modulo: "Upload"
aula: 3
titulo: "Upload LinearProgress"
duracao: "08:00"
status: transcrita
conteudo_id: 10378
video_id: "1e265066-62e3-4472-b049-012bb9e72d8d"
temas: []
---

# Upload LinearProgress

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - React.js (Front-end)](../f332-admin-catalogo-de-video-codeflix-react-js.md) › [Upload](f332-m07-upload.md)

← [Upload List](../m07-upload/f332-m07-a02-upload-list.md) · [Upload Slice](../m07-upload/f332-m07-a04-upload-slice.md) →

## Transcrição

**[00:00]** Fala pessoal, como é que vocês estão? Espero que vocês estejam muito bem, eu estou muito bem, seja muito bem-vindo, seja muito bem-vinda a mais um das nossas aulas. Então, o que que a gente vai fazer hoje, galera? A gente vai continuar ali o nosso painel de upload, onde a gente vai mostrar o progresso de cada upload. Então, vocês viram ali que a gente já colocou da propriedade que a gente vai ter uma variável ali, uma prop de progresso, que vai ser aquela barrinha que vai mostrar qual vai ser o progresso em si do upload do arquivo. Dito isso, o que a gente tem que fazer agora é achar uma maneira de demonstrar esse progresso utilizando algum componente do Material. Então, a gente vai focar nisso nessa aula e como é que a gente vai utilizar o React para meio que marcar os valores, enquanto a gente não tem o nosso Slice pronto.

**[00:46]** E aí, a gente consegue conectar os pontos. Então, vem aqui comigo e vamos codar, porque eu quero mostrar para vocês como é que a gente vai fazer isso. Então, olha só, a gente está aqui no nosso VSCode e, por enquanto, o que eu quero mostrar para vocês dentro do Material, a gente tem um carinha chamado progress. E esse progress são indicadores de progresso. Eles podem ser de forma circular, como eles podem ser lineares. Olha só, isso aqui é o que a gente está procurando. E no linear, a gente pode ter a opção com o label, que é justamente o que eu quero. Então, esse linear com o label, ele vai ter um label aqui que vai denominar o progresso. Esse progresso que vem o nome progress linear. E a gente vai ter a opção withLabel passando ali um valor de progresso.

**[01:35]** E aí, ele é bem configurado. Eu recomendo que vocês olhem aqui quais são essas opções, porque o Material.y está bem legal, está bem completo. Dito isso, o que a gente vai fazer? Vamos analisar como é que esse componente é implementado. Então, a gente tem aqui o nosso progresso linear com o label. O componente em si é super simples e a gente vai poder aproveitar muito dele. Então, basicamente, ele é uma box. E essa box é um texto passando ali o nosso determinante, passando o nosso progresso e passando o valor da própria ali que ele está recebendo como um value. Então, aqui, olha só, a gente tem um componente e eu vou praticamente poder aproveitar tudo dele para criar o nosso. Então, vamos fazer isso agora.

**[02:21]** Eu já criei aqui um componente dentro da nossa pasta de componentes chamada progress. Eu vou simplesmente trazer esse componente para cá e vamos aqui fazer a nossa modificação. Esse aqui é um componente simples. Então, como props, a gente tem aqui o nosso linear progress props. A gente pode importar ele aqui do Material.UI e concatenar com esse value aqui. Então, uma das coisas legais que a gente poderia fazer é simplesmente criar um... A gente poderia modificar esses tipos depois e extrair eles aqui. Eu não vou me preocupar com isso agora. Vamos fazer os importes aqui dos box e do linear progress do Material.UI.

**[03:07]** A gente tem aqui a tipografia também. E, com isso, a gente já tem um componente aqui. É bem legal. Como o nosso componente também é chamado de linear progress with label, no caso, eu ainda vou precisar de alguém que faça uso dele para que a gente possa instanciar ele e passar valores. No nosso caso, a gente ainda não tem o Slice sendo conectado. Então, para isso, eu quero ver como é que esse componente reagiria. E, para isso, eu vou criar um outro componente que vai mockar essa ação dele. Então, a gente vai criar o export component.

**[03:53]** E aqui, na verdade, vai ser export function linear. E esse aqui vai ser a função. Com isso... E aí, aqui, a gente vai fazer o que? Eu vou criar um state, vou chamar de progress. Então, eu vou fazer post. Progress, eu vou colocar 10. A gente pode trazer o useState do React direto. Fazer esse import maravilhoso aqui.

**[04:39]** Aqui a gente pode ter um userEffect. Também do React. No qual a gente seta um timer. Então, aqui a gente vai ter um const timer vai igual setInterval. Aqui a gente vai dar um setProgress. E aí, a gente vai simplesmente fazer uma conta de cada 8 segundos. Eu queria que ele completasse tudo. Então, aqui eu só vou passar um setProgress. Simplesmente fazendo um loop ali. Tipo, cada iteração ele vai dar o progress anterior mais 10 até chegar em 100. E quando chegar em 10, ele vai simplesmente retornar para o valor inicial. Então, aqui a gente dá um return. Para fazer a limpeza aqui do nosso intervalo.

**[05:28]** E esse userEffect, ele não tem dependência de ninguém. Por último, a gente pode retornar um box. O nosso linear progress withLabel. Então, aqui eu vou simplesmente dar um return. E aqui a gente retorna esse nosso componente. Isso é legal porque basicamente simulando como seria essa ação. No caso que a gente tivesse esse componente de fato passando essas propriedades. Quando a gente tiver o valor do progress, eu posso simplesmente retornar. Fazer a chamada desse componente aqui. E vai estar tudo certo. Por enquanto, para a gente testar para ficar visual. Eu acho bem interessante essa abordagem. Vou salvar. E agora dentro do nosso uploadList. Olha só. O que eu vou fazer? Eu vou vir aqui dentro do nosso uploadList.

**[06:14]** E o que eu vou fazer aqui? Eu vou chamar esse meu... A gente vai ter aqui um listItem para ele. O que a gente vai ter aqui também, na verdade, dentro dele. Porque eu não posso ter um listItem sendo filho de outro listItem. A gente vai ter um box. Esse box vai ter um aqui. Esse aqui vai ser o index. Aqui dentro a gente tem o nosso listItem. E aqui em seguida a gente vai ter outro listItem. Na verdade, o nosso linearVolumeFlavor. Vou importar ele aqui.

**[07:00]** E o que eu posso fazer? Eu posso até equilibrar um pouco desse listItem anteriormente. Porque aqui a gente vai ter um nome com tipografia. Vai ficar melhor assim. E aí, olha só. Aqui a gente tem agora o nosso linearProgress. Então aqui dentro do nosso acordeão. A gente tem os nossos itens aqui. Os nossos uploads. 1, 2, 3. E a gente tem o nosso progress linear aqui sendo exibido. Como eu falei para vocês. De 10 a 100. E aí ele zera depois e retorna para o estado inicial. Beleza? Então é isso, galera. Eu espero que você tenha curtido essa aula. Me fale se ficou alguma dúvida. Se ficou alguma dúvida, não deixe de mandar para a gente. Mande aí os comentários do que vocês estão achando dessas aulas.

**[07:45]** Das feedbacks. Do que a gente está curtindo. Do que você acha que pode melhorar. Manda aí que eu vou ficar mega feliz. Me adiciona também em todas as redes sociais. É VitorMLNK em todas elas. Eu vou ficando por aqui e vejo você na próxima aula. Tchau.

---

← [Upload List](../m07-upload/f332-m07-a02-upload-list.md) · [Upload Slice](../m07-upload/f332-m07-a04-upload-slice.md) →
