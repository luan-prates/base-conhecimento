---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Portal do usuário - Codeflix - React.js (Front-end)"
modulo: "Introdução"
aula: 15
titulo: "Setup De Testes"
duracao: "06:49"
status: transcrita
conteudo_id: 11313
video_id: "6065c00a-cc0d-47e4-a26b-60a53b14e995"
temas: []
---

# Setup De Testes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Portal do usuário - Codeflix - React.js (Front-end)](../f331-portal-do-usuario-codeflix-react-js-front-end.md) › [Introdução](f331-m01-introducao.md)

← [Header Modular 2](../m01-introducao/f331-m01-a14-header-modular-2.md) · [Primeiro Teste](../m01-introducao/f331-m01-a16-primeiro-teste.md) →

## Transcrição

**[00:00]** Fala pessoal, como é que vocês estão? Eu espero que vocês estejam muito bem, eu estou muito bem, seja muito bem-vindo, seja muito bem-vinda a mais uma das nossas aulas. Meu nome é Vitor Alencar, eu sou engenheiro de software com mais de 10 anos de experiência, atualmente morando e trabalhando aqui em Berlim, na Alemanha. Galera, vamos dar continuidade aqui ao nosso cliente ali do CodeFlix, onde a gente começou a fazer a separação de responsabilidade dos nossos componentes, e agora a gente tem a oportunidade de fato de utilizar dessa separação para fazer uma cobertura de testes. Então o primeiro passo que eu queria ver com vocês na aula de hoje, até uma aula bem mais prática, direto ao ponto, é como a gente vai fazer o setup de testes aqui no nosso projeto com o Next.js, beleza? Então vem aqui comigo, porque eu já tenho alguma coisa aqui para mostrar para vocês.

**[00:46]** Olha só, eu estou aqui na documentação do Next.js, ele tem uma sessão só de como você adiciona testes dentro do seu projeto, e aí a gente vai fazer esse passo a passo junto. Primeira coisa que a gente tem que entender é que a gente vai estar utilizando o compilador em Rust, que está disponível desde o Next.12, então a gente vai precisar instalar algumas coisinhas aqui, tipo o Jest, o environment aqui do Jest, o JestDom, o test-library do React e o test-library do JestDom, beleza? Então aqui já está o comando, eu vou fazer o seguinte, a gente vai ter eles aqui, eu vim aqui, a primeira coisa que eu vou fazer é dar um yarn, porque eu estou usando yarn, add, como elas são dependências de desenvolvimento, a gente pode utilizar a flag "-d", e aí eu vou simplesmente copiar e colar toda essa galera aqui, e prontinho.

**[01:40]** Com isso, as nossas dependências foram atualizadas agora, bacaninha, nosso projeto está rodando, a gente vai fazer o segundo passo que é criar esse arquivo de configuração. Como a gente vai estar utilizando esse compilador em Rust, que está disponível aqui para o Next, o nosso arquivo de configuração vai ser .mjs, e aí aqui a gente tem um exemplo de como ele vai se parecer. Então eu vou vir aqui, dentro do meu projeto, já criei esse arquivo Jest.config.mjs, e aqui a gente copiou e colei algumas informações. Então vamos entender elas aqui passo a passo, beleza? A primeira delas é a configuração do próprio Jest, então a gente tem um Next Jest, que é um pacote especializado para isso, então ele já está vindo aqui das nossas dependências, então ele vai fazer essa conte para a gente, e aí depois a gente tem que configurar o nosso projeto aqui, e a única coisa que a gente vai configurar agora, como a gente não tem .env, como a gente não tem alguma configuração específica, quer simplesmente dizer qual vai ser a raiz do nosso projeto.

