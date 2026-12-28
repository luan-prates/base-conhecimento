---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Portal do usuário - Codeflix - React.js (Front-end)"
modulo: "Introdução"
aula: 11
titulo: "Header Profile"
duracao: "08:21"
status: transcrita
conteudo_id: 11293
video_id: "71002d93-b3f4-4e90-95e4-6cac1608cff6"
temas: []
---

# Header Profile

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Portal do usuário - Codeflix - React.js (Front-end)](../f331-portal-do-usuario-codeflix-react-js-front-end.md) › [Introdução](f331-m01-introducao.md)

← [Header Links](../m01-introducao/f331-m01-a10-header-links.md) · [Header Hook](../m01-introducao/f331-m01-a12-header-hook.md) →

## Transcrição

**[00:00]** Fala galera, como é que vocês estão? Eu espero que vocês estejam muito bem, eu estou muito bem, sejam muito bem-vindos, sejam muito bem-vindas a mais algumas das nossas aulas. Então, galera, o que a gente está fazendo aqui, só lembrando, a gente está pegando aqui alguns elementos da nossa UI, do nosso clone ali, do client, do Netflix, e nós estamos criando eles passo a passo utilizando o Twinge, a gente vai utilizar algumas propriedades agora do Next, vai ser bem legal, e o que a gente está fazendo, a gente está separando eles, olhando como referência ali um Figma File, e nós estamos quebrando passo a passo como implementar esses elementos dentro da nossa UI. Então, na aula passada, a gente já melhorou o nosso header, que foi de uma barra azul, para de fato uma barra aqui, que está bem legal, por sinal, deixa eu voltar aqui, olha só, já está lembrando bastante aqui o Netflix, e como é que a gente está separando os nossos componentes, vocês veem aqui que, olha só, esse componente é bem simples, mas a gente pode estar incrementando ele mais e mais e mais, então, o que está faltando agora, para a gente fazer, é a parte dos botões.

**[01:01]** Então, se eu vim aqui me lembrar, acho que está na porta 3001, nós temos aqui, olha só, alguns botões que a gente pode estar, de fato, ali, acessando. Então, vamos trazer aqui a mesma interação. Nós já fizemos, na aula passada, a questão do Flexbox. Então, se eu adicionar qualquer outro item aqui, olha só, vou adicionar a mesma imagem, vou adicionar ela aqui depois dos nossos elementos, o que vai acontecer? Essa imagem, agora, ela vai tentar ocupar, ela vai sempre tentar ocupar o máximo de espaço possível, 50% dos nossos elementos. Como a gente tem uma divisão aqui, essa imagem já vai, automaticamente, para o final, que é onde a gente quer ter também os nossos botões.

**[01:49]** Então, a gente pode deixar aqui alguns botões para, vamos dizer assim, para comparação. Eu vou simplesmente colocar um botão, vai ser um botão simples. Nem se preocupe com o CSS desse botão, que a gente vai deletar ele já já, mas eu vou criar dois. Só que, olha só, eles vão tentar ocupar todo esse espaço da tela mais uma vez. Então, não é exatamente o que a gente está em busca. O que a gente está em busca é que eles fiquem aqui agrupados, né? E a gente vai utilizar a mesma estratégia que nós utilizamos aqui.

**[02:34]** Então, se eu vier aqui, por exemplo, no meu Figma, novamente, olha só, lá no finalzinho, eu tenho uma div que, dentro dessa div, eu tenho esses elementos. E olha só que bacana, a gente pode utilizar a mesma estratégia. É a mesma coisa. Eu vou simplesmente, agora, criar uma div entre eles. E eu não vou dar nenhuma classe para essa div, ela simplesmente vai existir. E agora, só por a gente incorporar esses elementos dentro de outra div, dentro de outra caixinha, eles já vão estar aqui, de novo, novamente, no fim da página. E o que a gente precisa fazer é muito parecido com o que a gente fez para a outra parte. Então, eu vou vir aqui, dentro da nossa div que nós criamos aqui para eles. E a gente vai criar um bem, bem, bem parecido.

**[03:19]** Então, eu vou criar essa div aqui. Vou colocar para que ela vai ter um display flex. Vou, literalmente, copiar aqui, né? Copiar, você já entendeu. A UI da outra, daqui de cima. E aí, com isso, os meus botões já estão na horizontal. E ele já tem um espaçamento aqui, mais ou menos, perto. Então, eu vou voltar aqui. Eu vou fazer só alguns ajustes. Para isso, eu vou dar um espaçamento um pouquinho diferente. Eu vou dizer que, em geral, eles têm um espaçamento 4. Então, eu vou agrupar eles um pouquinho mais, no lugar de 8. E aí, a gente vai colocar algumas outras informações. A primeira delas, eu vou deixar esses botões aqui, que eles não vão ser mais precisos agora.

