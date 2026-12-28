---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Kafka Streams"
aula: 7
titulo: "Criando consumidor para gênero"
duracao: "14:26"
status: transcrita
conteudo_id: 15523
video_id: "976b16c9-e1d9-4bad-940d-5e40fb4fbde0"
temas: []
---

# Criando consumidor para gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Kafka Streams](f345-m13-kafka-streams.md)

← [Entendendo o funcionamento do agregador de gênero](../m13-kafka-streams/f345-m13-a06-entendendo-o-funcionamento-do-agregador-de-genero.md)

## Transcrição

**[00:00]** Salve, 10, beleza? Conte na nossa saga que é a nossa API do catálogo. Para terminar essa questão com Kafka Streams, vamos ver a implementação do consumidor com o gênero. Então, já bora ver aqui o código. É o código que nós utilizamos para a categoria com a diferença que nós vamos ter um event pattern, não precisa nem ser aquele kconnect que nós criamos ali, por conta lá, para ele poder colocar o prefixo na frente, pode ser o próprio event pattern, simplesmente puxando o genres aggregate. Ele vai receber a mensagem, tanto criação quanto update, nós já temos um caso de uso que processa isso. Mas a questão é que o DTO aqui, que vai ser diferente, então eu criei um DTO separado. Como ele é idêntico ao save genre input, a única diferença vai ser o operation, então a gente coloca aqui uma validação nele, se é C ou se é U e tudo mais, aí no payload o new validation pipe, ele já valida logo de cara e eu posso passar aqui a própria informação pro save e general input, na verdade se eu quiser passar o save dá descartando o operation, né? E aí eu tenho o separado aqui pra poder fazer a exclusão. E a questão é que ele vai continuar recebendo quando tiver select, quando tiver um create, um update, esse consumidor aqui

**[01:40]** vai, na verdade esse render vai receber esses eventos. Eu até não vou mostrar isso, mas fica também um material adicional para vocês poderem estudar. Tem como a gente fazer filter, tem como fazer filter já para evitar que o meu consumidor fique descartando mensagens. Apesar disso ser bem rápido, mas eu estou utilizando os recursos necessários. Aí daria para poder trabalhar com esse conceito de fazer esse descarte aí também, ou tomar outras providências. Mas isso aqui já estaria de bom tamanho. Então, esse consumer, ele já fica registrado. O que a gente fez aqui em questão de categoria. registrado o que a gente fez aqui em questão do de categoria a gente colocou direto aqui no for root então vou colocar debaixo do imports então aqui vai ser genres consumer Vou colocar debaixo do imports. Então aqui vai ser genres, consumer.

**[02:50]** Então vamos rodar aqui o npm start com o kafka. Eu estou com o debug do... deixa eu tentar desativar o debug do VS Code. Quero desabilitar. Às vezes o VS Code dá pau assim, ó. Só funciona quando você faz o rebuild de volta. Vou fazer o rebuild aqui. É um bug que acontece com... na verdade até fora do dev container também. Quando você ativa esse debug e fecha e reabre o VS Code, ele passa a não funcionar, você reabre ele de volta, ele volta a funcionar uma vez que você desativou pronto, coloquei aqui pra poder fazer a execução, agora deu certinho mostrou aqui os logs, vou até verificar aqui o Kafka command que a gente tá usando, provavelmente o server com o retryable do aconfluent tanto faz, no final das contas o que importa é o consumidor funcionar, né?

**[04:06]** Depois a gente vai organizar essas informações que estão hardcoded aqui. Beleza, então, no caso aqui da... pegar o category consumer, se colocamos logs aqui, não colocamos? É bom colocar um log aqui, para que a gente veja que ele está processando, né? A gente não sabe se pode acontecer um um erro ou não. Aqui eu posso... porque eu não tenho o after, vai ser o PowerPillMessage ali com o string wi-fi. Show. Aí ele vai mostrar ainda ali a parte do rebalance, mas dá tempo da gente fazer todo o processo agora. Então vamos lá. Estou com o meu Kafka Streams rodando, Tom Gradle W Run.

**[05:08]** Já estou também com a minha outra aplicação rodando. Roda ela novamente aqui só. Precaução. E aí nós vamos criar um novo gênero. Aí criou um novo gênero. Agora vamos esperar aqui um log, vou até colocar um selecionado que a gente sabe quando os logs se movimentaram. Pronto. Vamos pegar aqui, primeiro, esse 63FA, só para a gente poder certificar que essa informação foi publicada. Beleza. A nossa aplicação não conseguiu processar a informação corretamente e foi lá para o retry, né?

**[06:11]** A gente vê que está funcionando realmente. E aqui ele mostra até o descartar, porque quando a gente olha que ele fez o rebalance, ele vai descartar, ele mostrou ali, então tem o read que ele descartou, e agora ele vai fazer o processamento. O índice que não existe Eu esqueci de fazer Quando eu matei todos os containers Ele Não criou o índice aqui Agora eu tenho que só olhar Uma coisa em relação Ao mapeamento.

