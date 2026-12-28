---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Portal do usuário - Codeflix - React.js (Front-end)"
modulo: "Introdução"
aula: 21
titulo: "Movies Row 2"
duracao: "10:03"
status: transcrita
conteudo_id: 11436
video_id: "1d85e635-12e1-4c0e-84ef-985502c58701"
temas: []
---

# Movies Row 2

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Portal do usuário - Codeflix - React.js (Front-end)](../f331-portal-do-usuario-codeflix-react-js-front-end.md) › [Introdução](f331-m01-introducao.md)

← [Movies Row 1](../m01-introducao/f331-m01-a20-movies-row-1.md) · [Fundamentos De Roteamento](../m02-componentes-fundamentais/f331-m02-a01-fundamentos-de-roteamento.md) →

## Transcrição

**[00:00]** Fala pessoal, como é que vocês estão? Eu espero que vocês estejam muito bem, eu estou muito bem, sejam muito bem-vindos, sejam muito bem-vindas a mais uma das nossas aulas. Pra você que me conhece, pra você que não me conhece, prazer, meu nome é Victor Alencar, sou engenheiro de software com mais de 10 anos de experiência, trabalhando e morando aqui em Berlim, na Alemanha, e hoje a gente vai dar continuidade à parte do Codeflix que a gente estava fazendo na última aula, nessas últimas aulas a gente veio mexendo muito no componente da lista de filmes, aquela primeira lista que o usuário vê. Então, a gente vai estar evoluindo esse componente passo a passo, como a gente já veio fazendo, pra que ele fique o mais parecido possível com o nosso layout, beleza? Então, vem aqui comigo e vamos dar continuidade aqui botando a mão na massa, beleza? Olha só, a gente parou aqui na última aula, já está ficando bem legal o nosso componente.

**[00:49]** A gente tem um título e a gente agora consegue ter ele tanto no mobile quanto no desktop. Eu estou sentindo falta que agora são algumas coisas. Primeira coisa, o nosso código está ficando muito verboso, muito grande. Então, vamos fazer o seguinte, antes da gente complicar mais as coisas, eu sempre gosto de separar um pouquinho quando está ficando muito grande, quando está ficando muito complexo. Então, olha só, eu vou separar esse carinha aqui. Deixa eu pegar ele aqui. Então, ele começa e termina aqui. E eu vou criar um componente especial pra ele. Então, aqui no VS Code a gente pode vir aqui, a gente pode extrair ele pra outra função, extrair ele pra um escopo, né? Então, a gente pode brincar, olha só, eu acabei de extrair ele pra outra função aqui.

**[01:37]** No nosso caso, eu vou simplesmente chamar ele de MovieRoll. Eu vou chamar ele, na verdade, assim. E aqui a gente pode utilizar esse MovieRoll. Não só isso, pra deixar mais simples ainda, eu vou tirar ele de dentro do meu código em si. Eu vou separar essa função num novo arquivo. Então, a gente pode vir aqui, eu posso simplesmente fazer esse aqui. Colocar aqui em cima. E o VS Code tem algumas funções de vector bem interessantes, que permite que a gente move esse arquivo pra um novo arquivo.

**[02:23]** Então, show de bola. A única coisa que ele fez errada, ele colocou aqui dentro da raiz do meu projeto. Eu vou colocar aqui em componentes. Ele já atualizou o import pra mim. E agora eu tenho esse meu MovieRoll, que eu posso simplesmente vir aqui, adicionar vários agora. E a gente tem a possibilidade de refatorar bem rápido aqui o nosso código. O que é muito interessante, muito da hora. E aí, agora com todas essas modificações centralizadas em um local só, vamos trabalhar aqui pra deixar um pouquinho melhor o nosso componente. Então, a primeira coisa que eu vou fazer, a gente vai ter essa seção aqui, a gente vai começar a receber esses itens por parâmetro. Então, eu vou colocar aqui que eu vou ter um título pra minha seção. Eu vou ter um SessionTitle.

**[03:09]** E esse SessionTitle, eu quero que ele seja um String, correto? Aqui eu vou simplesmente renderizar ele. E isso é algo que eu gosto de fazer muito, porque o que acontece? Eu trabalho em muitos projetos de grandes empresas. Então, geralmente a gente começa super simples, mas sempre acaba criando mais e mais tipos. Então, uma das coisas que eu sempre faço, eu tenho evitado bastante ultimamente, é colocar tipos em line. Mesmo no caso que, por exemplo, eu só tenho um, eu acho um pouco mais organizado, a gente já viu aqui, e extraí pra um TypeAlias. Então, eu vou colocar aqui, tipo, MovieProTops. Eu acho mais organizado.

