---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "RAG"
aula: 30
titulo: "Manifest, hash e reindexação idempotente"
duracao: "09:30"
status: transcrita
conteudo_id: 18450
video_id: "92da898f-8218-4e35-8178-71713724fd5b"
temas: []
---

# Manifest, hash e reindexação idempotente

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [RAG](fc11-m06-rag.md)

← [Documentos mudam - consistência e reindexação](../m06-rag/fc11-m06-a29-documentos-mudam-consistencia-e-reindexacao.md) · [Entendendo código de indexação](../m06-rag/fc11-m06-a31-entendendo-codigo-de-indexacao.md) →

## Transcrição

**[00:01]** Bom, pessoal, no vídeo anterior a gente falou sobre a importância que a gente tem de conseguir saber se os documentos base que a gente tem, se eles realmente são fiéis. Lembrando que esse banco de dados não é a fonte da verdade. A fonte da verdade é o documento no qual ele se baseou. Então, o que acontece aqui? Primeiro, eu vou mostrar o comportamento e depois a gente vai para o código, mais ou menos como a gente tem feito nas últimas aulas aqui. Então, a primeira coisa é o seguinte, eu vou rodar aqui no Python, eu vou rodar python -m, opa, vamos lá, python -m app.index. Esse cara, ele indexa os documentos, tá? Se você olhar agora aqui, eu tenho sources aqui nos oito chunks, está se conectando com Postgres, nada foi mudado, mas olha só, ele tem aqui um data.

**[00:59]** indexmanifest.json. Então, se eu olhar agora aqui, eu estou gerando um novo arquivo, que é esse cara, indexmanifest.json. Esse arquivo aqui, é um arquivo que ele faz o que no final das contas? Ele tem os chunks IDs de cada documento. Então, se você olhar aqui, eu sei que o billing police, ele tem esse hash desse documento, o título, o tenant, a versão, e os IDs desses caras aqui dentro. Eu tenho a política comercial, eu tenho o hash, política comercial, e tenho os IDs desse cara aqui também. E assim por diante. Ou seja, basicamente, esse hash aqui é o que torna esse documento único.

**[01:50]** Os chunks IDs, basicamente, a gente está utilizando, inclusive, o começo. desses hashes também, aqui também, tá? Então, a gente tem todos esses caras aqui indexados. Obviamente, pessoal, eu estou jogando isso num arquivo JSON, provavelmente esse manifesto estaria num banco de dados, tá? No dia a dia, no mundo real, tá? Então, o que que acontece aqui? Eu tenho, e eu chamei esse cara de pipeline -reg -v1, tá? Então, é basicamente esse cara que eu tenho aqui disponível pra mim, que eu dei um nome aqui do meu pipeline. Agora, o que isso me ajuda no final das contas? Eu mandei indexar esses documentos. Então, ele gerou esses documentos aqui. Ou seja, ele achou oito documentos e não teve nenhuma mudança. Ou seja, teve oito não mudanças nos nossos arquivos. É basicamente isso que aconteceu.

**[02:46]** Agora, o que eu vou fazer aqui para a gente entender um pouquinho mais? Seguinte, eu vou pegar... E vou adicionar uma nova linha no meu documento do ProPlan. Deixa eu aqui, ó. Vou chegar aqui no meu ProPlan, certo? Eu vou colocar ProPlan. É o plano self-service voltado e tal. E eu vou fazer aqui o seguinte. Todos os números são fictícios. Eu vou colocar uma exclamação aqui na frente para mim, tá? Ou seja, eu fiz uma alteração nesse documento, se você perceber. Agora, o que acontece no meio de toda essa história? Se eu chegar e rodar, vamos lá, aqui, Python -m app .ingest, aqui para mim, e depois eu posso dar um Python -m app .index, o que ele vai fazer? Ele vai fazer a ingestão dos documentos, certo? E a indexação.

**[03:52]** desses caras aí. Quando ele for fazer a ingestão, ele vai perceber, inclusive, se houve mudança pra, inclusive, ele fazer esses ajustes. Então, eu vou dar um enter aqui e vamos ver o que vai rolar. Olha só. Vamos nessa. Então, o que aconteceu agora aqui? Olha só. Carregando documentos da base de dados, ler os oito documentos, gerando os chunks, gerando os headers, tal, tal, coisado, 134 chunks, né? E salvou isso aqui no chunks .json .jsonl, que é o que a gente sempre fazia no processo de ingestão. Beleza? E aqui tem alguns exemplos de chunks que a gente tinha, que é o que a gente acabou fazendo ali. Maravilha? Agora, o que acontece?

