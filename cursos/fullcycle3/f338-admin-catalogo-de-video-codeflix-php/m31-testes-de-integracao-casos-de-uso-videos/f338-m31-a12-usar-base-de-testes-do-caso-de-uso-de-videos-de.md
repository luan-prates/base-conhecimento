---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Testes de integração casos de uso vídeos"
aula: 12
titulo: "Usar base de testes do caso de uso de vídeos de atualização"
duracao: "09:17"
status: transcrita
conteudo_id: 9051
video_id: "87aee9af-fb4f-49b2-b23d-7e12217de369"
temas: []
---

# Usar base de testes do caso de uso de vídeos de atualização

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Testes de integração casos de uso vídeos](f338-m31-testes-de-integracao-casos-de-uso-videos.md)

← [Usar base de testes do caso de uso de vídeos](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a11-usar-base-de-testes-do-caso-de-uso-de-videos.md) · [Mudar visibilidade do addids do builder de vídeos](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a13-mudar-visibilidade-do-addids-do-builder-de-videos.md) →

## Transcrição

**[00:00]** E agora, então, o que a gente vai fazer? Criar o nosso use case para fazer o nosso update. Ele é bem simples, basta simplesmente criar o nosso novo teste aqui. Com nome específico, dizendo o que ele vai fazer, o nosso teste de integração. Ele precisa estender o nosso base use case e lá já tem toda a lógica que precisa para testar todos os cenários possíveis. Ou seja, quando eu passo categorias, quando eu não passo categorias, quando eu passo genres, quando eu não passo genres, quando eu passo cast members, quando eu não passo, quando eu passo arquivos, quando eu não passo, ou seja, todos os cenários possíveis. A gente já tem um provider lá no nosso base que vai testar tudo isso. Então aqui, o nosso papel agora é simplesmente, simplesmente, é criar essa dinâmica aqui, acertando qual é o nosso use case e criando aqui o nosso DTO, DTO de entrada.

**[00:46]** Então, é isso. Como vai ser bem semelhante, o que é que eu vou fazer? Então eu vou dar um ctrl shift s, talvez carregue o meu nome de update. Update video use case com sufixo teste. Nomei aqui o nome da classe também. Aqui agora eu passo qual é o use case que a gente vai trabalhar. Então vamos trabalhar agora com o nosso use case. Vou ver os itens antigos. Aqui é o nosso use case de update. Update. Tem que importar esse cara, deixa eu importar aqui então. Importou ele certinho pra mim. E o nosso DTO que ele recebe de entrada lá no metaseq desse cara aqui, que tem a gente ver aqui, é esse daqui. Update input video DTO.

**[01:32]** Tenta dar alguns erros, mas não errem se a gente já entendeu essa dinâmica. O nosso update, ele vai ter alguns erros, por que? Deixa eu ver se tem ERROR LAUNCH. Deixa eu ver o que tem nosso DTO de entrada. Tem apenas os dados que pode mudar. Eu tenho um ID, item description, categorias, beleza. Vamos corrigir aqui. Então ele não tem ERROR LAUNCH, DURATION, OPENER, RATING, são informações que não vão mudar. Essas outras aqui eu tenho e tá faltando o ID. E esse ID aqui, como que eu vou passar um ID? Esse ID é do tipo ID. Então logo eu preciso gerar um ID aqui. Eu posso gerar aqui mesmo, nesse próprio método.

**[02:18]** Então eu vou gerar aqui através de uma vector. Então eu pego o nosso vídeo. Então eu vou pegar o nosso model video. Um vídeo. Como que eu tô pegando um model, que é teste de integração, eu posso fazer isso. Criei um novo vídeo. E agora a gente tem um vídeo ID. Beleza. Agora já tem um vídeo ID aqui, perfeito. Então veja que o nosso título de entrada já tá ok. Vamos lá daí, vamos ver quais são os erros que a gente vai ter aqui agora. CTRL ALT F. Veja que teve uma série de falhas, e agora é importante a gente entender por que de cada falha. Veja que o primeiro falha que deu aqui, teve quatro, seja dos quatro testes, teve as falhas aqui, agora restante simplesmente as possibilidades.

