---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Teste manual API videos"
aula: 4
titulo: "Testando manualmente a criação de videos com midias"
duracao: "04:25"
status: transcrita
conteudo_id: 9328
video_id: "f6d01d34-eedd-47e6-96ef-ef43652aa4df"
temas: []
---

# Testando manualmente a criação de videos com midias

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Teste manual API videos](f338-m35-teste-manual-api-videos.md)

← [Testando manualmente a criação de videos sem midias](../m35-teste-manual-api-videos/f338-m35-a03-testando-manualmente-a-criacao-de-videos-sem.md) · [Corrigir bug de enums no banco de dados mysql](../m35-teste-manual-api-videos/f338-m35-a05-corrigir-bug-de-enums-no-banco-de-dados-mysql.md) →

## Transcrição

**[00:00]** Então agora, nós vamos testar a criação do vídeo, porém, neste caso aqui, a gente vai testar agora com mídias, ou seja, com o vídeo do vídeo, que é a mídia do vídeo, com o trailer, com o próprio banner, Thumb, Thumb Health, enfim. Então, deixa eu copiar aqui esses IDs válidos, vou abrir aqui a nossa nova request. Nossa request com arquivos. Deixa eu pegar aqui os IDs corretos, só pra gente ficar certinho. Os IDs da categoria, o ID do Genera, e o ID do Cast Member. Lembrando que eu estou passando apenas um ID, eu podia passar quantos eu quisesse, ou se necessário.

**[00:48]** Essa mídia aqui, deixa eu escolher um arquivo de novo. Peguei um arquivo bem leve aqui, só pra gente conseguir fazer o teste. Estão enviando as outras informações certinho, beleza. Deixa eu testar a validação, ou seja, não enviando os arquivos. Categories inválidos, porque eu estou passando em categorias com o sufixo ID. Na salidação eu falei que era apenas categorias. Isso aqui é individual, de cada projeto. Às vezes tem o front-end e você fala, eu quero que se chame categorias. Se você quer que se chame categorias IDs, é importante seguir o que o front-end manda e vice-versa. Ou o back-end manda e vai da comunicação do time. Está criando. Olha, deu um erro, que é justamente o que eu queria mostrar. Por que o nosso teste passou e aqui não? Deixa eu olhar aqui. Ele está falando que o nosso data, midstatus, ele é um valor truncado, enfim.

**[01:36]** Se a gente olhar aqui, vamos ver o que ele inseriu. No nosso mídia vídeo. O vídeo em si inseriu com sucesso. Inclusive, você fez um rollback. Tem que ter feito. Ou seja, não tem que ter nenhum vídeo lá, porque se for um exception aqui. Então, tem a impressão de você abrir teu post, mas não post, desculpa. Abrir teu MySQL Workbench e verificar se realmente deletou o vídeo. Porque nesse momento aqui teve uma exceção na tabela de mídia e, teoricamente, deletou. A gente tem teste que garante isso, mas você pode verificar visualmente agora para ter essa certeza. Se a gente não tivesse que ele ter feito de processo de rollback, enfim. Teria registrado o iPhone no banco. Aqui ele inseriu o filepath. A visualização fica bem ruins ainda, a gente vê. Aqui o filepath. Veja o vídeo que ele fez o upload.

**[02:21]** Inclusive, para nuvem. Esse upload já tem nuvem, já está lá na Google. Mídia status passou um zero. Então, mídia status que é o que está dando problema. E eu já vou mostrar porquê. Aí tem o encoder path, não passou nada. Esse valor passou zero. Aí tem o tipo, passou zero, que é um outro erro. Não que é um erro. Mas qual que é o ponto? Eu vou mostrar exatamente o que é o problema e depois a gente trabalha na solução. Se olhar aqui. Quando ele vai inserir. Onde que ele vai inserir isso? Deixa eu abrir aqui o nosso repositório. A parte desse erro. Não é um erro. Deixa eu abrir o app. Repositórios. Tem muitas pastas aqui. Eloquente. Nós temos aqui o nosso vídeo repositório. Beleza. A gente colocou uma trait. Específica para a parte de mídias do vídeo.

**[03:09]** E está tudo nessa trait aqui. Ou seja, todo esse processo de gestão da mídia do vídeo. Update, etc. O que acontece? Ele está pegando aqui os valores ok. Então, ele está pegando o nosso value. Então, mídia status. Qual que é o erro lá. Porém, se a gente olhar o nosso mídia status. Esse cara aqui. Está vindo do nosso domain. Deixa eu abrir aqui o nosso mídia. Mídia. Status. Ele está vindo do domain. E aqui. Os valores estão com valores inteiros. Então, está aqui. Está inteiro. O que acontece? Eu não posso, de forma alguma. Mudar algo do meu domínio. Para atender a minha camada de infra. Ou seja, se eu passasse aqui para o string.

**[03:56]** E mudasse esses valores aqui para o string. Isso aqui resolveria. Por que? O mais quero só seja. Que eu insira esses valores como string. Então, quando ele tenta inserir um inteiro. É isso que está o problema. Como eu disse. Eu não posso, de forma alguma. Mudar meu domínio. Para atender a minha camada de infra. Então, isso seria um erro gravíssimo. Então, o que a gente vai fazer? Na próxima aula. Eu vou mostrar exatamente. Onde resolve este problema. Se mexer no nosso domínio. Então, é isso aí. E bora para a solução.

---

← [Testando manualmente a criação de videos sem midias](../m35-teste-manual-api-videos/f338-m35-a03-testando-manualmente-a-criacao-de-videos-sem.md) · [Corrigir bug de enums no banco de dados mysql](../m35-teste-manual-api-videos/f338-m35-a05-corrigir-bug-de-enums-no-banco-de-dados-mysql.md) →
