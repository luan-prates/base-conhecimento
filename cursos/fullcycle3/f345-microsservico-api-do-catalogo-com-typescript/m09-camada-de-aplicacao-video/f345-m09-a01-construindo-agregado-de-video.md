---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Camada de aplicação - Video"
aula: 1
titulo: "Construindo agregado de Video"
duracao: "08:40"
status: transcrita
conteudo_id: 15048
video_id: "e8cc0b71-c222-4dc7-a05e-831a0faf5f72"
temas: []
---

# Construindo agregado de Video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Camada de aplicação - Video](f345-m09-camada-de-aplicacao-video.md)

← [Ajustes nos testes unitarios dos usecases de categoria](../m08-genre/f345-m08-a11-ajustes-nos-testes-unitarios-dos-usecases-de.md) · [Repositório de video e busca difusa](../m09-camada-de-aplicacao-video/f345-m09-a02-repositorio-de-video-e-busca-difusa.md) →

## Transcrição

**[00:00]** Salve, beleza? Continuamos essa saga aqui na nossa API do catálogo. Agora vamos para o último agregado, para que a gente possa consolidar toda a regra de negócio e depois partir lá para o Kafka. Então nós vamos agora para o vídeo. E o vídeo, diferente lá do primeiro microserviço, como eu já havia comentado, nós não temos toda aquela lógica rebuscada para fazer o upload e coisas do tipo. Nós temos aqui um modelo de leitura. Apesar dele ter muitos dados, então nós não vamos ter nada muito específico. Então, bora ver esse modelo de vídeo. Não tem sentido a gente construir isso do zero, porque nós já somos craques agora em construir esses modelos é então vou pegar que a parte eu tenho todos os comitês feitos aqui a gente olha se tem alguma coisa nessa aula para falar sobre é a parte do repositório mas vou mas eu vou deixar mais para depois, mas eu vou comentar depois na aula.

**[01:10]** Vamos pegar aqui a parte do domain. Então, nós temos aqui o agregado de vídeo. Então, o vídeo vai ter o vídeo ID, o título, a descrição, o ano de lançamento, a duração, o rating, se é lançamento ali, se está publicado ou não. Aí vem a parte das URLs ali, a gente não tem aqui objetos de valores e nada do tipo. Os relacionados, é a mesma coisa lá do gênero com a categoria. Então, nós temos os nossos nesteds para os relacionados. Aí eu acabei criando um para o gênero. Acho que para o gênero a gente já tinha criado, né?

**[01:57]** O que estava faltando era para o cast member. O cast member vai ter ali o ID, o nome, o título, o tipo dele ser diretor. O ser ator, se está excluído ou não. É até um detalhe que o Easy Deleted a gente não trata aqui, ele fica só no documento. Então está certo. Eu só pensei nisso agora aqui, mas está tudo ok. Aí tem o Construtor, com tá tudo ok. Aí tem o construtor com todos os tipos, o único objeto de valor que a gente tem aqui no caso é o próprio rating que eu acabei reaproveitando esse objeto de valor e aqui até aproveito pra poder falar sobre uma coisa, que no livro do Domain Dream Design tem lá o Kernel Shared do domínio do RuneDesign, tem lá o kernel shared, né, o shared kernel que a gente poderia nesse caso das duas aplicações, criar uma base compartilhada, por exemplo, essa parte aí do rating e outras coisas também, poderia fazer parte desse kernel compartilhado, não tem porquê fazer uma duplicação imagina quando eu faço uma mudança às vezes no rating e tudo mais, eu vou ter que fazer nos dois lugares, porque as duas aplicações ali estão incorporando o mesmo conceito né aí a gente tem aqui o construtor, colocando todas as informações e as imagens aqui, elas não são obrigatórias, né?

