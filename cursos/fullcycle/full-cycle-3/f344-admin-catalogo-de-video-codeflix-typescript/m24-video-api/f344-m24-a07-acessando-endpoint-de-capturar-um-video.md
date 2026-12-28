---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Video - API"
aula: 7
titulo: "Acessando endpoint de capturar um video"
duracao: "03:25"
status: transcrita
conteudo_id: 12165
video_id: "90e9684a-7f5f-4b5d-8b5e-281cf2a5ea68"
temas: []
---

# Acessando endpoint de capturar um video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Video - API](f344-m24-video-api.md)

← [Acessando endpoint de criação de video](../m24-video-api/f344-m24-a06-acessando-endpoint-de-criacao-de-video.md) · [Criando endpoint de atualização de um video](../m24-video-api/f344-m24-a08-criando-endpoint-de-atualizacao-de-um-video.md) →

## Transcrição

**[00:00]** Salve, Devs, beleza? Continuamos a nossa saga aqui no nosso CodeFix, nosso time do catálogo. O próximo endpoint que nós vamos ver ali do vídeo é o de capturar, que é muito simples. Vai ser passado o ID do vídeo e ele vai retornar os dados do vídeo. Então, bora aqui para o VSCode, para a gente poder fechar esse endpoint. Nós vamos ter um Find1, que vai receber um parâmetro de rota ali, ID, com o mesmo pipe que vai validar se ele é um UID válido. Passa esse ID para o UseCase de pegar o vídeo e se retorna. Aqui eu não implementei o vídeo Presenter. Vou pedir para vocês também na fase de projeto.

**[00:47]** Presenter, como eu já expliquei, é nada diferente do que a gente já viu aqui no curso. Também o caso, esse UseCase que está sendo usado aqui em cima, ele vai ter o mesmo resultado. Então, a gente pode até melhorar agora o API.http. Então, eu vou copiar isso aqui, coloco três hashtags para deixar a variável protegida ali, senão o REST Client não consegue entender o que está sendo feito. Então, aqui agora eu posso passar a minha variável. Dupla chave, vídeo, ID. Fica fácil constar. Não precisa ficar repetindo ID, é muito produtivo fazer dessa forma.

**[01:34]** Aqui a gente tem o resultado ali com todos os dados. A gente tem aí todas as informações que foram retornadas. E aqui ainda a gente acaba não tendo os campos de upload. Vamos dar uma refrescada aqui em relação ao UseCase. Na hora de fazer aqui o output, nós não estamos passando aqui os objetos de valores correspondentes aos seus perspectivos dados.

**[02:27]** Os objetos de valores, os uploads. Então, vai ser um detalhe que eu vou pedir para vocês poderem acrescentar também, para que a gente tenha, por exemplo, dados de uma URL, se precisar ser acessado e tal. Depois, isso aqui não vai ser nenhuma lógica também que é complexa. Mas, enfim, só para a gente entender aqui que não está sendo retornado ainda as informações, para poder retornar a URL. Já tem um getter, que foi criado nos objetos de valores, se eu quiser retornar a URL. E também os dados, que a princípio a gente não precisa colocar o banner, porque eu colocaria nome do arquivo ou algo assim.

**[03:15]** Tendo a URL ali já serve para o front-end saber que aquele arquivo existe. Show de bola. Então, pessoal, vamos seguir na nossa saga. É isso aí e até a próxima.

---

← [Acessando endpoint de criação de video](../m24-video-api/f344-m24-a06-acessando-endpoint-de-criacao-de-video.md) · [Criando endpoint de atualização de um video](../m24-video-api/f344-m24-a08-criando-endpoint-de-atualizacao-de-um-video.md) →
