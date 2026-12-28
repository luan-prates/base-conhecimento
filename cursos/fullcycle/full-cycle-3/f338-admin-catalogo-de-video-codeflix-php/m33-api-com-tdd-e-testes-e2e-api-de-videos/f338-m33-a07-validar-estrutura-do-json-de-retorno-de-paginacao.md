---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API com TDD e testes e2e api de videos"
aula: 7
titulo: "Validar estrutura do json de retorno de paginação"
duracao: "04:16"
status: transcrita
conteudo_id: 9150
video_id: "3dfba814-a92f-414b-b96c-1b29b048f100"
temas: []
---

# Validar estrutura do json de retorno de paginação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API com TDD e testes e2e api de videos](f338-m33-api-com-tdd-e-testes-e2e-api-de-videos.md)

← [Laravel eager loading no repositório de vídeos](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a06-laravel-eager-loading-no-repositorio-de-videos.md) · [Validar response api meta](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a08-validar-response-api-meta.md) →

## Transcrição

**[00:00]** Agora o que é que a gente vai fazer que é algo muito importante, é justamente validar a estrutura desse retorno, ou seja, o que que o nosso API retorna, retorna nudeira, retorna numera, retorna vadeira, reta, como você quiser pronunciar, pronunciatando faz, no final das contas equivale ao que a gente realmente está testando. Então nesse teste aqui, o que a gente vai fazer, vamos mudar essa dinâmica de teste para a gente ter várias dinâmicas diferentes, vou usar a notation, vou colocar um teste, eu posso tirar esse prefixo teste e deixar com um índice, a gente trabalha com uma dinâmica diferente, vou copiar esse notation aqui também, eu posso tirar o prefixo um teste, fica até mais fácil.

**[00:45]** Eu poderia até falar que eu estou testando um índice, eu vou testar um índice sem índice, para deixar mais dinâmica. FALTF, e a gente funciona perfeito. Então, para a gente fazer o teste que eu estou falando agora, a gente testar a estrutura, verificar se está trajando os dados exatamente como eu quero, exatamente o que eu preciso, a gente vai usar o response dump, só para a gente ver o que que tem aqui, FALTF e o nosso dump, dump bonitinho, beleza, vamos ver se retorna nudeira, dentro do nudeira tem um array com 15 itens, além dos 15 itens tem a estrutura, a gente tem que validar também essa estrutura aqui, isso que é importante, e eu quero validar também o mera, se eu fizer aqui um response, ele pega esse dado, vamos usar o response, vou tirar o dump, response, ele então, eu vou pegar o que está em mera, aqui, e veja que tem esses dados aqui, então tem que validar isso também, então, eu quero verificar se está me retornando isso, se está retornando total, friend page, last page, etc, então quero que me retorne isso, para conseguir validar que está retornando essa estrutura, eu vou fazer aqui um response, assert, JSON, estrutura, e aqui a gente passa um array com a estrutura que eu quero que ele me retorne, então vai ter um data, dentro do data tem um array, eu poderia simplesmente falar que é um array de data, mas é que eu consigo validar inclusive a estrutura todo desse array, que eu vou ocupar isso me ajudando, veja que eu consigo passar várias camadas,

**[02:27]** então nesse array aqui, vou falar que é um asterisco, vou indicar que é um array, que tanto faz, pode ter N itens aqui, e cada item desse array, daquele debug que a gente fez, eu consigo puxar aqui para cima, não tem problema, eu quero verificar se está retornando, id, e mais, vou ver se eu consigo completar aqui, o título, description, então aqui eu vou falar tudo o que eu quero, year, long, e o formato também, opnet, rating, duration, freighted, então isso está ótimo, então estou validando essas estruturas, se não retorna essas estruturas, já vai dar um exception para mim, item do exception mesmo, vou dar um ctrl alt f, continua passando perfeito, então numera aqui também, no mesmo nível do data, tem que ter um meta, baixa as vezes mais o trabalho do que a ajuda, tem que ter um meta, com essas informações, então total, rangePay, lastPay, firstPay, perPay, to, and from, eu não estou utilizando aquele assert.designizar destrutura, porque ele é mais sensível, se tiver uma ordem diferente, ele já cheia aqui comigo, para mim tanto faz essa ordem, o importante é retornar isso, então por exemplo, não retornou o rating aqui em cima, tanto faz para mim, o importante é que retorne ele, que contenha ele, alt f, continua passando dessa forma, porém agora a gente testou também a estrutura, posso remover o nosso dump, vou testar de novo, alt f, e está passando perfeito.

---

← [Laravel eager loading no repositório de vídeos](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a06-laravel-eager-loading-no-repositorio-de-videos.md) · [Validar response api meta](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a08-validar-response-api-meta.md) →
