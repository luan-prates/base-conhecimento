---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "RAG"
aula: 31
titulo: "Entendendo código de indexação"
duracao: "06:23"
status: transcrita
conteudo_id: 18451
video_id: "3ca8b132-1afe-46bd-bee6-9b5bb8c55627"
temas: []
---

# Entendendo código de indexação

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [RAG](fc11-m06-rag.md)

← [Manifest, hash e reindexação idempotente](../m06-rag/fc11-m06-a30-manifest-hash-e-reindexacao-idempotente.md) · [Expondo o Knowledge Chat como API](../m06-rag/fc11-m06-a32-expondo-o-knowledge-chat-como-api.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente falou sobre essa reindexação e eu queria mostrar rapidamente aqui, porque também não é nenhum bicho de sete cabeças. Basicamente, se eu for no manifest.py, o que esse cara fez? Ele tem o nome do nosso pipeline, porque eu posso ter vários pipelines, cada pipeline pode ter uma estratégia, tipos de documentos diferentes, então vai depender muito de como quer trabalhar. Eu defini aqui onde vai ficar gravado o arquivo de manifesto. E aqui eu tenho uma função chamada DocumentHash, que ele vai dar um SHA 256 em cima do documento, ou seja, ele vai ser um documento único. Ele vai carregar o manifesto, ou seja, ele vai basicamente ler esse cara.

**[00:49]** Aqui eu tenho a função onde eu salvo esse manifesto. Então, basicamente, esse arquivo apenas faz o hash. E ele faz o carregamento do manifesto e ele salva o manifesto. Basicamente é isso. Agora, o que muda realmente é aqui. O nosso arquivo de ingestão, ele continua o mesmo, quase o mesmo. Então, eu até ocultei aqui as funções que não mudaram, que a gente estava acostumado. Mas agora, essa função do chunk document, ela mudou. Por que eu estou dizendo isso? A gente está fazendo o splitter, a gente está selecionando as seções. Na hora que a gente vai para cada documento, Olha só que interessante agora. Eu tenho os metadados que eu estou acostumado, mas uma das coisas que você vai perceber é que eu também agora adicionei um document hash no meu metadado.

**[01:46]** E na hora que eu faço isso, eu tenho o hash, inclusive, do meu chunk ID. Lembra que o meu chunk ID, quando eu mostrei para vocês, ele começa... com os caracteres iniciais do nosso hash, ou seja, estou fazendo a relação do Chunk ID com o hash do nosso documento aqui também. Então, isso aí é um ponto importantíssimo que a gente acaba trabalhando. Então, esse é o ponto principal que a gente fez a mudança. Então, quando a gente vai gerar os documentos, os Chunk IDs, a gente está gerando esse hash. E na indexação, o que acontece? Basicamente... A gente vai carregar os chunks, fazer toda a verificação, ler os metadados e etc. Algo que a gente já fazia antes.

**[02:35]** Fazer agrupamento por source file, isso aqui a gente já meio que fazia também para ser os tipos de arquivo. Mas agora aqui eu tenho alguns pontos importantes, que é o classify source. Ou seja, eu tenho meus documentos e eu tenho os documentos indexados. E aqui eu vou verificar. Baseado nessas listas, quais foram novos, ou seja, que estão agora aqui e que não estão no meu manifesto, quais que foram mudados e aqui. Então, ele está carregando esses caras aqui e esse ele vai fazer um loop, basicamente, ou seja, ele vai entrar e vai bater os documentos que existem. Se tem documento novo, ele dá um append. Se o documento que já existia, o hash estiver diferente, ele sabe que ele vai ter que fazer uma mudança. Se tiver tudo igual, basicamente ele vai estar com o monchanger e se ele tiver sumido, ele vai botar todos os arquivos que foram removidos aqui para mim.

**[03:34]** Aqui verifica a tabela se existe, conecta com o banco de dados, isso a gente já fazia antes. E aqui a gente tem o nosso manifest entry. O que esse cara faz no final das contas? Tudo que está no nosso manifesto, a gente precisa retornar. O hash do documento, o título, o tenant, o produto, a versão, o status e os IDs dos chunks que eu estou percorrendo. E esses IDs dos chunks, eu já mudei eles, basicamente, utilizando o hash do documento principal. Então, o chunk ID agora tem aquele hash do documento principal para trabalhar. E aqui, para... particionar os dados. Basicamente, não mudou nada do que a gente fez. O único ponto agora é que, na hora que a gente vai fazer a execução, eu carrego o manifesto de tudo que eu já tenho e eu tenho um rebuild.

**[04:30]** Rebuild, o que ele vai fazer? Ele vai, primeiro, verificar se a tabela não existe ou se ele não tem nenhuma fonte de indexação. Se não tiver a fonte de indexação, vai ser o quê? Em branco. E aí, a gente vai rodar esse classify sources, onde a gente consegue mostrar o resultado e, então, simplesmente fazer o processo de reindexação. Eu tenho um --force como argumento, caso eu queira forçar a reindexação de todos, tá? Mas, de forma geral, o que ele está fazendo é pegar cada documento e gerar a indexação, colocando, inclusive, no manifesto que a gente precisa, né? Uma vez que ele tem toda essa indexação, joga no embedding, conecta no banco de dados e salva.

**[05:15]** E aqui no final, eu tenho um save manifest de todos os documentos que eles passaram por esse processo aqui. Então, é uma lógica simples, obviamente ela está de uma forma bem if-else, de uma forma que eu fiz de uma forma para ficar didático, aqui passo a passo, mas a ideia simplesmente é, se o negócio deletou, ele vai sair. Então, no final das contas, a mensagem importante desse código é salvar os dados, bater com o manifesto, salvar os dados do manifesto atualizado e depois fazer um report pequeno aqui para a gente. Então, essa que é a ideia, ou seja, o nosso processo de indexação agora mudou. Ele bate um manifesto, verifica mudanças, se tiver mudança, ele faz as atualizações e depois salva novamente o manifesto com as mudanças, caso necessário. Fechou?

**[06:06]** Então, essa que é a ideia de como que a gente trabalha com esse processo de indexação para que a gente consiga manter um pipeline ativo para que a gente não fique se preocupando em duplicação de dados, manter dados desatualizados e coisas desse tipo aí.

---

← [Manifest, hash e reindexação idempotente](../m06-rag/fc11-m06-a30-manifest-hash-e-reindexacao-idempotente.md) · [Expondo o Knowledge Chat como API](../m06-rag/fc11-m06-a32-expondo-o-knowledge-chat-como-api.md) →
