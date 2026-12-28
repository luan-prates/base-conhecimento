---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 55
titulo: "Refactoring criando o VideoModelOutput"
duracao: "04:43"
status: transcrita
conteudo_id: 10085
video_id: "be296d09-5bc5-4793-97dd-c987a69f98ba"
temas: []
---

# Refactoring criando o VideoModelOutput

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Implementando o caminho feliz no use case GetVideo](../m16-videos-use-cases/f336-m16-a54-implementando-o-caminho-feliz-no-use-case-getvideo.md) · [Testando o NotFound no GetVideo](../m16-videos-use-cases/f336-m16-a56-testando-o-notfound-no-getvideo.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E bom, na verdade, ali na... aquele teste que eu falei que a gente ia revisar nessa aula, foi apenas um pequeno erro aqui que eu dei um teste naquela nossa aula que a gente resolveu, né, o... o upload dos stories, né, em vez da commit eu dei este teste, depois que eu fui ver. Agora eu, né, tirei o teste e comitei certinho. Então tá tudo passando sim aqui no Create Video, ok? Tudo passando bonitinho, tanto no Create Video quanto no nosso Get Video aqui. Get Video, deixa eu ver aqui, e tá tudo passando também. Beleza? Bom, perfeito então, tudo passando em todos os testes aqui. Agora a gente vai fazer um pequeno refactoring, só porque a gente tá com dois carinhas muito parecidas ali, né.

**[00:46]** A gente vê aqui no nosso Application, Use Cases, Video, tanto o nosso Get Video, né, a gente tem um Get Video Output aqui, quanto o nosso Create Video, a gente tem um Create Video Output, né. E aqui no Common a gente pode criar um Common igual a gente tem nos outros aqui, se a gente vier e ver, Category Model Output, né, então a gente pode criar o nosso Video Model Output, e este cara ser o que a gente vai usar, apenas um, né. Então eu vou acabar criando aqui um novo, né, só pra não ter aquele problema que aconteceu da outra vez. Vai ser o Video Model Output, ok, Video Model Output. Deixa eu mover todos esses carinhas aqui.

**[01:33]** Esse carinha aqui vai ser Public. Public Class Video Model Output, ok. E aí aqui eu posso pegar o nosso, um exemplo aqui, o nosso Create Video Output. Vou pegar exatamente esse cara. É um Record tudo aqui, vamos lá. Esse cara também pode ser um Record. Record. Vou só colocar aqui, aí eu removo aqui. Beleza, Video Model Output, Video Model Output. E aqui também a gente tem Video, é, acho que a gente vai precisar também desse Video sim.

**[02:22]** Criando o Main Entity. E aí eu vou fazer igual a gente fez aqui. Main Entities. Fazer o Alias, né. E boa, já achou? Perfeito. Esse cara aqui tá, tá belezinha. E o que eu farei agora, vai ser excluir aqueles dois caras e vamos ver o que vai acontecer. Vai quebrar bastante coisa. Tanto o Get Video Output, quanto o Create Video Output, a gente pode excluir esses caras. E agora vamos começar por aqui, né. Vamos começar pelo nosso Create Video. O nosso Create Video aqui. Tá falando que retorna. Ah, na verdade vamos começar pela interface dele, né. Vamos por Parts. Vamos começar aqui no Input. Aí no Input, já tá errado aqui, a gente altera. Ele já até sabe pra qual tem que alterar.

**[03:08]** Belezinha. Na sequência, o próximo carinha que a gente vai ter que alterar é esse cara aqui. A gente pode vir aqui e alterar esse cara. Pro Video Model Output. Então, o nosso Create Video também a gente vai precisar mudar aqui. E também mudar aqui, né. Provavelmente ele vai tá fazendo... Ah, já até alterou o Create Video... Ah não, menti, né. Video Model Output from Video, beleza. Agora vamos atacar o nosso Get Video aqui. O Get Video Input a gente vai ter que alterar, né. Esse cara, aí vamos lá na interface. A interface também tá falando que o retorno é Get Video. Aí a gente muda pra esse Model Output. E aqui também, a gente muda esse cara.

**[03:54]** E muda esse cara. Bom, em tese, agora tá tudo ok. Vou primeiro dar um build, só pra ver se o build aqui já tá ok. Não quebra nada. Belezinha, né. Buildou ali o que tinha que buildar. E vamos rodar os testes. Vamos rodar primeiro os testes do Get. Vamos lá. O Get continua tudo passando. Vamos rodar esse cara aqui. Também continua tudo passando. Bom, então era isso. Nessa aula aqui era mais fazer esse Refactor mesmo, pra gente criar o nosso Column aqui, né. Que é um cara que vai ser comum aí pros nossos retornos. Sem precisar ficar criando ele em cada Use Case, beleza. Muito obrigado por estar comigo mais uma aula. E até a próxima. Ardação, valeu.

---

← [Implementando o caminho feliz no use case GetVideo](../m16-videos-use-cases/f336-m16-a54-implementando-o-caminho-feliz-no-use-case-getvideo.md) · [Testando o NotFound no GetVideo](../m16-videos-use-cases/f336-m16-a56-testando-o-notfound-no-getvideo.md) →