**[04:41]** Uma vez que a gente leu esses chunks, ele achou oito caras, certo? Zero nova sources, ou seja, não encontrou mais nenhum novo cara que a gente adicionou. Mas ele viu que teve uma mudança dessas fontes, desses documentos. Certo? Teve algum documento removido? Não. Teve documentos que não foram alterados? Teve. Sete. Um mudou, sete foram alterados. E aqui ele fez o quê então? Ele deletou 15 chunks e adicionou, indexou novamente 15 chunks. O que significa no final das contas? Aquele documento que a gente alterou, Ele simplesmente foi removido do nosso índice porque o hash dele não bate mais com o conteúdo dele.

**[05:33]** Ou seja, quando eu coloquei o exclamação, o hash dele mudou. Se ele mudou, eu consigo perceber que houve uma diferença no conteúdo que eu tinha e que está indexado. Quando ele viu essa diferença, ele falou, opa, esse documento aqui mudou. Então, deixa eu remover isso do meu índice do banco de dados e agora eu vou reindexar nessa versão. E não só isso, eu vou atualizar também o meu manifest .json que agora consta essa nova versão que foi colocada. Agora, uma coisa que é interessante aqui também é que eu posso fazer algo do tipo. Vamos imaginar aqui, eu posso dar um... sei lá, mv, knowledge base, proplan .md, e eu vou jogar ele aqui na raiz do meu projeto.

**[06:25]** Por que eu joguei na raiz do meu projeto? Para ele não ficar dentro dessa pasta. Ou seja, esse documento não existe mais no nosso sistema. Então, o que eu vou fazer agora? Eu vou rodar o ingest e o index novamente. Vamos deixar esse cara rodar. E olha só o que acontece agora. Ele carregou os documentos, carregou os chunks, mas agora ele percebeu que um documento foi removido. Ou seja, ele viu que de todos os documentos que existiam, aquele documento foi removido. Então, o que ele fez? Deletou os 15 chunks que existiam desse documento E salvou esses dados atuais no manifest. Então, ele sempre vai bater o manifest com o que a gente está ingerindo. E o que a gente está indexando, se tiver alguma mudança, ele vai perceber e vai fazer essa alteração. Se eu quiser voltar esse cara aqui, Cadê o meu arquivo que eu joguei ele para a raiz aqui, né?

**[07:22]** Cadê? Onde que eu deixei esse arquivo nosso? Ele deve estar em algum lugar. Knowledge Base. Cadê meu Pro Plan aqui? De onde que eu mandei esse documento? Meu documento desapareceu. Cadê o meu Pro Plan? Onde é que eu dei um MV? Aonde que eu dei aqui, knowledge .mv pro plan, menos, menos, barra. Ele deve estar por aqui. Cadê meu documento? Ah, ele deve ter parado em... Ah, eu estava dentro da pasta principal, né? Óbvio. Então, eu tenho que dar um mv pro plan para dentro da nossa pasta, que é o nosso Knowledge Base. Aqui de volta.

**[08:18]** E agora eu vou rodar de novo o meu ingest e o index. E agora, olha só o que ele detectou. Que entrou um novo sorte de documento, e foram 16, 15 caras indexados aqui dentro, e foi atualizado aqui o nosso index manifest.json. Então, se você olhar agora, basicamente o que a gente tem é esse indexador garantindo que... a gente tem os documentos tudo em ordem. Se eu rodar de novo esse cara, é demotente, ou seja, ele vai bater, nada mudou, os hashes estão todos iguais, então ele acaba não fazendo nada, tá? Então, é basicamente essa que é a ideia. E, obviamente, pessoal, em larga escala, normalmente esses processos começam através de...

**[09:08]** Chrome Jobs, eventos, dados que estão vindo de uma plataforma de streaming, sei lá, um Apache Kafka, um RabbitMQ. Então, tem diversas formas de como essas coisas acontecem. O fato é que existe um manifesto que você consegue fazer essa verificação para garantir que tudo está funcionando de acordo. Beleza?

---

← [Documentos mudam - consistência e reindexação](../m06-rag/fc11-m06-a29-documentos-mudam-consistencia-e-reindexacao.md) · [Entendendo código de indexação](../m06-rag/fc11-m06-a31-entendendo-codigo-de-indexacao.md) →
