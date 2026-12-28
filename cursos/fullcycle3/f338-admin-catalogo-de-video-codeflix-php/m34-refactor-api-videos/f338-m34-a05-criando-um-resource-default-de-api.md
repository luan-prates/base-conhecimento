---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Refactor api videos"
aula: 5
titulo: "Criando um resource default de api"
duracao: "04:38"
status: transcrita
conteudo_id: 9319
video_id: "7ec9320f-73b8-4725-8ec7-70753a59ed79"
temas: []
---

# Criando um resource default de api

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Refactor api videos](f338-m34-refactor-api-videos.md)

← [Criar um adaptador para a apis](../m34-refactor-api-videos/f338-m34-a04-criar-um-adaptador-para-a-apis.md) · [Usar api adapter em todos os responses](../m34-refactor-api-videos/f338-m34-a06-usar-api-adapter-em-todos-os-responses.md) →

## Transcrição

**[00:00]** Continuando então nosso processo de poderação o próximo passo agora é definir nosso default resource, então vou criar aqui com ele coloquei o nosso bash, para saber eu podia criar um novo terminal aqui PHP artisan make 2.resource e aqui a gente cria um default resource, poderia utilizar o de vídeo? Poderia, mas ele serviria só para vídeo então agora a gente cria o nosso default resource, importa ele aqui ele tem alguns pontos de ensino para trabalhar nele agora, aqui ele está trabalhando com array, vou deixar exatamente como está e agora aqui a ideia é simplesmente testar, vamos testar, ver se tem algum bugzinho vamos ver o que aconteceu, como que a gente testa então o nosso adapter? Vou lá no nosso teste, no nosso video API test, vem aqui no nosso pagination, que é onde eu utilizo ele vamos controlar o qr e vamos ver, veja que tem uma série de erros e vamos ver porque, ele está no R500 e não encontrou o nosso API adapter deixa eu ver aqui, o adapter aqui está errado, está vendo que o namespace ficou errado a gente já pegou o primeiro e o erro é que é um erro, nem é do adaptador em si mas pode ser do namespace, aqui está errado tá, e 3 deixa eu ver se o... aqui ficou errado não, está certo, o namespace estava errado aqui no video controller também, então vai estar errado beleza, então volta aqui no nosso video API test e ctrl alt r

**[01:41]** e vamos ver, estava trabalhando naquele array que eu tinha dito por que está dando esse erro de ctrl r array aqui? porque a gente não tem um array aqui eu converto esse cara para collection, por hora eu não vou converter para collection, acho que agora eu não vou converter para collection porque é mais fácil para a gente, eu vou deixar esse processo de conversão para collection para dentro desse próprio cara, vou testar de novo para ver se tem algum outro erro agora ainda tem erro, beleza então aqui, a gente tem esse request vou mostrar aqui, nós temos esse request vou dar um dedo aqui só para ver o que tem nesse request botar nosso teste, alt r veja que esse request dá várias informações para a gente, informações do request e para a gente conseguir listar os dados aqui, o que eu vou precisar fazer?

**[02:33]** vou pular um teste aqui, porque a gente quer mudar essa dinâmica ainda vou botar aqui simplesmente um dis nós temos todas as informações deixa eu ver aqui o que eu lembrei? simplesmente fazer um dis resource, já está no nosso resource vamos testar isso aqui agora e veja que passou então se eu simplesmente fazer um return dis resource ele já consegue trabalhar exatamente como tem que ser os dados como tem que trabalhar, inclusive passou pelos nossos testes da API, isso significa que está retornando ao nosso total ou seja, retorna exatamente como tem que ser inclusive, olha, tem que ficar interessante assim o nível de possibilidade que a gente tem agora como a gente está passando esses caras para cá, no nosso collection, eu podia passar aqui um array com os dados, e eu consegui montar esse meta lá dentro, mas eu vou deixar ele aqui para o nosso adapter eu vou deixar esse papel para cá, mas perceba, eu podia jogar para cá e montar esses dados adicionais aqui dentro, mas eu acho que fica mais interessante deixar assim, porque aí a gente consegue ter uma dinâmica mais interessante enfim, assim a gente resolveu temporariamente o que tem que ser feito ou seja, eu vou dar todos os nossos testes agora, a gente já está utilizando o adapter

**[04:13]** e já deu uma enxugada bem interessante, que era o grande propósito, aqui no nosso controller veja que a gente deu uma enxugada bem legal vou dar todos os nossos testes agora, para ver se ainda continua tudo ok acredito que vai estar tudo ok e passou todos os nossos testes com isso aí, e bora para a nossa próxima aula

---

← [Criar um adaptador para a apis](../m34-refactor-api-videos/f338-m34-a04-criar-um-adaptador-para-a-apis.md) · [Usar api adapter em todos os responses](../m34-refactor-api-videos/f338-m34-a06-usar-api-adapter-em-todos-os-responses.md) →
