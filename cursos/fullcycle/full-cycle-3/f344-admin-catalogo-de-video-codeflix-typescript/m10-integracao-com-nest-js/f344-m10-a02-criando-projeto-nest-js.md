---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Integração com Nest.js"
aula: 2
titulo: "Criando projeto Nest.js"
duracao: "10:48"
status: transcrita
conteudo_id: 11613
video_id: "943727e9-405a-4f7a-8db8-4151bab71650"
temas: []
---

# Criando projeto Nest.js

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Integração com Nest.js](f344-m10-integracao-com-nest-js.md)

← [Curso básico de Nest.js](../m10-integracao-com-nest-js/f344-m10-a01-curso-basico-de-nest-js.md) · [Reconfigurando SWC e Jest](../m10-integracao-com-nest-js/f344-m10-a03-reconfigurando-swc-e-jest.md) →

## Transcrição

**[00:00]** Salve das Beleza! Continua a nossa saga aqui no nosso CodeFix, nosso admin do catálogo. Agora nós vamos criar o projeto NestJS e já vamos deixar ajustada ali as estruturas de pastas para a gente poder começar a fazer a nossa integração, tá? Então, bora lá para o nosso VS Code. Sem mais delongas, a gente pode fazer aqui um npx nest new nest, se ele não vai rolar aqui dessa forma, a gente vai ter que fazer o seguinte aqui. Bom, vou pegar aqui o meu terminal e vou abrir a minha estrutura ou até melhor a gente precisa do command line do nest no nosso projeto Então, vamos pegar aqui o nosso Dockerfile antes do usuário Node eu posso fazer instalações globais com o npm, né? Então, vou fazer o npm install menos g arroba nestjs barra cli arroba 10.1.17 que é a versão que eu vou usar aqui.

**[01:24]** Quando o nosso container subir, o command line do nest já vai estar disponível. Eu até pensei em entrar, o meu pensamento era entrar com o usuário root e fazer essa instalação, mas é melhor a gente manter isso dentro do próprio projeto. Vamos fazer aqui o rebuild container, então ele vai recarregar e a gente vai ter esse nest lá. Então, ele vai recarregar tudo de novo aqui e a gente vai gerar o nosso projeto. Quero fazer tudo dentro do próprio container, não quero fazer nada na minha máquina, eu já tenho aqui o CLI do nest na minha máquina, mas eu não quero mexer com ele não. Acredito que ele não vai demorar muito para poder voltar, mas a gente vai gerar o nosso projeto e organizar as passas ali para que a gente saiba muito bem o que é o core, a gente vai chamar de core e o projeto nestjs no final das contas.

**[02:16]** Ele vai fazer aqui algumas instalações, na hora que ele voltar, eu volto aqui novamente. Pronto, ele já fez aqui a instalação, então agora se a gente fizer aqui, vamos pegar o terminal e digitar nest, está aqui o nosso command line. Então, nós vamos gerar um novo projeto aqui, vamos fazer um nest new nest, nada que um bom nest não resolva o nosso problema. Aí vamos dar ok no npm, aqui tanto faz o gerenciador de pacotes, mas claro que a gente poderia usar yarn ou pnpm, tem várias outras opções e otimizações, mas isso é um detalhe que depois a gente pode arrumar ou trabalhar com o próprio npm mesmo. Ele vai fazer aqui as instalações e aqui enquanto ele está fazendo, deixa eu já conversar com você sobre essa integração aqui com o próprio node. Uma possibilidade que a gente poderia fazer aqui, é que a gente tivesse uma separação por exemplo do core e do nest, cada um com seu devido package.json, a gente consegue ter subprojetos tendo um monorepo aqui, e eles conseguem conversar um com o outro. Essa configuração aqui é uma configuração mais avançada, permitindo que esse core fosse reusado em outros lugares,

**[03:56]** vai que a gente tem que usar alguma coisa que a gente queira tornar isso aqui uma biblioteca. Essa configuração a gente pode fazer em um módulo extra para o final do curso, eu não quero fazer isso aqui porque isso vai impactar com que a gente trabalhe com recursos do node como subpaths, a gente vai ter que fazer configuração no SWC, no TypeScript, e a gente vai gastar algumas aulas para isso. Isso é um detalhe depois de ajuste do projeto que a gente pode fazer mais tarde, se vocês se interessarem, pode mandar feedback no fórum que depois a gente grava esse tipo de conteúdo como um extra. Então vamos tirar isso aqui fora, vamos ver se ele já criou o nest, beleza. Então a gente vai fazer uma integração aqui bem simples para poder ficar fácil da gente continuar desenvolvendo o nosso projeto.

