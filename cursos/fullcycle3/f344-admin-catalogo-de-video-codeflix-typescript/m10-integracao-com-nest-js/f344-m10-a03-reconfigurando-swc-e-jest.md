---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Integração com Nest.js"
aula: 3
titulo: "Reconfigurando SWC e Jest"
duracao: "09:31"
status: transcrita
conteudo_id: 11614
video_id: "01687ab2-949b-42d5-88df-8dba5ca693a6"
temas: []
---

# Reconfigurando SWC e Jest

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Integração com Nest.js](f344-m10-integracao-com-nest-js.md)

← [Criando projeto Nest.js](../m10-integracao-com-nest-js/f344-m10-a02-criando-projeto-nest-js.md) · [Verificando erros de tipagem com tsc noEmit](../m10-integracao-com-nest-js/f344-m10-a04-verificando-erros-de-tipagem-com-tsc-noemit.md) →

## Transcrição

**[00:00]** Salve, Devs. Beleza? Continuamos essa saga aqui no nosso CodeFlix, nosso diminuindo catálogo. Agora a gente está aqui na fase de integração com o Nest. Na última aula, nós criamos o projeto Nest, adicionamos as dependências. Tem uma coisa que eu já esqueci, que eu vi na última aula, mas a gente vai fazendo aqui aos poucos também. A gente vai avaliar se tudo está ok. As dependências de Dev, eu não coloquei, mas a gente reinstala novamente, não tem problema. Então, voltando aqui para o VSCode, a gente tem aqui o nosso projeto, a gente vai fazer a... integração com o SWC. E uma boa notícia que a gente tem na versão 10 do Nest é que nós conseguimos usar o SWC de forma nativa.

**[00:50]** Isso aqui é muito bom. Então, eu consigo usar tanto para poder fazer a compilação e acelerar a compilação do meu projeto, bem como para os testes também. Então, tem a parte aqui do SWC. Então, a gente vai rodar exatamente esse comandinho aqui, que a gente não tem, perdeu por causa do Dev. A gente não colocou as dependências de Dev. Na verdade, tem mais uma dependência, que a gente já instalou isso no projeto, mas eu estou pegando aqui só para ficar mais fácil a parte de testes aqui. Eu poderia rodar esse comandinho aqui. Então... ele vai instalar o SWC.

**[01:37]** Just. Foi de bola. Aí, a gente vai chegar aqui nesse... neste cli JSON, nós vamos colocar aqui que... o nosso... Builder, na verdade. Quando a gente estiver fazendo o Builder, vai ser o SWC, ao invés de usar o próprio Webpack por padrão. Aí tem uma questão, não posso esquecer disso aqui, que é usar o type check igual a true, porque o SWC, ele só compila, ele não verifica a tipagem. Então, isso aqui é muito importante, porque toda vez que o Nest compilar, ele vai verificar a tipagem em TypeScript com o próprio TypeScript de forma separada, e depois ele compila.

**[02:27]** Então, ele mostra ali os erros. Se a gente não colocar isso aqui, ele vai compilando ali, e a gente não vê nenhum erro. De tipo, acha que está tudo ok e vai ser muito ruim. Dentro do package JSON, nós temos a configuração... do Jest, né? E eu não quero que isso fique aqui, eu quero que isso fique dentro do meu arquivo aqui. Então, vamos fazer aqui o seguinte. Eu vou copiar essa partezinha... daqui para cá. Agora ele vai começar, por causa do Preorder, que ele coloca aqui, toda vez que eu utilizo aspas, ele vai pedir para eu mover para apóstrofe.

**[03:20]** Vamos colocar essas configurações. A gente pode, inclusive, tornar isso bem mais simples, ou eu colocaria aqui embaixo. Vamos colocar aqui embaixo. Eu posso tirar esse Jest daqui de cima, isso aqui também. Fazendo aqui o atalho para o Preorder organizar a nossa vida, ele vai falar que essas duas informações aqui, elas estão duplicadas, né? Então, o transform... a gente vai pegar aqui, e vai jogar para cá. Para arroba SWC Jest.