**[07:08]** Genre is deleted. Ah, o mapeamento eu acho que eu já tinha atualizado. O mapeamento estava ok. Então, vou fazer aqui um put para ele poder gerar o índice com o mapeamento. Beleza, então a gente tem um tratamento de erro. Já foi para dead letter. Infelizmente, né? Aconteceu. Agora vamos mandar um novo aqui. E agora parece que já foi. Vamos atualizar. Aí o 79 está ali. E ele deu erro de AntevalidationError.

**[08:02]** Ele veio processar. Vamos verificar se tem alguma informação faltando ou discrepante, porque provavelmente vou pegar essas informações aqui a gente pode confirmar primeiro com save a gente pode confirmar primeiro com save genre input então eu tenho genre id tá certo, o name tá ok, o isactive isactive está aqui embaixo a gente está deixando ele ser vários formatos e o CreatedAt a gente também não logou o erro, que seria interessante logar CategoriesId Aqui a gente pega todas as informações Aí também eu fiz um save aqui também Eu vou olhar exatamente o que é pra gente poder ver ali Mas é só questão de erro de validação mesmo.

**[09:27]** E na verdade o erro é meu mesmo, o erro bem básico aqui, né? Porque ele tá dando aquele AntValidationError porque ele não tem a categoria, né? Então, é claro que a gente tem que criar a categoria antes, senão não vai funcionar. Então vamos fazer aqui o seguinte, ó. Isso é óbvio. Bom que você não passa pelo mesmo erro. Então vamos criar aqui a categoria antes. Aí ele fez a operação bonitinha, ela tem que constar lá no banco de dados, beleza. Então agora, como já está nessa variável aqui, eu posso criar o meu gênero então vamos aguardar ele se mexer aqui tomara que ele já não tenha se mexido eu acho que não Se ele fazer aquela análise ali e tal, ele demora pelo menos uns 5 a 10 segundos, beleza Então agora...

**[10:37]** Aí processou sem erro Então agora a prova dos 9 é justamente consultarmos o documento. Você já tem aqui o endpoint para isso, já né. O problema é justamente saber qual é o... na UID a gente sabe, né. A gente sabe qual é a id que é esse aqui então aqui vamos passar e tá aí o nosso documento genre está tudo certo genre name e tudo mais pronto aí o caso de fazer aí já é o name e tudo mais pronto aí o caso de fazer para o vídeo o model de vídeo vamos pegar aqui o vídeo ponto aggregate o vídeo tem três relacionamentos ele tem categoria, gênero e cast member para poder fazer o consumidor muito simples no caso aqui do Kafka Streams eu vou deixar como dever de casa pra vocês vamos voltar aqui pro Streaming Aggregates Application eu teria esse mesmo aqui pra transaction pro vídeo esse aqui seria, criaria um pro vídeo, e aqui três um pra categoria um pra gênero

**[12:17]** e outro pra cast member pra poder fazer o rastreamento, é o mesmo código até pra criar uma abstração será? dá pra fazer algumas coisas no Java Criar somente uma classe Acho que ficaria bagunçado Enfim, aí seria outra seara, né? Você consegue fazer isso Criar aqui uma topologia A gente teria algo assim, ó Video aggregate Topology Config aggregate topology config e aí poderia rodar os dois ao mesmo tempo. Aí entrariam outras questões, pode colocar multitread, multiprocessos, para poder processar mais rápido, isso aí vai de acordo com o que é necessário, mas a gente consegue fazer toda essa situação então, é isso pessoal, né que legal todo esse conhecimento então, estude bastante isso aí, recomendo que você brinque mesmo que você não vá utilizar, se você não está utilizando Kafka nesse momento agora, tenho certeza que vai te dar mais conhecimento em Java, você vai entender mais esse conceito de stream, que é um conceito que existe no próprio Node, existe no Java que está sendo utilizado ali também, fora da questão de Kafka, são conceitos se você quer ser um profissional qualificado, você tem que saber lidar.

**[13:44]** Você vai saber conversar mais sobre isso, você vai ter contato com outras pessoas e vai ter confiança no que você está falando, enfim. Você vai evoluir como profissional e pense que várias outras pessoas, muitas pessoas no mercado não estão preocupadas com isso, só querem saber o básico. É isso aqui que vai diferir você. Eu costumo falar que conhecimento nunca a gente joga fora. Mesmo que isso aqui você não vá usar o Kafka, só isso aqui já vai te dar conhecimento que vai te ajudar em muitas outras coisas no que você faz no seu dia a dia. Então, maravilha, vamos evoluir nossa saga. É isso aí e até a próxima.

---

← [Entendendo o funcionamento do agregador de gênero](../m13-kafka-streams/f345-m13-a06-entendendo-o-funcionamento-do-agregador-de-genero.md)
