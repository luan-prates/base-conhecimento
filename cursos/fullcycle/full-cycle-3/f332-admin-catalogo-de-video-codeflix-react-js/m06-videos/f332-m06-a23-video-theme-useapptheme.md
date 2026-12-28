---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - React.js (Front-end)"
modulo: "Videos"
aula: 23
titulo: "Video Theme UseAppTheme"
duracao: "08:41"
status: transcrita
conteudo_id: 10252
video_id: "d95f7aba-0b7e-4fd2-a819-ee4a3802f609"
temas: []
---

# Video Theme UseAppTheme

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - React.js (Front-end)](../f332-admin-catalogo-de-video-codeflix-react-js.md) › [Videos](f332-m06-videos.md)

← [Video Theme UseLocalStorage hook](../m06-videos/f332-m06-a22-video-theme-uselocalstorage-hook.md) · [Video Drawer Responsive 1](../m06-videos/f332-m06-a24-video-drawer-responsive-1.md) →

## Transcrição

**[00:00]** Fala pessoal, como é que vocês estão? Eu espero que vocês estejam muito bem, eu estou muito bem, seja muito bem-vindo, seja muito bem-vinda a mais uma das nossas aulas. Pra você que me conhece e pra você que não me conhece, o meu nome é Vitor Alencar, sou engenheiro de software com mais de 10 anos de experiência. Atualmente trabalhando, morando aqui em Berlim, na Alemanha. E galera, vamos dar aqui continuidade a repatriação que a gente tá fazendo aqui na parte de tema da nossa aplicação, que foi um tópico que vocês pediram bastante, e por isso eu tô colocando aqui Tudo que a gente vai fazer pra trazer uma solução que não é simples, uma solução robusta que a gente vai poder testar logo em seguida e que você pode utilizar em várias outras aplicações. Então é uma funcionalidade, na verdade, que a gente pode fazer uso de qualquer que seja as ferramentas que a gente estiver utilizando, contanto que você use o React.

**[00:48]** E é muito importante a gente entender o pensamento passo a passo quando a gente refatora isso pra deixar a aplicação mais organizada. Então olha só, vou aqui compartilhar a minha tela com vocês. A gente parou aqui na última aula, onde a gente tem o useLocalStorage, a gente já criou o nosso hook aqui pra lidar com o local storage, mas, como vocês podem ver, a aplicação ainda tá fazendo muita coisa. Eu não queria que ela estivesse fazendo tudo isso. Tá tendo ainda muitas validações aqui, até repetidas, que a gente pode melhorar isso um pouco mais na frente. Mas o que eu quero fazer agora, eu vou simplesmente separar toda essa lógica de negócio aqui em outro hook que eu vou chamar useAppTheme. Então a primeira coisa que eu vou fazer aqui, eu vou exportar uma função, chamar de useAppTheme, e aqui dentro dessa função a gente vai fazer o uso do nosso local storage.

**[01:35]** Então, uma das coisas que eu vou fazer aqui primeiro, eu vou ter um tema, vai ter um set, dá pra gente pegar esse direto do nosso arquivo de configuração, ou seja, esse aqui vai ser o valor padrão. Então vamos importar aqui o nosso useState também, perfeito. Com isso, a segunda coisa que eu queria fazer é criar uma nova aqui, eu vou chamar ela de themeMode, que vai lidar com o nosso local storage. Então eu vou fazer const, vou chamar de setStoreTheme, ele vai estar dentro do nosso local storage aqui, então não vai ser um useState, vou modificar isso aqui, useLocalStorage, e aí o valor do nosso themeMode aqui eu vou dizer que vai ser dark.

**[02:39]** E o legal é que a gente já pode colocar aqui na nossa tipagem qual vai ser o tipo que a gente vai estar aceitando aqui dentro do nosso hook, porque como a gente fez bem parecido ali com o valor do nosso useState, nosso hook aqui vai estar tipando corretamente as nossas variáveis. Então aqui o nosso themeMode, a gente tem o tema dark e o tema light. Eu posso até, se a gente quiser depois, trocar ele aqui para não quebrar a linha dessa forma, mas isso é só estética, não tem valor nenhum. Mas logo em seguida, o que a gente vai fazer, eu quero trazer a nossa função de toggle. Então eu vou fazer aqui um toggleFin, vai ser uma função, e essa função a gente vai ter o nosso currentTheme, e ele vai ser o nosso tema, aliás eu prefiro dessa forma aqui.

