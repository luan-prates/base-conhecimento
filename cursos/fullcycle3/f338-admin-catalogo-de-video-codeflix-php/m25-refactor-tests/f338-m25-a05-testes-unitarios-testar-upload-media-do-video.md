---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Refactor Tests"
aula: 5
titulo: "Testes unitários testar upload media do vídeo"
duracao: "08:48"
status: transcrita
conteudo_id: 8720
video_id: "75ad9b7f-00de-4c2c-aa45-2d7ee3c2b711"
temas: []
---

# Testes unitários testar upload media do vídeo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Refactor Tests](f338-m25-refactor-tests.md)

← [Corrigir assinatura do método storagefiles](../m25-refactor-tests/f338-m25-a04-corrigir-assinatura-do-metodo-storagefiles.md) · [Testes unitários testar uploads arquivos no caso de uso](../m25-refactor-tests/f338-m25-a06-testes-unitarios-testar-uploads-arquivos-no-caso.md) →

## Transcrição

**[00:00]** Continuando a nossa etapa de refatoração dos testes, agora a gente tem um outro ponto. Então é importante a gente vir aqui no nosso Use Case e validar quais são os processos que a gente tem. Nós já temos aqui a nossa parte de validação dos IDs, a gente já fez o teste aqui, verifica se realmente está validando os IDs. Ou seja, quando a gente recebe no DTO de entrada uma quantidade de IDs e o repositório retorna uma quantidade diferente, então tem uma exceção, tem alguma coisa errada, uma incoerência. Então já estou recepto e já testou isso e está tudo em paz. Próximo passo, a questão da entidade está ok, porque quem faz isso é o próprio Builder, então siga em paz. A questão do insert, está tranquilo também, depois a gente vai fazer a questão de space para verificar se realmente está chamando o método insert, ou seja, para a gente validar isso, a gente vai fazer isso depois também. Mas também está ok, porque se tiver alguma exceção, quem vai estourar essa exception é a própria camada de infra, que é ali o próprio Largo, o próprio Framework.

**[00:49]** Ele estoura essa exception, a gente já tem todo o tratamento, já faz o rollback, tudo ok, beleza. Então agora o próximo passo é a gente testar aqui o nosso storage files, para verificar como está a nossa questão de upload. Quando eu passo o arquivo? A Tgm vai testar o upload em si, a gente vai simular que o upload aconteceu. Então quando eu passo arquivo, está dando certo? O que está acontecendo? Eu passei arquivo. O que ele está me retornando? Está me retornando o pref do arquivo? Inclusive aqui a gente vai pegar alguns bugs, porque o nosso sair aqui tem algumas coisas que a gente tem que se atentar, que estão erradas. Enfim, agora o nosso teste tem que pegar isso. Vamos criar um novo teste, depois do nosso DataProvider aqui. Vamos clicar em teste, upload files.

**[01:40]** Beleza, vamos criar aqui o nosso teste. Então eu vou pegar o nosso use case, que é o que eu peguei aqui de cima. Para adiantar para a gente. O nosso use case. O nosso UDTO de entrada, e agora mudou alguns pontos, que por exemplo, até então o nosso UDTO de entrada aqui, a gente está malcando ele, pode ser só uma instância, vai dar na mesma, não muda nada para a gente. Se olhar o nosso próprio UDTO de entrada, ele tem aqui para trabalhar com o vídeo, com trailer e etc. Porém o nosso UDTO não está preparado para trabalhar com isso. O que eu vou fazer? Vou ocupar isso daqui, para a gente conseguir estimular esses casos. Vou trazer para cá, de forma que a gente vai poder receber esses parâmetros, de forma opcional, ou receber um array ou NULL, recebendo um valor de full ou de NULL.

**[02:30]** Beleza? E aqui eu vou passar estes valores. Aqui. Beleza? Mudei o nosso UDTO, de forma que agora eu posso trabalhar com arquivos, só para ver se não quebraram nada. Sempre importante dar os testes aqui. Está tudo certo, só tem um warner aqui, porque a gente tem um teste que eu não acabei fazendo testes e acertações nele. Mas de forma geral está ok. Beleza, não quebrou nada, bem importante. É importante a gente ir testando, porque se você quebrar alguma coisa, depois você responde que você quebrou, sendo aquilo que está fazendo agora, se é algo que você já tinha.