**[03:35]** No contexto que a gente colocou, então elas podem ser nu. Aí tem o caso aqui da criação, passando os três relacionados ali com o map, aí tem os métodos que a gente já conversou sobre isso, né? Quando você não tem uma ação, uma regra de negócio para você poder incorporar na sua entidade, você tem que mudar o campo, é melhor você colocar essa granularidade aqui, né? De change title, change description e tudo mais. Então, para pro caso dos URLs eu até usei uma anotação diferente talvez um change a gente tá fazendo um replace pode ser conflitante mas eu acho que isso aqui fica melhor acho que a gente já tinha usado lá no outro microserviço também, aí vem a questão de adicionar um nested category aquela mesma história, desativar algum se for necessário, enfim.

**[04:28]** Tem o método de sincronia, create a diet, e aqui o twoJSON para poder fazer a serialização. Em questão do faker, o que vai acabar mudando esse aqui vai ficar bem maior. Então a gente vai ter ali os campos tudo bonitinho e tal. Na hora das URLs, eu já estou colocando uma URL padrão neles, porque fica fácil depois para poder testar. E para cada relacionado, a gente tem aquela lógica, se não for passado, acaba se determinando um aleatório, um nested então, nosso faker agora como a gente está trabalhando com um noSQL não precisa ficar muitas vezes você não tem que gerar a categoria para depois gerar o vídeo não precisa muitas vezes gerar todos os relacionados pra poder fazer os testes.

**[05:29]** Bastou fazer ali um vídeo fake, alguma coisa, você salvou ali, já dá pra poder fazer o teste porque o documento não tem relacionamento direto lá no banco, né? Aí tem aqui a possibilidade de gerar sem as imagens e com todas as mídias, esses conceitos que a gente já viu. Enfim, então nós temos a nossa entidade aqui. Eu já mostrei o VO. Em termos do repositório, depois a gente vai ver mais especificamente na aula que eu vou reservar pra ele, mas nós vamos ter um vídeo Search Params que é um pouquinho mais específico que os outros, eu vou poder pesquisar por título e descrição e aqui nós vamos fazer uma busca difusa vou poder passar um termo que não corresponde e ele vai conseguir fazer a a busca, eu acho que o Search é especialista em fazer isso, então eu posso buscar os que não estão publicados os que estão publicados, o que é importante eu só quero mostrar lá para os usuários que estão publicados e pelos relacionados então tem toda aquela história de como a gente já trabalhou no outro microserviço.

**[06:49]** Enfim, aqui o filter determinando todos os parâmetros e está aqui o result. Estou aproveitando porque essa parte do domínio que eu quero acabar mostrando aqui. Tem aqui os testes, não tem nada de novo também. Vai ficar registrado o commit para vocês poderem dar uma olhada. Essa parte de infra eu não vou mostrar. Agora, na questão já do shared aqui, eu quero mostrar a interface do repositório, porque eu tinha feito uma correção que aquele search by criteria, ele estava pegando por padrão o search params, mas o search params já está como o valor padrão aqui do generic, né, então, mas é correto usar o search input aqui, né, então foi essa mudança que eu acabei fazendo.

**[07:40]** Aqui tem os IKs que a gente não vai ver agora Então tem toda a parte do domínio aqui que já foi feita Show de bola, pessoal Então é isso, né? Uma entidade que não tem nada de novo Justamente por ser esse modelo de leitura Agora já fica aqui sempre o aviso Que o vídeo está relacionado com categoria Com cast member, com gênero Então aquela lógica ali na hora que eu estiver Faz cast member, com gênero. Então, aquela lógica ali na hora que eu estiver fazendo os updates em gênero, em cast member, em categoria a gente já fez. A gente tem que fazer a atualização em todos os documentos correlacionados. Então, tanto a... Na verdade, só o update, né? O update do gênero e do cast member, a gente tem que mudar para aquilo que a gente viu na aula, mas show de bola a gente vai ver aqui o restante das outras implementações também, que não tem nada muito de novo, vai ser só pesquisa, como eu já tinha avisado no capítulo anterior então, vamos seguir nossa saga, é isso aí, e até a próxima

---

← [Ajustes nos testes unitarios dos usecases de categoria](../m08-genre/f345-m08-a11-ajustes-nos-testes-unitarios-dos-usecases-de.md) · [Repositório de video e busca difusa](../m09-camada-de-aplicacao-video/f345-m09-a02-repositorio-de-video-e-busca-difusa.md) →