**[03:08]** A gente testou lá no nosso Provider. Então o primeiro feito é esse aqui, testWithAllIDsAndMediaVideo. Aqui os valores passou, tá passando aqui no caso a mídia do vídeo, e já deu um problema. E o problema tá justamente porque está indefinida essa propriedade, PropertyErrorLaunted. Lá no nosso UpdateVideoDTO. A gente removeu esse cara, deixa eu ver por que. Ah tá, já sei. Porque aqui ó, o problema que a gente tem. Aqui eu tô pegando o nosso input, e tentando pegar essa propriedade chamada ErrorLaunted. Mas essa propriedade ela não existe. Pelo menos não no nosso DTO de Update. Pra resolver aqui pra gente facilitar, eu poderia fazer essa sessão em outro lugar, mas como são informações irrelevantes aqui pra gente, irrelevantes entre essas, porque a gente já sabe que esses valores já estão aqui através do nosso teste de degraça no próprio repositório, então eu já tenho certeza que está funcionando lá.

**[04:08]** Então testar isso daqui, ErrorLaunted, Duration, OpenRating, pra mim tá tranquilo. Eu tô confiante em relação a isso. Então eu vou comentar, remover isso daqui, tanto faz. Ctrl-C. Vou testar apenas o título e a Description. As informações geralmente faz Update. Eu lido essas informações, tanto o nosso Create, quanto o nosso Update, então tô tranquilo. Vamos lá de novo e ver qual que é o próximo erro. Ctrl-Alt-F. Aqui já passou um. Outras falhas aqui. Agora vamos ver. O próximo teste foi o teste All IDs and Media Video. É o primeiro teste que a gente tem também. Vamos ver, está passando todas as categorias, os IDs, que a gente fez ali e a Mídia do Vídeo.

**[04:58]** O valor atual é 0, o esperado é 3. Vamos ver o porquê. Então o primeiro erro, vou passar por este aqui. Este aqui já está dando erro. No primeiro teste já está dando problema. Primeira possibilidade que nós provar daqui. Onde passa a nossa Mídia do Vídeo? O porquê. Vou ler a mensagem aqui de novo. O valor atual é 0, mas o esperado é 3. 3 relacionado ao nosso ID. Estes valores aqui estão errados. Provavelmente o erro está aqui. Na quantidade.

**[05:52]** Vamos dar um Dump aqui. O Dump é um DD. Ctrl-Alt-F. O valor atual é 3. Vou pegar este Response das categorias para ver o que ele me devolveu. Para ver se está ok. Response das categorias. Não tem teste. Tem que rodar o Ctrl-Alt-F e esticar. Veja que está 0. O porquê. Response das categorias está 0. Provavelmente é o nosso Input.

**[06:43]** Como é que está este Input aqui? Vamos ver neste Input. Vamos ver o que tem nele. Parece que não está passando estes valores aqui. As categorias. O erro parece que está aqui. Ctrl-Alt-F. Vamos ver aqui. Já tem sim 3 categorias. 3 Generals e 3 Cast Members. Tem sim estes valores. Como a gente passou a ver, o Detail de entrada está perfeito. Tem o título, tem a Description. Perfeitão. O problema não é nele.

**[07:28]** O problema está no Response mesmo. Se o problema está no Response, deixa eu abrir o nosso Use Case e ver se tem algum erro realmente no Response. Vamos ver aqui. Deixa eu deburrar aqui também o Response. O próprio Response do Use Case, para a gente ver o que tem nele. Eu estou mandando os dados para o Use Case correto. Por que ele não está me devolvendo estas informações? Alt-F de novo. Olha só, ele não está me devolvendo. As categorias, os Generals, os Cast Members. Então veja, eu passei para ele os valores corretos, mas ele não me devolveu.

**[08:13]** Então tem algum bug no Use Case. A gente já pegou o nosso primeiro bug. Não sei onde ele ainda está, mas tem erro aqui. Categorias. Hum, já sei. Aqui, percebe o que está acontecendo. Acho que este erro aqui, acho que vou deixar para explicar este bug na próxima aula, porque ele é bem chato de entender. Só para resumir, eu recupero a Entidade do Banco e crio uma Entidade no Builder com a Entidade do Banco, mas o Banco só tem o que está no Banco. Então parece que a minha Entidade no Banco não tem as categorias, não tem os Cast Members, não tem aqueles IDs.

**[08:58]** Então, quando eu setei esta Entidade, ela ficou inválida. Independente se eu tinha 3 categorias neste nosso vídeo. No momento que eu atualizo, ele vai continuar o que já tinha. Ele não vai atualizar as categorias, ele vai permanecer o que já tinha. Independente se eu passo ou não novas. Não estou fazendo Update, o problema está aqui. Então vou resolver isso na próxima aula.

---

← [Usar base de testes do caso de uso de vídeos](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a11-usar-base-de-testes-do-caso-de-uso-de-videos.md) · [Mudar visibilidade do addids do builder de vídeos](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a13-mudar-visibilidade-do-addids-do-builder-de-videos.md) →