**[04:04]** Vou colocar um texto, um P. E eu vou dizer que esse P, a gente vai ter uma classe aqui, que ela vai ser hidden. A gente vai ter um cursorNotAllowed, que é outra coisa que eu quero ver com vocês. O que é esse cursorNotAllowed? Esse P, basicamente, está dizendo que, se eu der um hover com meu cursor, ele não vai deixar você fazer essa ação. Deixa eu virar aqui. E, só corrigir o meu astro. Perfeito. Aqui, a gente vai colocar Kids. Vai servir, basicamente, para dizer qual vai ser o perfil que a gente vai estar vendo.

**[04:53]** E aí, para isso, eu quero colocar aqui, no meu desktop, no meu large. Ele vai estar em line. Vou salvar. Olha só, a gente tem aqui o nome Kids. E o que acontece? Não posso clicar. Fica em uma situação que não puder ser efetuada. Mas, quando eu vou ali para o mobile, esse ícone vai desaparecer. E aí, falando em ícone, a gente vai adicionar uma imagem para representar esse ícone. Imagem que também está vindo ali do próprio Netflix, que é um avatarzinho. E aí, o que a gente vai fazer? Agora, eu vou colocar aqui, logo em sequência, essa imagem. E aí, eu coloquei umas classes também.

**[05:41]** Para ela, que eu vou dizer que o cursor é pointed e que ela vai ser rounded. Ou seja, ela está um pequeno quadrado, mas ele vai ter as bordas arredondadas. Vou salvar. E, olha só que legal. Agora, a gente já tem meio que um profile aqui, dentro do nosso header. Então, dentro do nosso header, nós temos aqui uma área onde a gente vai modificar futuramente para você mudar de profile. Você pode ter um outro ícone aqui de account. A gente pode melhorar isso um pouquinho no futuro. E, uma das coisas que a gente pode também levar em consideração para outras aulas no futuro é já colocar links aqui. Mas, por enquanto, isso aqui vai ser o suficiente. Lembrando que, olha, no mobile, eu vou ter somente o ícone da minha conta e o nome Netflix, ou o nome que você quiser dar, se você quiser trocar a imagem na frente.

**[06:28]** E, com isso, a gente já tem mais ou menos a nossa funcionalidade aqui quase pronta. Uma das coisas que a gente pode colocar para melhorar ainda mais é ter um transition. Fazer uma transição mais suave de quando a gente estiver mostrando ou escondendo esses ícones. Não ficar uma coisa muito abrupta. Então, para isso, eu vou vir aqui. E, dentro da minha div principal, eu vou ter um... Eu vou colocar esse transition call. Então, qualquer transição que nós fizermos aqui dentro, agora ela vai levar isso em consideração. Então, isso vai ser muito importante para as nossas próximas aulas também, porque a gente vai adicionar alguns elementos interessantes. Um deles, o primeiro deles agora, que é que a gente...

**[07:14]** Esse background aqui não vai estar ativo o tempo inteiro. Então, se eu voltar aqui dentro do meu filme, você vê que ele tem o background transparente até que eu faça alguma ação de scroll na página, onde, a partir de certo momento, esse elemento vai ter o nosso background setado para preto novamente. Então, com isso aqui já é uma base interessante. Eu vou remover o nosso background black aqui por enquanto. E, olha só, assim que está o nosso header até então. Beleza? Então, é isso, pessoal. Eu espero que você tenha gostado dessa aula. Me fale aí se ficou alguma dúvida. O feedback de vocês é extremamente importante.

**[08:00]** Então, não esqueça de ir lá, comentar se você está curtindo, se você está gostando das aulas. Se você quer ver um conteúdo que a gente ainda não falou aqui, manda lá a sua mensagem que a gente vai sempre ver, responder e tentar agregar aqui no nosso curso. Me adiciona também em todas as redes sociais. É Vitor, MLK em todas elas. Eu vou ficando por aqui, mas eu vejo você na próxima aula. Até mais. Tchau.

---

← [Header Links](../m01-introducao/f331-m01-a10-header-links.md) · [Header Hook](../m01-introducao/f331-m01-a12-header-hook.md) →