**[03:16]** É importante seguir nesse passo a passo. Beleza. Então, o que a gente tem que fazer agora? No nosso mock de input, agora eu vou passar um arquivo, simular que a gente recebeu um arquivo. Então, eu vou passar o nosso video file. E, quando a gente receber um arquivo, o que a gente vai receber? Lá no nosso controller, vai pegar aqui um files, porque a gente tem que passar o dado mais purista possível. Eu não posso passar aquele tipo de largo, passar um request file, porque aí é um tipo de largo ferrado. Então, aqui no nosso DTO, como a gente tem que receber algo puro da linguagem, então vai receber aqui um files, por exemplo. E aqui é onde a gente vai pegar files, por exemplo, image. Então, eu mandaria isso daqui. Então, logo isso aqui retorna algumas informações, como o temporário, onde está o arquivo armazenado temporariamente, qual que é o tipo, extensão, etc, etc, etc.

**[04:07]** Você pode conferir isso aqui na documentação. Mas, basicamente, para o nosso teste aqui, eu vou passar algo simulando o que é isso. Por exemplo, eu vou passar aqui onde está o caminho temporário, tem MP. Aqui vai estar dentro de MP, barra, file, ponto. Na verdade, nem tem extensão, mas eu vou colocar a extensão. Aí tem outras informações, como name, etc, etc, etc. Mas, aqui é onde eu preciso realmente passar um array para o valor não ser nulo. Então, com isso, eu já estou simulando o que a gente está fazendo no upload de arquivo. E a gente tem aqui o nosso mock do nosso transaction, não do transaction, do nosso file storage, que o metastore, que é o que vai utilizar quando passa um arquivo, ele está simulando que deu tudo certo e repara para a gente o pdf onde armazenou esse arquivo.

**[04:56]** Então, veja aqui o nosso moffit.ok. E agora a gente vai utilizar ele. Uma vez que eu passei, automaticamente ele vai tentar fazer o upload desse arquivo. E eu vou analisar esse response, então vou dar um dump para a gente ver o que vem aqui. Mas, o que realmente importa para mim é que ele tem que retornar agora o path do vídeo no output. Vamos dar um rotas test, vamos ver. E, falhou, vamos ver porque, porque. Um teste, zero exceções e um erro. O erro é porque a propriedade entity lá no nosso createVideoUseCase. Indefinida a propriedade entity.

**[05:46]** Perceba que já está pegando alguns bugs, então vamos abrir aqui o nosso UseCase. Vou seguir só para ver onde está. Vai ser esse entity. Contro B. Contro J. Contro P. Contro C. Agora vamos tentar esse entity. Aqui. C. Esse aqui está falando qual linha que é. A gente tem que acertar uma variável entity que não existe. Na realidade está aqui, no nosso base. Porque como ele estende do base, então fala que o erro está nele. Deixa eu vir aqui no nosso base e ver o que está errado. Vamos ver aqui.

**[06:33]** Talvez em algum lugar estou passando entity direto. Aqui, estou passando desentity. Ou seja, no nosso evento eu passei desentity. Errado. O que eu vou fazer? Eu tenho minha entidade aqui. Vou armazenar na varável chamada entity, porque eu vou utilizar ela também. Entity. E aqui eu passo em um desentity mais. Agora, entity. Vou ver se mais algum lugar eu utilizei isso. Não. Só aqui. Ou seja, veja que está chegando aqui. E no momento de separar o evento, depois a gente faz a verificação também.

**[07:18]** Verificação antes de separar o evento. Com o speech a gente vai verificar isso. Importante isso. Já que a gente mockou o evento. E pegamos um bug. Veja que é um bug que provavelmente passaria batido e sairia estourando na nossa cara depois que tivesse dado merda. Desculpa. Só dar aqui de novo. Maravilha. Agora a gente tem o nosso retorno. E o que importa para mim é isso daqui. Veja que retornou todas as informações básicas. Fez o nosso DTO de saída. Está ok. A gente sabe que está retornando esse DTO de saída. Perfeito. Retornou o ID, o título, a descrição, o cibulante. Que esse dado foi realmente persistido. E o que realmente importa para mim é isso daqui. Porque o nosso mock do Firestore. Ele retorna o pep simulando que fez o upload desse arquivo.

**[08:04]** Porque aqui a gente não tem que testar o comportamento do nosso upload de arquivos. Mas sim, mockar esse comportamento. E funcionou. É exatamente o que a gente precisa. Então, o que a gente pode fazer? Logo, o valor de full para vídeo vai ser null. Então, a gente vai usar o que diz. Está certo. Not null. Então, se o valor não for null. Então, o que é o valor atual? Então, eu pego o nosso response. Vamos lá que esse response é o nosso DTO. Divide o file. Não pode ser null. Vamos rodar aqui para ver. Perfeito. Maravilha.

---

← [Corrigir assinatura do método storagefiles](../m25-refactor-tests/f338-m25-a04-corrigir-assinatura-do-metodo-storagefiles.md) · [Testes unitários testar uploads arquivos no caso de uso](../m25-refactor-tests/f338-m25-a06-testes-unitarios-testar-uploads-arquivos-no-caso.md) →
