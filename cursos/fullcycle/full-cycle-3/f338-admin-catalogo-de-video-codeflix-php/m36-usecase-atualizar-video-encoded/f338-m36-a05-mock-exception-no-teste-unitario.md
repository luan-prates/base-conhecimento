---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Usecase atualizar video encoded"
aula: 5
titulo: "Mock exception no teste unitário"
duracao: "04:18"
status: transcrita
conteudo_id: 9446
video_id: "ae615630-af5c-46c7-a1ea-5fd6162ca35e"
temas: []
---

# Mock exception no teste unitário

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Usecase atualizar video encoded](f338-m36-usecase-atualizar-video-encoded.md)

← [Mais spies no teste unitário](../m36-usecase-atualizar-video-encoded/f338-m36-a04-mais-spies-no-teste-unitario.md) · [Teste de integração atualização da media do vídeo no banco](../m36-usecase-atualizar-video-encoded/f338-m36-a06-teste-de-integracao-atualizacao-da-media-do-video.md) →

## Transcrição

**[00:00]** O que é o próximo teste que eu posso fazer aqui agora? Nos outros eu acabei que eu não testei isso, mas é um teste interessante, que por exemplo, se o meu repositório ele retorna lá um erro, o meu use case está travando isso, pode acontecer. Por que? Se eu vier aqui no meu use case hoje, deixa eu jogar aqui, abrir aqui o meu use case, que é o que a gente está testando agora, e alguém vem aqui e mete um try catch, pode ser aqui, a gente quer jogar exception, então vem aqui e mete um try catch aqui, e veja que eu trabalhei aqui e não estourei exception, então isso daqui já quebra a nossa lógica, por que eu tenho que deixar esse erro subir, então se por exemplo um desenvolvedor que está trabalhando na nossa equipe vai lá e faz isso daqui, vai quebrar o nosso projeto, vamos ver se eu abri o arquivo errado, abri o arquivo em cache, abri o arquivo em cache, assim.

**[00:58]** Então, isso daqui vai passar, vamos ver aqui, veja que está passando, mesmo que, eu vou duplicar aqui só para fazer o nosso mock e retornar um exception, teste, deixa eu chamar esse método aqui que é um show, fazendo show, show, exception, enfim, show, repass, exception, test, exception, aqui continua da mesma forma, só que aqui no nosso retorno, eu vou fazer um retorno em throw, show, throw, no throw, vou registrar um new not found exception, pode ser qualquer exception, só que eu vou pegar a mesma exception que o repositório estoura, not found exception, então nesse caso vai chamar o nosso find by id de uma vez, beleza, o nosso update media tem que ser chamado 0 vezes, por que não faz sentido tentar atualizar a media, e ele estoura um exception, eu vou entrar no mesmo, beleza, então veja que agora, estou verificando ainda se continuam passando as formas certinhas, mas ele vai estourar um exception, o tipo not found exception, que é a exception que ele realmente estoura, então, se eu rodar isso aqui, ele já vai falhar, deixa eu ver aqui, por que falhou, define a variable entity, mas por que falhou, por que a gente enfiou um parquet aqui, então veja que eu não deixei a exceção subir,

**[02:40]** mesmo que eu faça aqui tudo, jogando o try catch, que acabou fazendo ali, está errado, agora no teste unitário ele vai garantir que isso não pode acontecer, então veja, está errado aquilo, ele não bateu com o nosso teste, por que ele não estourou um exception, por que aqui eu posso falar que estou esperando exception, qual exception a gente espera, essa daqui que a gente estourou, eu poderia até testar a mensagem também, para ver se está se tornando uma mensagem certinha, que seria essa aqui, not found video, posso remover essa exceção daqui, beleza, então veja que a gente está esperando que ele estoura exception da mesma forma, no caso não vai estourar, por que a gente jogou dando um try e não deixou subir o erro, só roda isso aqui, veja que falhou, então se agora ele só vai voltar a funcionar se eu deixar estourar exception, só que dessa forma aqui não faz sentido dar um try, então eu removo isso daqui, então veja, a gente definiu o comportamento para o nosso use case, de forma que se eu coloco um try cat sem motivo qualquer aqui, ele não vai aceitar, vou fazer isso daqui, vamos ver, e passou, só dar todos os testes desse arquivo, import f aqui, e voilá!

---

← [Mais spies no teste unitário](../m36-usecase-atualizar-video-encoded/f338-m36-a04-mais-spies-no-teste-unitario.md) · [Teste de integração atualização da media do vídeo no banco](../m36-usecase-atualizar-video-encoded/f338-m36-a06-teste-de-integracao-atualizacao-da-media-do-video.md) →
