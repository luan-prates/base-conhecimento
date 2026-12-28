---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - React.js (Front-end)"
modulo: "Videos"
aula: 32
titulo: "Video FileInput 3"
duracao: "06:34"
status: transcrita
conteudo_id: 10324
video_id: "9acb2c1d-0150-4822-a964-17c4bb81a028"
temas: []
---

# Video FileInput 3

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - React.js (Front-end)](../f332-admin-catalogo-de-video-codeflix-react-js.md) › [Videos](f332-m06-videos.md)

← [Vídeo FileInput 2](../m06-videos/f332-m06-a31-video-fileinput-2.md) · [Video File Upload Form](../m06-videos/f332-m06-a33-video-file-upload-form.md) →

## Transcrição

**[00:00]** Fala pessoal, como é que vocês estão? Eu espero que vocês estejam muito bem, eu estou muito bem, seja muito bem-vindo, seja muito bem-vinda a mais uma das nossas aulas. E galera, o que a gente vai fazer agora é adicionar a possibilidade de você remover ali elementos do input file, para que a gente consiga ter uma funcionalidade mais completa. Por enquanto a gente está lidando já com o estado, mas a gente ainda não está passando essa informação com o parent, né? Então, a gente vai adicionar mais possibilidades aqui dentro do nosso input, e depois a gente vai adicionar ele lá no nosso formulário, para que a gente possa começar a tratar com os arquivos de uma forma mais genérica, beleza? Então, vem aqui comigo, vamos codar. Olha só, a gente parou aqui na última aula, agora o nosso input aqui, ele já adiciona os arquivos, e ele também já modifica os nomes, tá perfeito, muito bom. O que eu quero fazer agora, eu quero adicionar aqui também a possibilidade de a gente limpar, né? Então, vou começar aqui criando uma funçãozinha, chamada de headerClear, tá? E aí a gente simplesmente vai passar aqui para o nosso callback, né?

**[01:10]** Nossa funçãozinha, que o nosso selectedFiles agora ele vai ser nulo. Show de bola. Segundo passo, né? É a gente achar um local para chamar essa função. O que está acontecendo aqui, a gente vai remover esse botão, a gente não vai utilizar esse botão, na verdade, e eu vou fazer dois importes aqui. A gente vai importar o fileIcon e o deleteIcon, tá certo? E aqui a gente vai fazer uma verificação. A primeira coisa que eu vou fazer uma verificação é se houver algum arquivo selecionado, tá? Então a gente vai vir aqui, e aí eu vou ter selectedFiles, se houver algum arquivo selecionado, eu vou ter um botão, um botão de delete, tá?

**[01:56]** E se não houver, a gente vai ter aqui um botão para fazer o upload, um botão de do header. E aí, deixa eu só remover esse carinha aqui, a gente não precisa dele. Então, no final das contas, a gente vai simplesmente ter essa verificação aqui para o nosso componente, tá? Então esse aqui também não vai existir. Fazendo isso, a gente já mudou aqui uma condição, que ao ter algum arquivo já selecionado, a gente mostra o quando não tiver nenhum arquivo, a gente mostra o botão de upload. Vamos salvar, vamos dar uma olhada aqui o que aconteceu. Olha só, eu já tenho aqui. Caso você queira mudar depois para um botão, fica à vontade, tá? Mas ao clicar no botão, eu vou ter o meu arquivo selecionado, tá? Selecionei aqui e agora que meu botão tá, que o meu arquivo já tá selecionado, eu tenho aqui a possibilidade de fazer o delete e olha só que legal, já deu certo. Mas aí vocês viram que a gente tem um pequeno probleminha aqui, né? Esse onclick no TextField não funciona. Então, por isso, eu vou removê-lo aqui e a gente vai ter esse TextField somente aqui no nosso ícone, né? Então quando eu clicar no input, ele não vai fazer nada, mas quando eu clicar no botão, ó, que legal, fiz o upload, removi o upload. Perfeito, não é maravilhoso? Uma das coisas que a gente pode melhorar é simplesmente esse botão aqui. No caso, ele pode ser um iconButton. Por quê? Porque essa é a função

**[03:39]** principal do iconButton, né? Permitir que a gente tenha ícone, né? Ele fica mais redondinho, ele fica mais, é, fica mais fácil da gente trabalhar com ele, né? E aí a gente pode tematizar ele um pouco melhor também. E, é, outra coisa que a gente poderia fazer é separar esse, é, todo esse snippet aqui, para dentro de um componente. Então, poderia ter um componente chamado, sei lá, inputButtons e aqui eu ter toda essa verificação aqui já. Por enquanto a gente vai deixar aqui, porque não tá, não tá fazendo nenhum mal. E aí, agora, o que eu quero fazer é que a gente comece, né, a trabalhar aqui, é, de como é que a gente vai passar essa informação para outros componentes. Então, dito isso, olha só, a gente poderia vir aqui, dentro do nosso formulário, e aí dentro do nosso formulário a gente já consegue vir aqui e copiar todo esse input. Então, eu vou vir aqui, é, a gente sabe que esse input file aqui são dois. Então, olha só, bom, e eu vou até já deixar meio preparado para quando a gente tiver o vídeo.

**[04:59]** Eu vou chamar aqui de thumb e vídeo. Então, aqui a gente já tem mais ou menos o tipo de arquivo que a gente vai fazer o upload. E, olha só, eu posso passar uma referência para todos eles. Só que qual o problema? Isso não está sendo refletido já dentro do nosso form, né. Então, uma das coisas que eu quero fazer é passar aqui uma propriedade para já lidar com esse tipo de comportamento, né, que a gente possa agora, com o nosso input aqui meio pronto, a gente vai trabalhar já na próxima aula, como é que a gente vai atualizar o nosso formulário para fazer uso dessas callbacks aqui, né. Então, a gente tanto lida com o nosso estado interno, como a gente pode lidar também com ele já no nosso formulário, beleza? Então, para que essa aula não fique muito grande, a gente vai acabar essa aula aqui e aí na próxima aula a gente já vai linkar com o formulário e fazer essa ligação entre os dois, beleza? Então, é isso galera, eu espero que você tenha curtido essa aula. Se ficou alguma dúvida, me fala. A sua dúvida é muito importante para você, é muito importante para mim, tá certo? Me adicione em todas as redes sociais, é vitormlnk em todas elas. Eu vou ficar mega feliz com seu feedback. Se você estiver gostando dessas aulas, porque a gente traga mais conteúdo, é muito importante que você mande feedback, tanto no forum, como nas redes sociais, como em qualquer outra plataforma que você consiga conversar com a gente, porque eu sei que você está gostando dessa aula e a gente continua, né, os assuntos, a gente adiciona todas as perguntas de vocês, tá bom? Então, para isso é muito importante. Eu vou ficando por aqui e eu vejo você na próxima. Até mais!

---

← [Vídeo FileInput 2](../m06-videos/f332-m06-a31-video-fileinput-2.md) · [Video File Upload Form](../m06-videos/f332-m06-a33-video-file-upload-form.md) →