**[04:09]** Aí que eu posso comentar. O que mais que eu tenho aqui? Essa parte eu tenho que ter, agora eu tenho que tomar cuidado, porque aqui vai ser barra-core. Como eu já estou dentro de source por causa do rootgear, isso aqui eu vou jogar lá para baixo. Vamos colocar tudo mais alinhadinho, que fica melhor. Então, eu joguei lá para baixo. Joguei lá para baixo, e comento esse aqui. E a gente tem todas as configurações do Jest para poder usar depois. E tem o coverage aqui, que acho que ele colocou lá embaixo. Não, não colocou lá embaixo, então. Depois a gente vai trabalhar com isso aqui também, então vou comentar.

**[04:55]** E o clear moxigotro, acho que não tem nenhuma outra informação aqui para cima, não. Então estão aqui as nossas configurações. Aqui está core-shared, beleza. Aí o SWC que a gente vai precisar trabalhar aqui com nesta, ele vai ser um pouco mais específico. Então vou colocar aqui, SWCRC. Vai ser esse camaradinho aqui. Então ele vai habilitar aqui o suporte a TypeScript, a decorators, a importes dinâmicos. O base URL a gente tem que colocar como raiz.

**[05:40]** Esse keep class names é porque quando ele faz a compilação, ele pode mudar o nome das classes que eu quero que ele mantém. Isso aqui já seria um atalho para a gente poder fazer os importes. Inclusive eu já vou pegar aqui para o test-config, depois se a gente quiser fazer, em vez de ficar fazendo os importes de forma absoluta, posso usar o arroba-core, também já aponta para o nosso arroba-core. Mas isso aqui não vai ser obrigatório, depois no fim do projeto que seria apenas umas otimizações, beleza. Então isso aqui está aqui, vou retirar isso do package.json, tornando ele bem mais simples. Maravilha. Está tudo ajustadinho aqui, acho que está tudo ok.

**[06:29]** Então agora vamos rodar o npm run-test. A gente já tem esse script aqui, ele vai rodar o jest diretamente aí, já tem o test-watch, inclusive a gente pode fazer assim agora. Esqueço que ele existe. Posso forçar aqui a execução de todos os testes, vamos ver o que ele está pegando aqui. Pasta, está pegando coisa que não devia aqui, na verdade. Eu vou pegar uma expressão regular, que a gente vai passar aqui para o jest-config, que vai ser essa aqui. Que inclusive vai ser, vou colocar no lugar dessa, que essa aqui vai contemplar lá aquele intspec e tal.

**[07:22]** Agora ele está pegando coisa do history, não era para ele pegar não. Então eu tenho uma extensão que fica versionando os arquivos, vamos ver se ele vai rodar. Já está vendo esses arquivinhos aqui? Ele não deveria pegar esses arquivos, ele está pegando. Eu passei aqui a source. E agora eu posso tirar essa pasta temp aqui também. Deixa ver se eu esqueci de alguma coisa. SWC está ali. Vou dar com o npm test apenas. Ele está dando a mesma coisa. Claro que ia acontecer, porque eu não estava com o jest-config na raiz.

**[08:09]** Erro básico aqui. Prestar mais atenção. Vamos rodar novamente então. Até excluir a pasta temp que não tem mais sentido agora. Vamos rodar aqui os testes. O que ele está cheando ali? Que a gente não tem o chance. Faltou. Então tem mais um pacote que a gente precisa instalar aqui que é o chance. Já está na memória aqui, é só rodar novamente o comando. Tem mais algum outro erro? Aparentemente o chance era o grande problema. Então bora rodar aqui. A gente não mudou nada, tem que passar tudo.

**[08:55]** Então passou tudo. Inclusive ele vai acabar rodando também o teste do controlador do nest e outros arquivos. Show de bola. Então a gente tem que ter pelo menos esse resultado para poder garantir que está tudo ok. Maravilha, pessoal. A gente já ajustou aqui essa parte dos testes. Na próxima aula eu quero rodar aqui pelo menos um test-c no emit só para ver se tem algum erro de tipagem, alguma coisa que a gente esqueceu. E aí a gente mata toda essa nossa configuração aqui. Então é isso aí e até a próxima.

---

← [Criando projeto Nest.js](../m10-integracao-com-nest-js/f344-m10-a02-criando-projeto-nest-js.md) · [Verificando erros de tipagem com tsc noEmit](../m10-integracao-com-nest-js/f344-m10-a04-verificando-erros-de-tipagem-com-tsc-noemit.md) →
