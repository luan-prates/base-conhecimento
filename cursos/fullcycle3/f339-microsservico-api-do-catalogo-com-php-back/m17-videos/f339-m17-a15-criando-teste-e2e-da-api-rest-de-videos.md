---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Videos"
aula: 15
titulo: "Criando teste e2e da api rest de videos"
duracao: "04:12"
status: transcrita
conteudo_id: 11696
video_id: "93f45a2c-4328-4f2e-919f-7ecd4f84531d"
temas: []
---

# Criando teste e2e da api rest de videos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Videos](f339-m17-videos.md)

← [Criando teste de integração de videos](../m17-videos/f339-m17-a14-criando-teste-de-integracao-de-videos.md) · [Criando api rest de videos](../m17-videos/f339-m17-a16-criando-api-rest-de-videos.md) →

## Transcrição

**[00:00]** Então agora o nosso próximo passo é criar justamente a nossa API REST de vídeos. Ela é bem simples também, nada diferente daquilo que a gente já viu. Então por conta disso, como algo que já foi muito masterizado, especialmente no capítulo de categorias, a gente simplesmente vai refazer, copiando aqui o que já tem pronto. Quanto a importância, talvez fique um pouco incomodado ficar copiando e colando esses conceitos aqui, ou seja, reaproveitando o código. Nesse caso aqui a gente tem conceitos bem simples, mas eventualmente, por isso que a gente não pensa tanto em criar uma classe abstrata, reaproveitar esses itens, porque essas coisas podem mudar por motivos diferentes. Algo que o Uncle Bob fala e isso deixa muito bem claro nos livros dele. Então levando essa consideração, sim, é um processo que realmente precisa seguir essa pegada.

**[00:45]** Então vamos lá, vamos começar primeiramente pelo nosso teste. A gente já tem aqui o nosso diretório do teste da API, posso pegar de qualquer um aqui, vou pegar de genre, por exemplo. De genre. Aqui a gente cria o nosso categor video API test. E vamos trabalhar nesse cara aqui. Onde tiver genre, a gente vai colocar video. O que a gente espera? Aqui a estrutura vai ser bem diferente. Ele retorna aqui, no final das contas, o nosso DTO. Então o nosso Output Video DTO. Então ele vai retornar esses dados aqui pra mim.

**[01:37]** E a gente trabalha isso. Aqui a gente está validando a estrutura. Acabei colocando o createTest dessa forma. Se tivesse colocado esse createTest aqui, poderia ter colocado ele assim. Mas enfim. Aqui o formato como a gente está retornando os dados. Beleza? Então aqui eu valido essa estrutura. Se eu rodar o VM, a gente vai falhar. Porque esse cara não está pronto. Aqui no caso a gente vai tornar um single video. Então eu tenho que pegar um video que existe. Vou pegar o nosso CSV.

**[02:25]** Pego esse cara aqui. Vou pegar o de baixo que é mais fácil a gente pegar os valores dele aqui. Pode ser o de baixo ou o primeiro. Vamos pegar o primeiro que a gente não pegou ele ainda. Vou copiar o ID certinho. Passo o ID aqui. A estrutura que eu espero é essa mesma daqui. Pega essa estrutura. E aqui a gente valida os valores que ele retorna. Então eu espero que ele retorne o mesmo ID. Qual é o name que eu espero? Esse aqui é o name. O que mais que eu espero?

**[03:11]** Aí tem outras informações. Se eu quiser validar uma por uma eu posso. Posso validar algumas outras. Description. Vou pegar essa Description. Pega essa Description aqui. Beleza. Poderia validar outras coisas também. Aqui é justamente para verificar quando eu passo um ID que não existe. E retorna um status de Not Found. 404. E OK. O teste da API está pronta. Porque basicamente ela tem dois Endpoints. Um de leitura e o outro de escrita. Se eu rodar esse aqui, obviamente não vai passar. E não tem que passar mesmo. Porque não existe esse Endpoint. Não foi implementado.

**[03:59]** Então o que a gente vai fazer? Na próxima hora a gente cria a nossa API REST. Justamente vai pegar o nosso User Case que vai retornar os dados. Enfim. Então é isso aí. E bora continuar.

---

← [Criando teste de integração de videos](../m17-videos/f339-m17-a14-criando-teste-de-integracao-de-videos.md) · [Criando api rest de videos](../m17-videos/f339-m17-a16-criando-api-rest-de-videos.md) →
