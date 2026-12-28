---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Videos"
aula: 13
titulo: "Criando o repositório de video"
duracao: "09:22"
status: transcrita
conteudo_id: 11694
video_id: "3086f660-fa50-47ab-ac19-1c1caeb2be9f"
temas: []
---

# Criando o repositório de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Videos](f339-m17-videos.md)

← [Criando o teste unit do repositório de video](../m17-videos/f339-m17-a12-criando-o-teste-unit-do-repositorio-de-video.md) · [Criando teste de integração de videos](../m17-videos/f339-m17-a14-criando-teste-de-integracao-de-videos.md) →

## Transcrição

**[00:00]** Então agora a gente vai criar o nosso vídeo repositório, então vamos criar esse carinha aqui, aqui já tem o namespace 371, a gente vai ficar dentro deste namespace aqui, vai ficar aqui dentro de source, dentro de core, dentro de vídeo, dentro de vídeo a gente vai criar aqui o nosso infra e dentro de infra a gente vai criar o nosso vídeo repositório beleza, para facilitar para a gente, obviamente, eu posso vir aqui em outra camada, de categoria por exemplo, pega aqui de infra, copia aqui o conteúdo desse, só para adiantar vem aqui e aqui a gente faz o replace, onde tiver categoria, a gente coloca vídeos onde tiver categoria a gente coloca vídeos, onde tiver categoria não tem mais nada, beleza só que a gente rejeta o nosso Elasticsearch, client interface, perfeito informa qual que é o índice, a gente está fazendo o find one, bem fácil na realidade este repositório aqui, bem tranquilo, e agora a gente só tem que fazer um match destas opções aqui para retornar aqui a nossa entidade, aqui muda então para que a nossa entidade, primeira coisa que a gente faz, a gente passa o nosso ID beleza, depois a gente passa, vamos fazer um a um aqui

**[01:43]** o title, coloca o title, dentro de data, title são os dados que o Elasticsearch retornou para mim certo, agora, tem que fazer isso aqui para cima tem que seguir a ordem certinha, então title, nem precisa seguir a ordem certinha, tanto faz aqui deixa eu voltar para onde estava antes vamos passar o ID, passar o title, aqui eu vou passar a description recepteira description então eu estou pegando simplesmente os dados que o Elasticsearch passou para mim e estou mandando eles para criar a nossa entidade com estes dados, então, duration eu passo data, duration o que mais?

**[02:39]** open it deixa eu ver se aqui retorna o open it retorna o open it vou usar um cache aqui já está em uma string, sendo 0 a 1 agora a gente tem o nosso rating aí o rating aqui muda um pouco, tem que pegar lá o nosso rating aqui o rating eu pego o front eu passo a string com o valor, então o nosso data rating beleza, o que mais?

**[03:36]** temos aqui o ID que eu já passei na ordem certinha está certo, vou abrir a nossa entidade read para conferir as informações aí temos o publish vou usar em qualquer beleza, publish o que mais que a gente tem? tem aqui também o createAt, vamos passar esse valor importante também vai colocar no createAt a gente colocou lá o createAt eu pego um newDateTime passando aqui o nosso data createAt o que mais que a gente tem?

**[04:51]** e as outras informações, insere depois eventualmente venha perfeito aqui o VectorCoding está zoando, falando que tem erro beleza o repositório está feito e vamos usar o teste aqui para ver vou dar um alt vou rodar os testes aqui e passou, pelo menos esse primeiro o find quando não tem dados passou esse aqui é para a história exception e esse aqui onde realmente tem dados a gente está passando dados aqui mocando os dados de retorno, vamos ver o que acontece esse aqui já deu um errinho justamente no nosso construtor é justamente no YearLaunted aqui no nosso YearLaunted, eu não passei esse cara veja, eu não passei ele está faltando aqui o nosso YearLaunted vamos aqui qualquer lugar então eu devolvo aqui e devolvo um YearLaunched aqui, passei esse valor e pronto

**[06:32]** agora sim, passei todas as informações que realmente precisam na nossa entidade, vou só rodar esse teste aqui agora vamos ver se ele passa agora aqui só deu um erro retornou NULL, mas o valor é 2024 eu esperava 2024, só que retornou NULL YearLaunched vou colocar o valor aqui certinho aqui o vídeo ele retorna da entidade então YearLaunched agora aqui de novo, agora aqui o Waiting aí Waiting, esse aqui me retorna ToBeInstanceOf para verificar se esse cara aqui é do nosso Waiting aí aqui tem um erro, não um erro, mas um Warning em relação ao nosso DateTime, no construtor está passando NULL no parâmetro DateTime deixa eu ver aqui aqui provavelmente é um CreateAt deixa eu ver aqui aqui no meu Mock, eu não criei o nosso Mock

**[08:12]** eu não passei esse carinha passei um CreateAt eu pego um CreateAt, um valor o string que ele tem aqui, e passo esse valor aqui agora o OpenAt não encontro esse carinha, porque também eu não passei ele aqui passo aqui um valor de 1 passo ele como String agora o Publish voltou também passo aqui dessa forma volta de novo e passou agora vou adaptar todos os nossos testes e vamos ver se vai passar tudo pronto, passou todos os nossos testes

---

← [Criando o teste unit do repositório de video](../m17-videos/f339-m17-a12-criando-o-teste-unit-do-repositorio-de-video.md) · [Criando teste de integração de videos](../m17-videos/f339-m17-a14-criando-teste-de-integracao-de-videos.md) →