**[02:49]** Então aqui dentro do nosso Next Jest, como objeto de configuração, nós vamos ter aqui um caminho apontando para o ponto barro, que é o nosso root director, então com isso, o que temos a fazer a seguir, é simplesmente criar uma configuração aqui, dizendo qual vai ser o environment de teste que vai estar rodando, e como a gente está utilizando React, a gente vai utilizar o Jest environment.js.dom, e aí com isso a gente exporta essa configuração, só da gente fazer isso a gente já tem acesso ali aos nossos arquivos de teste, então com isso a gente já tem mais ou menos ali o nosso setup sendo preparado, uma coisa que a gente faz aqui, que pode fazer, é vir aqui no nosso package.json e adicionar uma linha aqui chamada teste, que ela vai simplesmente dar o Jest watch, e aí com isso, nosso projeto aqui deve estar rodando já, se eu vier aqui, eu vou até tirar essa janela daqui por ela aqui, então vamos dar um yarn test, olha só, está rodando o comando aqui, não tem nenhum teste, então está tudo certinho, de acordo como deveria ser, e aí com isso o nosso setup de teste já está bem pronto.

**[04:02]** Algumas recomendações aqui do próprio Next, é de você vir aqui e ver quais são as vantagens de você utilizar o Next.js, esse pacote, então basicamente ele configura para você transformações do Stay While Revalidate, do SWC na verdade, e aí a gente tem automocking de CSS ou de CSS modules, que é bem interessante, a gente tem image imports e o nextfont, a gente consegue fazer o carregamento do nosso .env, então a gente consegue testar com environments diferentes, a gente já tem automaticamente sendo ignorado o nosso NodeModules, então a gente não precisa estar fazendo vários arquivos de configuração, mas a gente pode sim vir aqui e modificar essas configurações, caso você queira, caso você tenha um projeto aí que vai divergir um pouco, que vai ser um pouco mais complexo, então vale a pena dar uma conferida nisso aqui.

**[04:59]** O nosso caso é bem simples, então a gente vai utilizar esse RustCompiler, porque ele é muito mais rápido do que a versão dele com o Babel, então é sem comparação, a gente consegue rodar vários e vários testes aqui, numa velocidade incrível, enquanto no Babel a gente ainda está transpilando, então aí sim, caso você encontre algum problema de compatibilidade, ainda assim você tem a opção de estar rodando seus testes aqui com o Babel, sendo que performance vai ser alguma coisa que vai ficar deixando um pouco a desejar por enquanto. Então, enquanto é isso, a gente está preparadíssimo para iniciar os nossos testes, e a próxima recomendação aqui é simplesmente que a gente adicione, como nós já fizemos o nosso teste aqui, e que a gente crie uma pasta chamada underscore underscore testes, para que a gente fique criando os nossos componentes.

**[05:50]** Então, nós já fizemos isso aqui, estamos preparados, e agora a nossa suíte de testes já está pronta para rodar, para que a gente consiga adicionar os nossos primeiros testes, beleza? Então é isso galera, eu vou ficando por aqui, eu espero que você tenha curtido essa aula, bem prático, bem direto ao ponto, configurando aqui o nosso projeto para receber testes. Na próxima aula a gente já vai trabalhar um pouquinho mais com testes, a gente vai testar aquele hook que nós fizemos na aula anterior, e com isso a gente vai deixar a nossa aplicação já preparada ali, para CI e CD também, beleza? Então, eu vou ficando por aqui galera, se ficou alguma dúvida, não deixe de me mandar suas dúvidas, essa parte é extremamente importante, então, vá lá, me adicione em todas as redes sociais, lembrando que eu respondo muito mais rápido no Instagram e no LinkedIn, então me adiciono nas duas, tá bom?

**[06:37]** Me procuro lá na internet, vitormlnk, é o meu nickname, você vai me achar em todas as redes sociais assim, eu vou ficando por aqui, mas eu vejo você na próxima, beleza? Até mais!

---

← [Header Modular 2](../m01-introducao/f331-m01-a14-header-modular-2.md) · [Primeiro Teste](../m01-introducao/f331-m01-a16-primeiro-teste.md) →
