---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "RabbitMQ"
aula: 17
titulo: "Remover testes de upload da media do video no teste e2e"
duracao: "05:16"
status: transcrita
conteudo_id: 10005
video_id: "c316b26c-5c52-47a1-a66c-c32f555a4a13"
temas: []
---

# Remover testes de upload da media do video no teste e2e

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [RabbitMQ](f338-m37-rabbitmq.md)

← [Corrigir poblema com artisan](../m37-rabbitmq/f338-m37-a16-corrigir-poblema-com-artisan.md) · [Corrigir a conexão com o rabbitmq em cli](../m37-rabbitmq/f338-m37-a18-corrigir-a-conexao-com-o-rabbitmq-em-cli.md) →

## Transcrição

**[00:00]** Mais uma vez eu volto do futuro para corrigir algo que faz bastante sentido corrigir neste módulo aqui. A gente ainda vai ter um módulo de correções e melhorias onde vamos aumentar a cobertura de testes do nosso projeto, aplicar mais alguns patterns, mas por enquanto, esse teste aqui, essa correção específica, eu acho que vale a pena fazer diretamente neste módulo. Então aqui eu estou com o meu Docker aberto, simplesmente para mostrar que eu tenho os contêineres do microencoder aqui rodando. Não se preocupe com estes outros, como eu disse, eu voltei do futuro para resolver isto aqui. E o que acontece? Como eu estou com este cara aqui rodando, se eu venho aqui agora e rodo os nossos testes, vou dar um CTRL ALT L, que são os comandos que eu coloquei aqui, não rodou, deixou só reiniciar o VSCode, bora pausar o vídeo aqui, reiniciar o VSCode e já volto para ver o que está acontecendo. Aqui não foi com o atalho, não tem problema, o que é que eu vou fazer? Vou dar um CTRL J aqui mesmo, vou dar um PHP artisan test, foi, veja que foi os testes entre aspas, ainda tem um errinho ali, é justamente a questão do vídeo, o microencoder não respondeu, não tem problema, é o mesmo caso, que se eu vier aqui agora, e por exemplo, e vou parar estes contêineres, vou parar manualmente aqui mesmo, deixa eu clicar aqui, e vou parar estes contêineres, vai dar o erro da mesma forma, que é o que eu queria aqui no final das contas, que nem todos os serviços que estavam funcionando.

**[01:11]** Enfim, então, o que que acontece? Para resolver este caso aqui, eu poderia fazer um mock, tem algumas ferramentas, como por exemplo o próprio WireMock, que me permitiria fazer um mock deste outro microserviço de forma independente, porque os nossos testes iriam rodar de forma independente, por exemplo, quando eu jogar está para o GitHub Actions, para rodar o nosso processo de CI, ele não vai ter resposta deste outro microserviço, não tem que ter mesmo, porque ele tem que rodar os testes de forma independente, ou eu mockaria este outro microserviço, que será algo interessante também, ou eu simplesmente removo os testes, quando a gente faz o teste end-to-end, enviando os vídeos, ou seja, enviando o vídeo para o outro microserviço, então com isso a gente teria este cara aqui rodando os testes dele de forma independente, assim que tem que ser. Então eu vou seguir nesta segunda linha, onde eu vou deixar os testes rodando de forma independente, a gente já tem um teste de integração, onde eu garanto que realmente vai enviar o vídeo para o microserviço encoder e tudo mais, a gente tem ali o stub, que faz este processo de simulação, a gente já testou, já vejo que isto aqui realmente funciona na prática.

**[02:09]** Então, para resolver o problema, o que que a gente vai fazer? Eu vou, tanto no nosso, onde está dando os erros aqui, a gente pode ver, que é no nosso vídeo API test, eu vou então remover, usando o R500, por conta do SexChange, vou remover onde a gente envia os arquivos para lá, ou seja, onde eu faço o envio do vídeo, a mídia do vídeo. Então eu vou chamar aqui o nosso vídeo API test, vou usar algo aqui para não me esquecer, vou vir aqui no terminal, e vou voltar para a branch main, então git branch git checkout, não tem nada a ver com o assunto do vídeo, é porque como eu tenho outros módulos mais nos frentes, então eu estou em outro branch, volta aqui para o nosso branch main, perfeito, volta aqui de novo, pegue API action test, vai falhar os dois testes lá do vídeo, perfeito, veja que os dois falhou, foi ele, os outros estão todos ok, maravilha, então o que que a gente vai fazer?

**[03:13]** Aqui no nosso vídeo API test, onde a gente efetivamente está pegando o vídeo que a gente está fazendo, criou o vídeo ali, e está mandando para outro microserviço, ou seja, a gente não mocou o outro microserviço, então o que que eu posso fazer neste caso daqui? Basta, a gente vem para o nosso store, quando a gente está dando erro, você conferir os erros que estão no store, vamos achar aqui o nosso metastore, poderia comentar, esse cara aqui é o nome, MediaVideoFile, mas fica mais fácil ver que simplesmente comentar essa linha, onde eu não passo o vídeo, a gente já sabe se é que funciona com sucesso, o que que eu vou fazer? Comenta aqui também, beleza, e comenta aqui, eu não vou esperar não a resposta de vídeo, já que eu não mandei nenhum vídeo, mandei apenas o trailer, então o que que a gente consegue inclusive testar é o processo de upload do trailer, que está na mesma, beleza, então já vou vir no nosso API test a mesma coisa, ó, deu um ctrl alt r, rodou o comando aqui certinho, então veja que aqui já passou, antes não passava, vou ver que o nosso update rodar vai falhar, então ctrl alt r, falhou, vamos corrigir isso também, então veja que eu não vou enviar o VideoFile, perfeito, logo como não enviei ele, eu não vou esperar que ele venha aqui, perfeito, ctrl alt r de novo, e agora está passando, vou rodar todos os testes do arquivo, passou, e vou rodar todos os testes de forma geral, vamos ver se tem algum erro, acredito agora sim, realmente está independente, então veja que o nosso microserviço de encoder está até off, e com isso a gente conseguiu fazer os nossos testes, tanto end to end, tudo funcionando perfeitamente, então é isso que a gente precisava, uma correção bem importante aqui, e no caso, evitar esses problemas, como eu

**[04:56]** disse, uma alternativa, talvez você pegue como desafio, faça um mock desse outro microserviço, é uma alternativa, e com isso você consegue simular que ele está te respondendo, no geral isso aqui já está mais do que o suficiente para a gente até garantir que realmente está tudo ok, é isso aí, e bora para a nossa próxima aula, se tiver algum bug, eu volto aqui e corrijo também.

---

← [Corrigir poblema com artisan](../m37-rabbitmq/f338-m37-a16-corrigir-poblema-com-artisan.md) · [Corrigir a conexão com o rabbitmq em cli](../m37-rabbitmq/f338-m37-a18-corrigir-a-conexao-com-o-rabbitmq-em-cli.md) →
