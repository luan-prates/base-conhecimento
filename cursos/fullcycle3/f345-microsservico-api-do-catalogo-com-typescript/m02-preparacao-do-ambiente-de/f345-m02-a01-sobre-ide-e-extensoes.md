---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Preparação do ambiente de desenvolvimento"
aula: 1
titulo: "Sobre IDE e extensões"
duracao: "06:54"
status: transcrita
conteudo_id: 13751
video_id: "8bd0d4b0-f316-4d0c-be14-11352e14184b"
temas: []
---

# Sobre IDE e extensões

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Preparação do ambiente de desenvolvimento](f345-m02-preparacao-do-ambiente-de.md)

← [Recomendações de leitura](../m01-apresentacao-do-projeto/f345-m01-a04-recomendacoes-de-leitura.md) · [Criando projeto](../m02-preparacao-do-ambiente-de/f345-m02-a02-criando-projeto.md) →

## Transcrição

**[00:00]** Talvez, beleza? Continuando a nossa saga aqui, a nossa API do catálogo, vamos falar sobre IDE. Eu acho que está meio óbvio que a gente vai acabar utilizando o VS Code, mas convém empoderar aqui sobre a IDE que eu vou utilizar, as extensões e outras configurações pertinentes para que você entenda o ambiente que eu estou utilizando e provavelmente isso vai agregar mais dicas aí para o seu ambiente de trabalho também, porque mesmo que você esteja utilizando outra IDE, na verdade, tanto faz, desde que tenha um bom suporte para TypeScript, de certa forma, a gente acaba utilizando o VS Code de uma forma ou de outra. Então, bora lá, pessoal. A gente não criou o projeto ainda, é claro, estou com o projeto antigo aqui em aberto para ter o VS Code aqui aberto. Então, eu vou utilizar o VS Code por toda a conveniência dele. O VS Code, cada vez mais, vem se notabilizando como uma IDE gratuita que suporta várias linguagens de programação e TypeScript, a gente não precisa fazer nada, na verdade. É claro que tem várias extensões que vão agregar valor, que vão nos tornar mais produtivos. Então, vou usar o VS Code aqui, mas não quero obrigá-los a usar nenhuma outra IDE. Você pode usar aí, tem aquele fleet da JetBrains, que é o concorrente direto do VS Code, WebStorm, que seria a opção mais web que você poderia usar aí, sem focar em outra linguagem, mas todas aquelas ideias lá da JetBrains suportam Node com TypeScript, então, tanto faz.

**[01:40]** Mas o VS Code tem um excelente suporte. Eu quero falar das extensões que já estão aqui, na verdade, no meu projeto, que são muito úteis para a gente poder trabalhar com um projeto qualquer que seja TypeScript. O SLint, que vai se conectar ali com a lib SLint, vai fazer a análise de várias coisas no código. Como o próprio Nest já configura um monte de regras do SLint, então, com essa extensão, a IDE já te mostra os problemas, já vai circulando variáveis, funções, enfim, o que a gente está fazendo errado. Então, é algo muito importante. O Preorder, que serve para a gente poder fazer alinhamento de código, é uma extensão justamente focada nisso e se conecta ali com o que vai instalado também na NodeMod. Você pode olhar que tem um Preorder ali, então, ajuda a alinhar JavaScript, JavaScript, HTML, tem todas essas várias linguagens aqui e o VS Code já faz duas configurações. A gente tem mais configurações que essas aqui. Você pode colocar o número de colunas e linhas para ele poder usar como referência para poder alinhar o código. Nós vamos utilizar mais uma vez nesse módulo a extensão REST Client, porque em muitos momentos a liga Elasticsearch, Apache Kafka, Kafka Connect, a gente vai fazer requisições o tempo inteiro. Então, REST Client ajuda muito. Na verdade, confesso que antes eu

**[03:21]** utilizava bastante o Postman. O Postman é muito bom, na verdade, mas até que eu não sinto problemas com ele ser pesado hoje em dia, porque minha máquina é muito boa, mas é muito mais conveniente usar o REST Client. Eu expliquei isso no módulo passado também. Você cria o arquivo em HTTP e faz as suas requisições. Para a questão de testes, eu vou voltar mais uma vez a utilizar aquela extensão JestRunner, aquela extensão que habilita, ali no meio do código, um link para você poder rodar, tem um link também para poder fazer o debug. Essa extensão continua sendo atualizada. A última atualização dela aqui, dia 28 do 3, ela estava um tempo sem ser atualizada, mas não tinha nenhuma mudança expressiva. Mas eu recomendo também, se você quiser instalar, a extensão oficial do time do Facebook que mantém. O Jest tem essa extensão aqui, que é o autadgest. Ela vai acabar habilitando essa parte que você consegue identificar todos os testes e rodar.

**[04:27]** Aqui clicando é muito útil também. Tem a parte que ele fica ali rodando os testes de forma automática. Normalmente eu não gosto disso, porque você fica fazendo várias mudanças. Às vezes tem um teste com algum problema, aí começa a quebrar, você tem que parar, reiniciar a ideia, enfim. Eu prefiro rodar de forma manual, mas são duas extensões que a gente vai acabar utilizando de uma hora ou outra aqui no curso. E por último, quero reservar a extensão Docker, obviamente, que serve para a gente poder ter uma experiência melhor com o Docker, que a gente consegue ver aqui os containers, consegue fazer um monte de coisas, ver algumas informações sem ter que rodar a linha de comando. E o DevContainer, que nós vamos utilizar mais uma vez aqui no curso. O DevContainer vai ser a extensão principal que vai conectar o VSCode dentro do container, dar toda aquela experiência. Eu posso ver esse módulo sem usar o DevContainer? Pode, mas aí você vai estar perdendo uma ergonomia, vamos dizer assim, porque o VSCode conectado dentro do container, todas as suas extensões olham para dentro do container.

**[05:36]** Você não precisa ficar toda hora abrindo o terminal lá com Docker Composer, com o stack app bash, enfim. Você nem lembra que você está executando com Docker no final das contas. Inclusive, vou passar uma nova configuração que eu tenho usado em alguns projetos. O DevContainer cresceu de uma forma que hoje ele é uma especificação. Outras ferramentas, não a Microsoft, também tem utilizado ele. É algo monstruoso e a gente consegue criar múltiplos ambientes. Então, posso ter um .devcontainer com dev, teste, prod. Aí você roda ali ambientes totalmente separados e fica fácil dinamizar vários ambientes que você tem na sua máquina. Então, é isso que eu vou utilizar durante todo o curso. Eu acho que não tem mais nenhuma outra ferramenta, somente essas extensões e o próprio VSCode, mas como eu falei, esteja livre.

**[06:40]** Mas já está claro aí o que vai ser utilizado. Então, pessoal, vamos seguindo a nossa saga porque o que a gente vai fazer na próxima aula, nós vamos criar o nosso projeto. Então, é isso aí e até a próxima.

---

← [Recomendações de leitura](../m01-apresentacao-do-projeto/f345-m01-a04-recomendacoes-de-leitura.md) · [Criando projeto](../m02-preparacao-do-ambiente-de/f345-m02-a02-criando-projeto.md) →