**[03:41]** Então a gente vai pegar o nosso theme.palette.mode, caso ele seja dark, a gente vai salvar o dark, caso ele seja light, a gente vai salvar o lightTheme, então pra isso eu tenho que importar também o nosso lightTheme. Logo em seguida, a gente vai setar o tema, com o nosso tema corrente, e a gente vai salvar o modo da nossa paleta de cores. Show de bola! Depois, a gente vai ter um UserEffect. Dentro desse UserEffect, a gente vai agora, vou vir aqui, eu vou ter o nosso tema, o nosso currentTheme aqui, a gente vai verificar o que foi já salvo, ali no nosso localStorage, e a gente vai dar um set nesse theme, caso ele exista, então a primeira coisa que eu vou fazer aqui, é verificar primeiro, se esse tema existe, esse currentTheme.

**[04:48]** Logo em seguida, a gente dá o set, e aqui a gente vai atualizar o array de dependências, pra conter essa dependência também. E aí eu vou importar aqui o UserEffect do React. Por último, agora a gente vai retornar, a gente pode retornar como um array, onde a gente vai ter o nosso tema, e a função de toggle desse tema, como uma constante, e com isso, olha só, poucas linhas de código, uns 20 linhas de código só, a gente criou um mecanismo, que olha só o que a gente vai poder fazer, eu vou deletar na verdade tudo isso aqui, e aqui dentro do nosso app.tsx, eu vou fazer o seguinte, eu vou dizer current, vai ser igual ao meu useAppTheme, e agora o que a gente tem aqui?

**[05:50]** A gente tem o nosso tema atual, e a nossa função de toggle, eu vou simplesmente passar o nosso tema atual, e agora eu vou atualizar a nossa função de toggle, e eu vou poder aqui também, deletar esse tema, aqui a gente vai simplesmente atualizar, com a nossa verificação, agora eu posso simplesmente deletar o localStorage, e o useAffect, o darkTheme e o lightTheme, e agora, o que a gente pode estar fazendo, é simplesmente, se eu virar aqui na nossa aplicação, olha só, vou clicar aqui, vou restartar a página, e, perfeitamente, agora está tudo sincronizado, e viu como é que estava antes, deixa eu até retornar aqui para a gente ver o antes e o depois, olha só, antes a gente tinha esse código aqui, lidando com essas modificações, eu vou voltar para onde estava agora, e agora a gente tem um hook que é super flexível, que ele é extensível, então se a nossa forma de salvar elementos, for modificada, por exemplo, se eu não quiser ter um localStorage, eu simplesmente venho aqui no meu tema, e modifico esse localStorage para outro mecanismo, que possa salvar essa informação, dentro do meu browser, caso eu queira dar um suporte, caso eu queira fazer alguma coisa, outra coisa com o tema, eu já tenho aqui um hook especializado, em converter o meu tema light e dark,

**[07:32]** então toda essa lógica fica fora da parte de visualização, da minha aplicação, e aí eu consigo aqui, retornar essa informação, para a minha UI, perfeito? então, vamos parar por aqui, e olha só, eu acho que é isso pessoal, eu vou ficando por aqui, eu espero que você tenha gostado dessa aula, um dos motivos pelo qual eu fiz isso, é justamente para mostrar para vocês, como é que a gente lidaria com esse tipo de problema, em produção, então a gente divide em soluções menores, em toda a parte lógica de negócio, e da parte de visualização, deixando os domínios bem organizados, para que a gente possa ter no futuro, mecanismos onde a gente possa reutilizar o nosso código, compor o nosso código o máximo possível, que é uma regra do React, e eu espero que você tenha gostado dessa aula, se ficou alguma dúvida, não deixe de mandar, me adicione em todas as redes sociais, é vitormlnk em todas elas, eu vou ficando por aqui, mas eu vejo vocês no próximo, até mais!

---

← [Video Theme UseLocalStorage hook](../m06-videos/f332-m06-a22-video-theme-uselocalstorage-hook.md) · [Video Drawer Responsive 1](../m06-videos/f332-m06-a24-video-drawer-responsive-1.md) →
