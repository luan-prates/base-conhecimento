---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Infra"
aula: 11
titulo: "Unit test no repositório de categories findall"
duracao: "06:53"
status: transcrita
conteudo_id: 11152
video_id: "d9161301-1068-40fa-9558-a10d3813f485"
temas: []
---

# Unit test no repositório de categories findall

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Infra](f339-m09-infra.md)

← [Inversão de dependências no repositório de categoria](../m09-infra/f339-m09-a10-inversao-de-dependencias-no-repositorio-de.md) · [Spies no repositório de categoria](../m09-infra/f339-m09-a12-spies-no-repositorio-de-categoria.md) →

## Transcrição

**[00:00]** Então agora continua o nosso teste, vai ficar mais fácil pra gente testar o comportamento desse carinha daqui. Beleza, o nosso foco agora é testar o nosso MapFinder, vamos testa-lo aqui. Então aqui, no construtor desse cara, ele espera, olha aqui ó, uma interface. Então tá fácil, agora a gente pode simplesmente mocar, então moque, que aí eu vou mocar o Elasticsearch, então chamar moque Elastic, tanto faz, ou moque Client, então a gente pega o moque, lembrando que tem alguns pacotes pra fazer isso, que é bem fácil, então crio um moque, e aqui a gente simplesmente pega um std class e implementa a interface Elastic, Client, interface, qual que ele espera, aí eu pego esse nosso moque e passo pra cá.

**[00:56]** Beleza, aqui vai dar um erro falando que tem um objeto std class, agora dá certo, beleza, e agora a gente implementa os métodos que precisa ter esse nosso moque, inclusive pra trabalhar com space e tudo mais, então faço o moque Elastic, aqui a gente tem o nosso show, o save, qual método tem que ter lá, o search, beleza, então a gente tem o nosso search, depois a gente vai ver a questão de space e tudo mais, então a gente já implementou o método search, e o que tem de comportamento aqui ó, ele a gente deveria ficar se chamando método search, qual que ele tá fazendo, e vamos debulgando aqui só pra gente ter um passo a passo.

**[01:41]** Então, vamos chamar o nosso método client all, aqui por enquanto eu vou passar simplesmente um valor vazio no string, pra não filtrar nada, depois eu posso verificar se realmente tá passando esse valor aqui no search, e vou chamar isso aqui de response, e por hora eu vou simplesmente dar um db aqui, db response, vou rodar o nosso teste aqui ó, rodei todos os testes, tem que rodar apenas esse daqui, ó tem um erro aqui, e agora tem um erro que é bem interessante, e é legal acontecer esse erro, porque eu quebrei a cabeça quando isso aconteceu comigo e realmente é algo assim intrigante, veja que ele não consegue encontrar essa class target config, e o que acontece, esse cara aqui ó, veja que a gente tá passando aqui no construtor, o helper config, por algum motivo ele não consegue encontrar mesmo, se eu olhar aqui na estrutura do nosso próprio, a configuração do test, ele tá fazendo o carregamento, o load da aplicação, se eu olhar aqui dentro de testes, a gente tem aqui ó, o create application, ele faz o carregamento, mas por algum motivo ele não consegue conhecer esse helper config, a gente passou no construtor, enfim, se eu vir aqui ó, nesse arquivo, e pega essa configuração, e cola aqui direto, faço assim, isso funciona, vou só rodar aqui de novo, se tiver erro é outro erro, mas não mais aquele, então veja agora tá dando outro erro, tá dando outro erro aqui por conta do response, mas aquele erro de config sumiu, é meio bizarro, mas realmente sumiu, então o que a gente

**[03:26]** pode fazer aqui pra contornar isso, é, pra não ter que ficar passando isso em todos os nossos providers, eu posso deixar aqui também, se você quiser, o helper env, ele consegue conhecer, então a gente poderia criar essa entrada lá no arquivo .env e puxar de lá, seria uma alternativa, mas enfim, vou deixar aqui dessa forma, tô tranquilo também, então assim funciona, beleza, deixo assim, e vamos continuar, agora vamos ver o motivo do erro, agora o erro aqui é por conta do response, porque não retornou esse cara aqui, e no nosso class a gente não implementou, pra caso não retorne isso, eu tô considerando que sempre vai retornar isso, ou seja, nosso hits, hits, hits, então aqui ó, a gente tem que implementar esse, nesse mocker, deixa eu ver, não me engano que é nreturn, e aqui a gente passa que aqui tem retornado, então ele vai retornar um array, dentro desse array a gente tem um hits, hits, e dentro do hits, ele tem um outro array, que tem um hits, retorna um array com os itens, vamos ver agora o que foi de erro, nreturn não existe, como é que é mesmo, eu sempre esqueço, vamos ter que abrir a documentação, deixa eu pegar algum outro teste que a gente fez, aqui é o domain, a gente colocou um outro mock, application,

**[05:08]** load, save, and return, tá certo, ah tá, esse return aqui, esse método search que retorna, agora sim, beleza, vamos ver agora, é agora sim, já não tem erro mais, só que não tem nossa versão, mas tá retornando um array vazio, porque é o final que a gente retornou aqui, beleza, já deu certo, já tem nossa dinâmica correta, então aqui ó, eu posso verificar o que esse cara tá retornando, então o que ele tá retornando pra gente no final das contas, ele retorna um array com as nossas entidades, então eu vou pegar esse response, vou verificar se ele tá retornando um array pra mim, não um string, não outro tipo de dado, embora lá a própria implementação do método em si garante que ele retorna um array, mas eu posso forçar isso aqui, eu passo no expect, isso, isso vai subir o array, então sempre espere que ele retorne um array, tendo dados ou não, tem que ser um array, então aqui eu vou dar um alt J e vai lá, passou, maravilha, já tá encaminhado aqui, esse aqui tá passando esse teste, agora a gente precisa testar outros cenários com várias possibilidades, por exemplo, quando eu tiver dados, e aí, o que é pra fazer, é pra retornar 1, é pra retornar, se eu por exemplo, tenho 5 registros, no meu mock aqui, vou retornar 5 registros, e aí, ele tá retornando esses 5 registros, ele tá retornando apenas 1, então a gente tem que testar isso, através desse teste daqui, então

**[06:48]** é exatamente isso que a gente vai ver na nossa próxima aula, então é isso aí e até lá.

---

← [Inversão de dependências no repositório de categoria](../m09-infra/f339-m09-a10-inversao-de-dependencias-no-repositorio-de.md) · [Spies no repositório de categoria](../m09-infra/f339-m09-a12-spies-no-repositorio-de-categoria.md) →