**[04:56]** Vamos fazer aqui essa partezinha desses arquivos, vamos colocar aqui um temp, só para não confundir isso aqui, vou colocar isso aqui dentro de temp, eu quero fechar a minha NodeMod, o SQLJ vai ficar louco ali no que eu fiz, então eu vou matar a minha NodeMod e agora eu vou pegar a NodeMod ali de dentro também, vamos matar ela, e aí eu quero copiar aqui para a pasta source, eu vou pegar essa nossa partezinha aqui do core, eu vou chamar de core e eu vou jogar tudo isso para dentro aqui.

**[06:00]** Então o shared vai para core, o category também vai para core, então a gente sabe onde está o nosso core, isso aqui é muito importante. No caso do jest.d, a gente pode deixar aqui e aí a aplicação do nest vai ficar aqui na própria raiz, então a gente vai pegar esses arquivinhos aqui, eu vou recortá-los, passar para a pasta source, pronto, a pastinha de teste ela vai vir aqui para a raiz do nosso projeto, os arquivos da raiz do nest vão ir para a raiz do nosso projeto também, então não tem mais nada aqui, posso clicar nessa parte, beleza.

**[07:04]** O testconfig que o nest já criou, já serve para a gente poder trabalhar, então a gente vai usar ele como referência, ele tem também o testconfig do build, a gente vai usar como referência também. O package.json nós vamos ter que ajustar com as dependências, o gitignore, agora a gente vai olhar aqui o nosso gitignore, eu só preciso passar essa history aqui. O swc a gente vai deixar aqui por enquanto, agora os outros arquivos aqui, esse, esse, esse, vou passar eles para a raiz, beleza.

**[07:56]** E agora eu quero as dependências aqui, o que a gente precisa da nossa aplicação, a gente precisa dessas dependências aqui, então eu vou passar elas para cá, depois dá para a gente poder ordenar isso aqui. .env na verdade nem precisaria, porque o próprio nest já tem, mas é bom a gente deixar aqui a intenção que a gente precisa disso, .colize, isso aqui precisa, o .colize3 e o .uid, ok, beleza. Então, vamos tirar esse package.json daqui, testconfig, também não precisa, a parte de testes a gente vai remodelar, não quero colocar exatamente nessa aula, e essa parte aqui também não.

**[08:56]** Eu vou deixar essa parte aqui do swc apenas como referência, aí tem o readme aqui, eu vou pegar o readme dele, vou matar o readme que ele criou, vou passar o meu readme para cá. Então, a gente vai configurar o teste na próxima aula, mas vamos fazer aqui o npm install, inclusive não tem problema ter o lock, só a gente fazer o install aqui, vai dar tudo certo, e com o teste também a gente vai avaliar se está tudo ok. Deixa ele fazendo ali o install, então olha só a estrutura que a gente vai ter aqui na source, a gente tem os arquivos, inclusive esse aqui, ele pode ficar dentro do próprio core, a gente vai ter os arquivos normais do nest aqui, depois a gente vai ter uma pasta para poder organizar os módulos do nest, para poder separar do core, para a gente não fazer confusão.

**[10:04]** Então, basicamente a gente tem o core, usando as configurações básicas aqui, a gente está tendo uma mescla dos dois projetos, a gente não precisa mexer em mais nada. A gente vai saber se está tudo certo, exatamente, tem a questão do config lá com o env que a gente vai ter que mudar, eu vou até já fazer isso aqui, aqui na infra, eu vou ter que voltar um diretório a mais, porque a gente criou um core ali, então esse aqui eu já vou deixar pronto, já está alinhadinho, na próxima aula a gente com os testes ali faz o realinhamento de volta para poder dar continuidade à integração do nosso projeto pessoal. A pasta tem que a gente deixa temporariamente, então é isso aí e até a próxima.

---

← [Curso básico de Nest.js](../m10-integracao-com-nest-js/f344-m10-a01-curso-basico-de-nest-js.md) · [Reconfigurando SWC e Jest](../m10-integracao-com-nest-js/f344-m10-a03-reconfigurando-swc-e-jest.md) →
