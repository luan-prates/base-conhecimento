---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "API Rest de Categoria"
aula: 24
titulo: "Configuração para recriar tabelas a cada teste end to end"
duracao: "05:37"
status: transcrita
conteudo_id: 11793
video_id: "8442d8d9-fa19-40b8-a8ee-43570add4951"
temas: []
---

# Configuração para recriar tabelas a cada teste end to end

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [API Rest de Categoria](f344-m11-api-rest-de-categoria.md)

← [Fazer debug com supertest](../m11-api-rest-de-categoria/f344-m11-a23-fazer-debug-com-supertest.md) · [Teste end to end da exclusão de categoria](../m11-api-rest-de-categoria/f344-m11-a25-teste-end-to-end-da-exclusao-de-categoria.md) →

## Transcrição

**[00:00]** Salve, Deus. Beleza? Continuando a sessão aqui no nosso Code Free, só assistindo do catálogo. Agora que nós estamos trabalhando com o end-to-end, nós temos que tomar cuidado com uma cilada nesse end-to-end da forma que nós estamos trabalhando. Porque algo que faz parte do DNA do Jest é rodar os testes de modo paralelo. E com essa configuração do end-to-end, nós estamos apontando para apenas um banco de dados. Então, se eu tiver vários testes, não precisa necessariamente ter arquivos diferentes, mas a gente pode ter um teste each, e vários testes seriam executados de forma paralela, e a cada teste a gente destrói as tabelas e recria de volta.

**[00:47]** Então, quando um teste recriou as tabelas, outro começa a executar, ele também vai lá e recria, enquanto o outro está tentando fazer uma criação, esse primeiro dá um erro ali que a tabela não existe, dá algum outro tipo de erro, a gente acha estranho o que está acontecendo aqui. Então, vamos aqui para o VS Code, porque a gente não tem esse comportamento ainda de recriar, a gente não fez ainda a cada teste dele recriar as tabelas. E como que a gente vai fazer isso? No StartApp, a cada BeforeEach, nós vamos pegar aqui a instância, pode ser até depois... Por enquanto, não tem nenhum motivo para ser depois aqui do init.

**[01:38]** A gente consegue até, inclusive, pegar do módulo fixture aqui, a instância do SQLite. Então, eu faço assim, getConnectionToken, ele vai importar ali do pacote, essa aí é a SQLite, aqui nós vamos ter a instância do SQLite, se eu colocar SQLite, pode ser o TypeScript aqui, é a instância dele, a gente vai ter nessa variávelzinha. Então, a gente simplesmente faz um SQLite, assim que for, ele vai matar as duas tabelas. E vai recriar de volta, tem que colocar um await aqui, senão não funcionaria.

**[02:28]** Beleza. Então, agora vamos fazer aqui o seguinte, eu vou rodar todos os testes ao mesmo tempo, eu tenho já os outros testes colocados aqui, a gente vai ter uma aula para cada um, para ver certinho toda a execução desses testes, mas eu só quero fazer uma experimentação rolando tudo aqui da forma direta do jesting. A gente vai ver uma concorrência entre esses testes, vai começar a dar um monte de zica ali. Pode ser que às vezes não dê erro, depende do volume de testes, mas a gente vai ter testes criando, destruindo tabela e fazendo um monte de coisas. Então, se a gente estiver usando um SQLite em memória, posso rodar dessa forma em paralelo, mas a gente vai ter que rodar de forma síncrona, mesmo com o watch, a gente passa exatamente essa opção aqui, que é o run in band, é a opção do jesting que ele vai rodar sequencialmente.

**[03:35]** Então, ele vai esperar um teste acabar para poder rodar o outro e tudo mais. Mas precisa, necessariamente, dessa opção? Não. E a gente quiser algo mais sofisticado, mais performático ainda, aí a gente ficaria aqui só pensando em como tornar isso mais performático. Eu poderia criar uma lógica aqui na minha aplicação para que cada teste que eu tivesse criasse um banco de dados no MySQL novo. Aí cada teste está com seu banco de dados, não tem concorrência, ele não tem uma race condition entre os testes. Ok. Aí tudo pode executar de forma paralela e vai ser mais rápido, mas aqui a gente vai executar run in band.

**[04:21]** Inclusive, eu dei um erro aqui no teste, que deve ser alguma coisa que eu devo ter feito aqui de errado. O problema era sempre um await. Tinha um await faltando aqui na hora de criar. Ele não tinha o await, e os testes estavam executando antes de ele criar essa categoria. Mas depois a gente fala sobre esses testes. Toda vez que eu salvar aqui um teste end-to-end, olha que ele vai executar com um pouco mais de lentidão. Ele executa cada um... Dentro do arquivo de teste, ele executa também... Dentro do test sheet, ele executa cada um de forma sequencial. Aí fica como dever de casa.

**[05:06]** A gente depois, se quiser, pode colocar no módulo extra, não é foco aqui do curso. São otimizações para a gente ter o nosso end-to-end executado de forma mais rápida. Isso aqui são apenas os testes mais comuns, a forma mais comum que a gente faria para poder lidar aqui com o Jest. Então, nós estamos sempre quebrando o nosso banco e recriando novamente, pessoal. Então, com isso feito agora, vamos olhar os outros testes. É isso aí e até a próxima.

---

← [Fazer debug com supertest](../m11-api-rest-de-categoria/f344-m11-a23-fazer-debug-com-supertest.md) · [Teste end to end da exclusão de categoria](../m11-api-rest-de-categoria/f344-m11-a25-teste-end-to-end-da-exclusao-de-categoria.md) →
