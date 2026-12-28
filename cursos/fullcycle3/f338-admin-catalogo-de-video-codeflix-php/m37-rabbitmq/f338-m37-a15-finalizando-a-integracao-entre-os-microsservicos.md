---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "RabbitMQ"
aula: 15
titulo: "Finalizando a integração entre os microsservicos"
duracao: "08:35"
status: transcrita
conteudo_id: 9367
video_id: "dbe69cc4-30de-429e-b674-1f91927bd190"
temas: []
---

# Finalizando a integração entre os microsservicos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [RabbitMQ](f338-m37-rabbitmq.md)

← [Detalhes nos nomes das filas e testar encoder](../m37-rabbitmq/f338-m37-a14-detalhes-nos-nomes-das-filas-e-testar-encoder.md) · [Corrigir poblema com artisan](../m37-rabbitmq/f338-m37-a16-corrigir-poblema-com-artisan.md) →

## Transcrição

**[00:00]** Finalmente, agora acho que a gente vai encerrar os fluxos, ou seja, ele fez o upload do vídeo local, mandando para a nuvem, lá para a Google Cloud Storage, mandou esse vídeo para o nosso microencoder, o microencoder processou ele, subiu para a nuvem e mandou para a gente voltar. Agora, para finalizar, para fechar a tampa aqui, obviamente pode ter uma melhoria, correção, enfim, sempre tem, normal, mas o que a gente vai fazer aqui para encerrar pelo menos o fluxo é pegar esse valor agora e salvar no banco. Então, nós já temos aqui o nosso Buddy, a gente viu que lá na documentação ele fala que ele retornou um error, caso tenha algum error, então pode ser aqui um i, nosso Buddy, Buddy, error, ele retorna com um e maiúsculo, com esse cara que pode não existir, então vou usar um i7, podia utilizar um no save também, dá certo, um i7, vamos ver se existe isso, e error for diferente de vazio, que é o valor de full, o que a gente vai fazer?

**[01:06]** Vamos pegar esse valor, deixa eu só dar um print aqui novamente, vai dump, agora eu vou pegar aqui o nosso Buddy, ele retorna um vídeo, e aqui a gente vai ter todas as informações, é vídeo mesmo, não me engano, se não for a gente já pega o erro aqui agora, só para debulgar aqui, vamos ver se está chegando aqui o nosso if, nosso tratamento de erro, eu vou pausar aqui de novo, subo novamente esse cara, vou upar um novo vídeo, agora que a gente não chegou aqui, vou dar um debug nesse nosso Buddy de novo, aliás, deixa eu consultar a documentação, o que é que ele retorna para a gente?

**[02:11]** No caso de sucesso, o erro aqui é vazio, só que tem um erro maiúsculo e um erro minúsculo, olha já tem uma variação, vamos fazer o seguinte, vamos guardar esse Buddy de novo, e vamos ver, de novo, temos aqui o nosso Buddy, e no Buddy nós temos o erro, como ele converta para esse declaz ali, que a gente fez o JSON decode, vamos fazer aqui um Buddy erro, subi de novo, volta a vazio, beleza, minha lógica aqui está errada, deixa eu ver aqui, 7 erro, beleza, então se existe erro, e erro for diferente de vazio, debugando, o erro não está diferente de vazio, deixa eu ver qual é o valor de erro, tá, erro é igual a vazio,

**[03:57]** e erro for igual a vazio, aí sim, agora sim, agora sim, agora a gente tem o nosso encoded folder, o resource id e o file path, então o que eu preciso aqui é desse encoded video folder, se você conferir aqui na nuvem, se a gente conferir aqui, o encoded video folder, é esse urlzinho aqui, é esse urlzinho aqui, nosso encoded video folder, beleza, a gente tem nosso encoded video folder, é isso que eu preciso, e depois volta, ponto, eu tenho que concatenar com a extensão do arquivo, qual que é a extensão do arquivo lá que ele cria, aqui na documentação, stringer, barra, linha, ponto, mpd, beleza, então esse aqui é o que ele retorna, é o path, onde ele armazenou esse cara aqui lá no google, então é isso aqui que eu preciso, vamos armazenar essa navegada, chamá-la

**[05:38]** de encoded path, e eu vou criar aqui o nosso video id, onde está o nosso video id, também está aqui no nosso body, video, e resource id, que é o mesmo id que a gente mandou para lá, que é o id do nosso video aqui, então a gente já tem as duas informações que eu preciso passar para o nosso gto, então vamos criar aqui o nosso use case, e já está quase lá, deixa eu continuar com o vardamp aqui só para a gente, não quero usar o vardamp, mas você pode deixar o vardamp aí caso queira, então use case, exec, easy use case, então a gente passa o id, sendo este video id, e eu passo o encoded path, este encoded path aqui, então a gente já chamou o use case, o use case já foi testado, está validado, está tudo ok, acredito eu que sim, agora é simplesmente testar isso aqui, deixa eu abrir aqui o meu fonte de dados, vou vir aqui na tabela de mídias, vou ordenar aqui, por

**[07:24]** reply, task, vou pegar os últimos, beleza, a gente vai conseguir ver aqui que se mudou o status, que precisa mudar o status, e inseriu o encoded path, então vamos testar isso aqui tudo agora, como eu mudei alguma coisa aqui, deixa eu matar o microservices.go, subir de novo, matar o nosso serviço aqui, agora está mais silencioso, não tem nenhum debug lá, outro tipo, vem aqui no postman, manda enviar, fonte de dados, olha só, deu certinho, inclusive processou aquilo que a gente já tinha, mudou o status desse para o completado, que é o status que a gente está lá no enum, o encoded path, então com isso a gente conseguiu fazer todo aquele fluxo, não foi um bom trabalhinho, porque são processos bem delicados, mas felizmente a gente conseguiu, grande vitória, estou bastante feliz, é isso aí, e bora para as nossas próximas aulas, até lá.

---

← [Detalhes nos nomes das filas e testar encoder](../m37-rabbitmq/f338-m37-a14-detalhes-nos-nomes-das-filas-e-testar-encoder.md) · [Corrigir poblema com artisan](../m37-rabbitmq/f338-m37-a16-corrigir-poblema-com-artisan.md) →
