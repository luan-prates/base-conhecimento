---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Videos"
aula: 11
titulo: "Criando e testando o caso de uso de recuperar videos"
duracao: "03:19"
status: transcrita
conteudo_id: 11692
video_id: "c77dd0af-de83-4123-8724-9643d99693d4"
temas: []
---

# Criando e testando o caso de uso de recuperar videos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Videos](f339-m17-videos.md)

← [Criando e testando o caso de uso de recuperar o video](../m17-videos/f339-m17-a10-criando-e-testando-o-caso-de-uso-de-recuperar-o.md) · [Criando o teste unit do repositório de video](../m17-videos/f339-m17-a12-criando-o-teste-unit-do-repositorio-de-video.md) →

## Transcrição

**[00:00]** então agora a gente vai fazer o nosso use case de encontrar vários vídeos retornar vários vídeos então primeira coisa a gente tem que fazer aqui é a gente já tem esse arquivo agora trabalhar nele já tem todos os nossos fios certinhos, onde tiver categorias, vou dar um ctrl H aqui colocar vídeos, onde tiver categoria, coloca vídeo beleza aqui no vídeo a gente tem que criar o objeto de vídeo certinho, a gente já tem isso lá no nosso vídeo, Unity test, a gente cria aqui o objeto de vídeo, vou copiar aqui que fica mais fácil para a gente beleza vamos ver aqui, vamos ver este declare, estou utilizando ele mesmo é só para verificar que ele vai responder, é basicamente isso, vou verificar se os itens estão retornando no array, a gente está fazendo um array mapping para verificar se cada item seja cada item, ele retorna no loop, ele não inter-able, é um objeto desse cara aqui, isso é importante, verificando o total ele é um inteiro e a quantidade é 1, então o teste teoricamente está pronto, o teste é relativamente simples, agora a gente tem que criar o nosso use case findVideosUseCase, eu vou copiar esse use case

**[01:43]** search, a gente tem que ir dentro de, até agora, aplication, use case, vamos copiar esse cara aqui a gente vem dentro de vídeos, aplication, use case, eu colo aqui eu nomeio, primeiramente o arquivo e agora eu venho aqui e faço uma surpresa, onde tiver categoria, eu coloco o vídeo onde tiver categorias, eu coloco vídeos vamos ver se está tudo certo, bem simples esse use case aqui, na realidade também bem simples, vamos rodar aqui vamos rodar todos os testes passou tudo com sucesso, para fazer mais um teste aqui, para ver se está tudo ok eu vou vir aqui no meu terminal, eu vou dar um pkp, test sum, test, override vamos ver como está a nossa cobertura de testes também veja que está 100%, realmente está 100% porque a gente fez um teste profundo dentro de cada item aqui pelos objetos dentro dos repositórios, enfim, tudo o que a gente quer fazer com tudo que tinha aqui, a gente fez um teste bem profundo e garantiu que realmente tem uma cobertura de teste realmente funcional, isso aí e bora continuar

---

← [Criando e testando o caso de uso de recuperar o video](../m17-videos/f339-m17-a10-criando-e-testando-o-caso-de-uso-de-recuperar-o.md) · [Criando o teste unit do repositório de video](../m17-videos/f339-m17-a12-criando-o-teste-unit-do-repositorio-de-video.md) →
