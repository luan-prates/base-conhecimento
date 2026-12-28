---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Video - Casos de Uso"
aula: 6
titulo: "Teste do caso de uso do upload das imagens"
duracao: "06:56"
status: transcrita
conteudo_id: 12145
video_id: "23383238-fa0d-4bcd-b19d-3b303b9cd48b"
temas: []
---

# Teste do caso de uso do upload das imagens

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Video - Casos de Uso](f344-m22-video-casos-de-uso.md)

← [Criando contrato do storage e implementação em memória](../m22-video-casos-de-uso/f344-m22-a05-criando-contrato-do-storage-e-implementacao-em.md) · [Criando conta de serviço no Google Cloud Storage](../m22-video-casos-de-uso/f344-m22-a07-criando-conta-de-servico-no-google-cloud-storage.md) →

## Transcrição

**[00:00]** Saiba que é nosso CodeFlix, nosso admin do catálogo. Depois de construir o nosso caso de uso, e tendo uma implementação do storage de memória, nós já podemos fazer um teste para poder avaliar se está tudo ok. Nas próximas aulas, a gente vai começar a mexer com o armazenamento de storage para valer, que vai ser lá no Google Cloud Storage do Google Cloud. Então, eu fiz aqui um teste no caso de uso, é até um teste de integração, mas que está utilizando o storage de memória. Seria também uma forma de a gente poder lidar com o teste. Deixa eu até mudar aqui para integration. Inclusive, eu até consegui ver um bug que estava aqui no banner.

**[00:46]** Eu não tinha percebido. Na verdade, aqui estava imagens em português, a gente estava trabalhando no inglês, e aqui também estava imagens. Mas na hora que eu fui rodar aqui o teste, vendo se ele estava armazenado aqui com imagens, aí deu errado. Está vendo como as camadas de testes vão se completando? Então, verificando aqui esse caso de uso, a gente vê que tem muitos importes, porque a gente depende de várias coisas para poder lidar com esse caso de uso de payload das imagens. Nós vamos precisar do image of work, então, aqui eu estou pegando os repositórios para valer. Então, eu preciso do image of work, a gente está pegando do helper ali do SQLite for video, e montamos todos os repositórios, mais o nosso storage de memória.

**[01:38]** Então, inicio o caso de uso com o image of work, repositório de vídeo e o storage. Os outros repositórios aqui são, porque na hora que a gente for testar ali, tem que criar um vídeo antes, vai ter que criar com todos os relacionamentos. Então, eu posso avaliar se o Not Found está funcionando, claro que aqui eu poderia testar em um teste de unidade, não precisaria de um teste de integração para poder testar o Not Found, mas aqui a gente vê como seria o formato para poder acessar esse caso de uso. Eu passo o vídeo aí de QAOD, e qual é o tipo da imagem que nós queremos fazer o piloto, se é Banner, se é Thumbnail, se é Thumbnail ou Ref.

**[02:24]** E o arquivo, vai ter o nome original, os dados, o type e o tamanho, que se eu fizer isso aqui, eu não tenho um vídeo cadastrado, com esse QAOD, ele vai acabar lançando ali um Not Found. E nós podemos também testar o lançamento de erro quando uma imagem tem algum problema, aí, no caso agora, eu preciso passar da linha do Not Found, a gente precisa passar daqui, então eu preciso ter um vídeo. Então, vem lá, Testeira Builder, a gente cria uma categoria, cria um gênero, aí tem que passar uma categoria para o gênero e passar um Cast Member.

**[03:14]** Então, olha como que o Testeira Builder nos ajuda. E a gente ainda poderia melhorar mais esse código, criar um helperzinho. Vão ter vários testes que a gente vai acabar não se importando muito com os dados, poderia criar um outro helper para poder abstrair esse código. Mas, no final das contas, a gente cria um vídeo, sem mídia, com os relacionados e em série. Então, eu vou chamar o meu caso de uso. Como eu falei, a gente não tem que se preocupar com arquivo, eu não tenho que ter um arquivo físico para poder fazer esse teste. E é que nem importa o tamanho que a gente está gerando no buffer, que eu estou querendo avaliar aqui quando a imagem é inválida.

**[04:01]** Se eu passar um MIME Type como esse que está aqui, a gente pode até permitir um JPG também, que é um MIME Type que seria válido, mas se eu passar um JPEG, ele não está dentro ali do JPEG com E, que vai ser o erro que vai ser lançado quando a gente executar isso aqui. É que quando ele fazer a criação, ele fazer essa parte aqui, nós vamos ter o erro for image, e ele vai acabar lançando o erro aqui com o tipo do campo, se é banner, se é thumbnail, se é thumbnail, se é URL, com o erro específico. E é isso que a gente está exatamente testando aqui, o banner, que a gente passou com o banner.

**[04:49]** Então, isso aqui seria um teste mais de unidade, eu acabei acrescentando aqui para a gente poder ir seguindo no curso. Mas na hora de fazer o upload de forma geral, eu passo ali os dados, passo um MIME Type válido, um tamanho válido também condizente com o que a gente espera no banner, aí depois eu pesquiso e vejo se o banner está definido, se o nome dele inclui no final um JPEG, se a localização a gente espera que ele vai ter, ele vai ficar dentro de uma pasta do vídeo barra images, e a gente pode, nesse caso aqui, a gente está utilizando o storage de memória, pode fazer lá um SPY, eu criei um SPY aqui em cima no método store.

**[05:35]** Então, eu só quero averiguar, depois a gente pode trocar e colocar o serviço de store para poder fazer aqui o teste totalmente integrado com o Google Cloud, e aí a gente já começa a ver que o teste vai demorar um pouquinho mais, que é um teste integrado, que vai acabar fazendo uma requisição HTTP externa, que vai depender de um serviço externo. Então, aqui eu quero ver se o store foi chamado ali com o buffer, o testdata, que é o que a gente definiu ali, e se o id foi justamente o id do banner, que a gente tem em minetype. Por que eu estou definindo assertion null aqui do JavaScript? Porque quando a gente consulta o vídeo, primeiro, o findById pode retornar um null, e o banner não é obrigatório.

**[06:23]** Tem que lembrar que eu posso não ter o banner. Então, nesse caso aqui, eu estou forçando, falando no TypeScript que eu que sou responsável por isso, porque senão ele vai dar um erro aqui, ele falando que está tentando pegar o location aí, mas o objeto é possivelmente null. Então, está aqui um teste básico para a gente poder garantir esse comportamento. Então, está tudo passando, eu vou comitar e deixar isso aí também no código. Então, vamos evoluindo na nossa saga. É isso aí, e até a próxima.

---

← [Criando contrato do storage e implementação em memória](../m22-video-casos-de-uso/f344-m22-a05-criando-contrato-do-storage-e-implementacao-em.md) · [Criando conta de serviço no Google Cloud Storage](../m22-video-casos-de-uso/f344-m22-a07-criando-conta-de-servico-no-google-cloud-storage.md) →