**[03:56]** E não custa nada, na verdade, né? O VS Code, ele deixa muito fácil pra gente fazer esses Refactors, que são bem rápidos e nos ajudam bastante. Então, com isso, a gente tem aqui o nosso Section, essa parte inteira aqui do nosso código, onde a gente vai simplesmente dizer qual vai ser o título da nossa sessão. E aqui, a gente já tem toda a parte do meu, da minha lista. Uma outra coisa que eu já vou fazer, porque já vai nos ajudar bastante, é já transferir esse componente aqui para o componente dedicado. Então, eu vou criar aqui o que eu vou chamar de MovieCard. Então, vamos lá, const MovieCard vai ser igual.

**[04:49]** Eu vou, da mesma forma, eu vou esperar que eu passe um índex pra cá, né? Porque aqui a gente está mapeando via índex, então eu vou chamar de índex aqui. E aqui, a gente vai ter o nosso índex também. Nesse caso específico, eu já vou também colocar aqui um type eles. Então, pra cá, a gente já vai fazer isso também. E eu vou chamar de MovieCardProps. Olha que legal, perfeito. E aí, com isso, a gente vai simplesmente retornar a nossa imagem como a gente já estava fazendo antes. Então aqui, eu simplesmente vou colar o código que a gente tinha anteriormente.

**[05:34]** E agora, aqui dentro, a gente consegue já fazer uma refatoração. Isso é legal porque já permite com que a gente venha aqui e já veja o resultado imediato. Não só isso, agora eu vou poder passar algum section title pra esse meu componente aqui. Então, a gente pode vir e criar as nossas categorias. Tá vendo como as coisas já estão se linkando? O que a gente aprendeu nos outros cursos, né? Então, a gente vai ter essas categorias sendo demonstradas aqui. Então, olha só, tem o que está Trending Now, Top Rated Action Movies e tudo mais. E, por enquanto, essas são as modificações que a gente vai fazer aqui. Tem uma coisa também que está faltando. Como a gente já migrou esses botões, né?

**[06:20]** Como a gente já trouxe esses elementos pra cá, uma das coisas que eu vou fazer pra deixar a nossa página ainda melhor é agora vir aqui e fazer uma limpeza aqui também. Então, olha só, tudo que tiver aqui dentro, opa, tudo que tiver aqui dentro que não for do meu main, eu vou agora simplesmente vir aqui, eu vou extrair isso pra uma função. Então, eu vou vir aqui. Vou criar uma função aqui chamada Banner. E eu vou simplesmente retornar esse snippet aqui.

**[07:07]** E, pra isso, eu vou colocar um Parenting Element aqui também, por enquanto. Perfeito. Agora aqui, pra garantir que o nosso Refactor funcionou, agora eu vou vir aqui e dizer que eu tenho um Banner aqui. Olha que legal, nosso Banner funcionando. E aí agora eu tenho a liberdade de vir aqui e simplesmente dizer, olha, eu quero que essa função em si, que a gente exporte esse elemento pra uma nova página, por exemplo. Então, eu posso vir aqui e dizer, olha, eu quero que eu quero que essa função, que a gente coloque num arquivo específico E aí, o que era aquela página que tava já ficando bem grande, agora ela já voltou a ter um tamanho bem relativo aqui pra gente, bem simples.

**[08:07]** Ficou bem mais fácil. E aí, com isso, a única coisa que falta a gente fazer é jogar esse Banner pra dentro dos nossos componentes. E aí, salvei aqui, salvei o import aqui, agora tá tudo funcionando. Por último, uma das coisas que a gente pode fazer é vir aqui e adicionar também dentro do nosso Banner aqui uma pequena modificação, a gente pode dar um class name aqui. A gente pode ter uma margem de 10 pixels. Só pra que a gente tenha um espaço um pouco maior aqui, porque esses itens estavam muito apertados. E aí, com isso, a gente já tem basicamente toda a nossa lista de fios aqui funcionando de forma bem mais adequada.

**[08:59]** Uma das coisas que a gente pode estar fazendo é adicionando mais elementos, mais interatividade, mas aí a gente vai melhorando isso nas próximas aulas. Só pra recapitular, agora a gente já refaturou a nossa página e a nossa página agora já tá sendo composta por outros componentes. A gente criou um componente chamado Movie Roll, e esse Movie Roll agora já tá sendo encarregado de renderizar uma lista de filmes que a gente já pegou aqui de dentro do nosso Figma File. Então, agora a gente já pode dar continuidade pra deixar esse componente cada vez mais robusto. Então é isso galera, eu espero que você tenha curtido, me fala aí o que você achou, me mande aí as suas dúvidas. Eu sempre fico muito feliz de ouvir de vocês, do feedback de vocês, é mega importante, faz toda a diferença pra gente.

**[09:49]** Me adiciona em todas as redes sociais, é Vitor M. Alencar. Em todas elas, o GitHub, LinkedIn, Instagram. Me adiciona lá pra gente trocar uma ideia, pra gente ter uma conversa. Eu vou ficando por aqui, mas eu vejo você na próxima. Valeu!

---

← [Movies Row 1](../m01-introducao/f331-m01-a20-movies-row-1.md) · [Fundamentos De Roteamento](../m02-componentes-fundamentais/f331-m02-a01-fundamentos-de-roteamento.md) →
