---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Manipulando evento"
aula: 11
titulo: "Removendo handlers"
duracao: "05:36"
status: transcrita
conteudo_id: 10349
video_id: "021a8c55-649f-498b-add4-9d4faa051c83"
temas: []
---

# Removendo handlers

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Manipulando evento](f325-m03-manipulando-evento.md)

← [Revisitando slices](../m03-manipulando-evento/f325-m03-a10-revisitando-slices.md) · [Adicionando go routine no event dispatcher](../m03-manipulando-evento/f325-m03-a12-adicionando-go-routine-no-event-dispatcher.md) →

## Transcrição

**[00:00]** Bom pessoal, agora a gente tem que implementar o nosso Event Dispatcher para a gente remover um item. Vamos criar o teste desse nosso camarada aqui primeiro, porque daí fica mais fácil para a gente conseguir trabalhar. Fechadíssimo? Então vamos lá, eu vou trabalhar aqui para a gente remover, vamos colocar esse nosso camarada aqui, vou colocar aqui mesmo. Ele se criou aqui como Unregister, mas eu vou colocar aqui como Remove, somente para a gente utilizar o nome certo aqui para a gente conseguir trabalhar. Maravilha? Então vamos lá, vamos ver se o nosso Copilot ajuda de alguma forma e vamos ver o que acontece aqui.

**[00:49]** Então eu tenho um error, adicionei e registrei um evento. Aí não pode ter nenhum erro, beleza, e eu vou verificar se eu tenho apenas um evento. Registrei o segundo, tenho que ter dois eventos registrados, agora aqui eu vou registrar outro evento 3 que está colocando o Handler 3 e ele tem que encontrar somente um camarada aqui para a gente. E agora a gente vai remover os nossos eventos. Então a gente vai dar um Remove e a gente vai remover o nome do nosso evento e o nosso Handler.

**[01:34]** E daí a gente vai ter que diminuir a quantidade, ele vai encontrar apenas um, porque a gente registrou dois eventos, se a gente remover um, vai ficar um aqui para a gente, legal? E agora a gente vai conferir se esse nosso evento é o Handler 2 para garantir que ele removeu o evento correto. Show de bola? Evento não, o nosso Handler correto. E agora a gente vai remover o Handler 2 para garantir que vai ficar sem nenhum item aqui registrado e a gente vai remover o Handler 3 para garantir que no evento 2 a gente não tenha nenhum Handler registrado. Obviamente que aqui a gente já está recebendo o Remove com o erro, por quê?

**[02:21]** Porque nós não implementamos o nosso método Remove. Agora o método Remove, galera, ele é bem simples, porém, é aquilo que eu falei, se a gente não entender essa dinâmica aqui, o que vai acontecer não vai fazer sentido para você, por isso que eu resolvi mostrar isso aqui novamente, beleza? Então vamos aqui no nosso Dispatch, Register, Has, Clear, e eu vou colocar aqui antes o nosso Remove, legal? O Remove, de forma geral, ele é bem simples, tá? O que a gente vai fazer primeiramente? Nós vamos verificar se esse evento em algum momento já foi registrado, porque não adianta a gente tentar percorrer um array que não existe nenhum evento registrado.

**[03:14]** Sabendo que existe esse evento registrado, o que a gente vai fazer? A gente vai percorrer todos os Handlers que estão no registro desse evento. Se o Handler for igual ao Handler que a gente passou aqui, o que nós vamos fazer? Nós vamos fazer o nosso Append, e o Append, o que ele vai ser? Ele vai ser basicamente o Append 0 aqui, que é o primeiro item que ele vai encontrar, vírgula, o 1 aqui, que vai ser o segundo item que ele vai encontrar, que é basicamente isso, né? Quando ele pega o item para cá, ele vai remover o próprio evento, e aqui ele vai pegar todos os eventos restantes aqui para a gente, legal?

**[04:04]** Então esse aqui que é o nosso principal ponto para fazer a remoção. Vamos ver se isso aqui vai funcionar, tá galera? Vamos ver se isso aqui vai funcionar. Então pode ver que não está dando mais aqueles vermelhinhos, e agora eu vou rodar, e passou a nossa função. Pessoal, é muito importante você brincar com os Slices, entender essas diferenças aqui porque vai ajudar muito no dia a dia. A grande pegada aqui nossa é que nós pudemos, no final do dia, remover o próprio evento colocando ele aqui, porque ele é a posição do i que ele está trabalhando, dois pontos para cá, e adicionar todo o resto, que é o i mais um, todos para cá.

**[04:59]** Então isso aqui vai nos ajudar. Lembrando que isso aqui é um Slice inteiro, e esse aqui é um Slice inteiro, que vai ficar um Slice vazio, não tem problema, os três pontinhos é porque a gente está adicionando Slices e não elementos puros, bacana? Então agora a gente terminou essa nossa implementação. Porém, contudo, todavia, entretanto, nós vamos fazer algumas brincadeiras logo em seguida que eu não tenho dúvidas que você vai gostar. Então vamos nessa!

---

← [Revisitando slices](../m03-manipulando-evento/f325-m03-a10-revisitando-slices.md) · [Adicionando go routine no event dispatcher](../m03-manipulando-evento/f325-m03-a12-adicionando-go-routine-no-event-dispatcher.md) →
