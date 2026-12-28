---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - React.js (Front-end)"
modulo: "Videos"
aula: 26
titulo: "Vídeo Drawer Responsive 3"
duracao: "06:06"
status: transcrita
conteudo_id: 10318
video_id: "fcff3148-f835-4424-9def-b41030e43fce"
temas: []
---

# Vídeo Drawer Responsive 3

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - React.js (Front-end)](../f332-admin-catalogo-de-video-codeflix-react-js.md) › [Videos](f332-m06-videos.md)

← [Video Drawer Responsive 2](../m06-videos/f332-m06-a25-video-drawer-responsive-2.md) · [Vídeo Unique Categories 1](../m06-videos/f332-m06-a27-video-unique-categories-1.md) →

## Transcrição

**[00:00]** Fala galera, como é que vocês estão? Eu espero que vocês estejam muito bem, eu estou muito bem, sejam muito bem-vindos, sejam muito bem-vindas a mais uma das nossas aulas. Então galera, vamos finalizar aqui agora a parte da barra de navegação ali, o nosso drawer, tá? O que ficou faltando na última aula foi só utilizar a parte dos links, né, que a gente simplesmente colocou textos lá. E aí eu quero mostrar pra vocês rapidinho como é que a gente finaliza ela, pra que a gente possa passar ali de volta pro nosso formulário de vídeos, que é a nossa programação normal agora. Então, vem aqui comigo e vamos lá codar, beleza? Olha só. Então, vou aqui mudar minha tela, olha só, esse aqui é o nosso componente, olha só que legal. Tirando aqui a parte dos links, né, que ficou um pouco um em cima do outro aqui, o que acontece é a nossa funcionalidade em si já tá sendo bem legal, a gente já tem aqui o nosso tema funcionando corretamente, e os links agora a gente precisa modificá-los, tá bom?

**[00:55]** Então, vamos ver aqui no nosso layout, aliás, não no nosso layout, no nosso responsive drawer. A razão que a gente tá tendo essa diferença é simplesmente porque aqui a parte de lista a gente tá tratando de uma forma um pouquinho diferente. O que eu quero, na verdade, é que esses itens aqui eles sirvam como um link. Então, a primeira coisa que a gente vai fazer, eu vou importar um link, e o nosso link aqui ele vai vir do react-router-dom. Então, eu botei um link, deixa eu ver aqui... Ah, já tá importado, perfeito.

**[01:41]** E aí a gente vai ter algumas propriedades. A primeira propriedade eu quero colocar aqui dentro do meu map, pra que eu possa vir aqui, e a primeira coisa é sempre definir o key. Então, sempre a propkey eu vou passar pra cá. Inclusive, eu posso até facilitar dizendo que eu vou chamar router.path. Eu não devo ter duas rotas com o mesmo path, então, isso já deve servir. Eu vou fechar aqui só pra ele parar de reclamar, tá? Então, a gente vai ter o nosso link, maravilhoso. Como outra propkey que eu tenho que passar, eu tenho que passar o to, e eu vou passar aqui também o nosso onclick. No meu onclick, no meu drawer temporário, eu quero que eu chame o meu onclose.

**[02:28]** Então, eu vou simplesmente passar onclose, show de bola. E esse link, ele vai incorporar cada listitem. Então, pra cada listitem, a gente vai ter um link correspondente, beleza? E aí, dentro desse link, a gente tem o nosso listitem aqui. Outra coisa que eu quero fazer é que eles agem como botões, então a gente tem um listitemButton, que é outro componente que eu vou importar, e aqui dentro a gente fecha o listitem. Show de bola. E aí, a gente simplesmente pode ter aqui um texto, no lugar de uma tipografia, porque no listitem a gente tem o text também.

**[03:18]** Então, aqui eu não vou precisar mais desse aqui, a gente tem o nome da rota ali. Eu vou salvar, e só de fazer isso aqui, olha só, a gente já tem os links aqui funcionando, olha só. Legal, show de bola. Outra coisa que eu quero fazer é corrigir o nosso toolbar aqui. Ele tá, na verdade, no local errado. A gente tinha que trazer ele só até aqui. Agora sim. Então, agora temos os nossos links aqui do lado. Mas como você deve ter notado, as cores dos links não estão interessantes, não tá legal. Uma forma que a gente tem de corrigir isso é simplesmente passando refs pro nosso componente. Então, uma das novas que eu quero trazer, inclusive agora, é como a gente faria isso de forma global, pra que a gente possa sobrescrever.

**[04:05]** A diferença aqui é que o link do React Router DOM, ele tá sobrescrevendo. A gente tá passando aqui um componente que tá abraçando todos os outros componentes do React, do Material UI. E por isso, como default, o link aqui na web tem essa forma. Pra prevenir que isso aconteça, a gente pode, por enquanto, passar aqui a propriedade Style. E dentro da propriedade Style, a gente pode dizer que eu vou ter um TextDecorationMode, ou seja, eu não vou decorar os links. E a cor do meu link vai ser Inherit, ou seja, eu vou herdar da configuração padrão, que é branco.

**[04:54]** E com isso, eu vou evitar que a cor do meu link seja sobrescrita pelo elemento do React Router DOM. Então, com isso, olha só, a nossa aplicação fica bem mais interessante. Vou dar um zoom pra gente ver. Os nossos links estão bem bacanas mesmo. E aí, clicando neles, a gente vai pra página correta de cada entidade. Então, já tá funcionando da forma esperada. Caso você abra ela no mobile, a minha barra de navegação continua aberta. Se eu fechar, olha só, a gente tem um ícone aqui que funciona também pra abrir e fechar. E aí, com isso, a nossa Drawer já tá funcionando, já tá tudo no lugar e a gente já pode passar pra próxima aula.

**[05:47]** Então é isso, galera, eu espero que vocês tenham gostado. Se ficam alguma dúvida, não esquece de me mandar, é muito importante pra você. É muito importante que a gente esteja sempre se conectando e tirando as nossas dúvidas pra que fique bem claro mesmo. Então, manda lá suas dúvidas, eu vou ficar mega feliz de responder. Eu vou ficando por aqui e eu vejo você na próxima. Até mais.

---

← [Video Drawer Responsive 2](../m06-videos/f332-m06-a25-video-drawer-responsive-2.md) · [Vídeo Unique Categories 1](../m06-videos/f332-m06-a27-video-unique-categories-1.md) →
