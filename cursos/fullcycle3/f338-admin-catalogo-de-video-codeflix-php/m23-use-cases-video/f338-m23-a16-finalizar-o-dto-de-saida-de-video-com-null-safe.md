---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Use cases vídeo"
aula: 16
titulo: "Finalizar o dto de saída de vídeo com null safe"
duracao: "08:25"
status: transcrita
conteudo_id: 8573
video_id: "644a04a0-d935-4151-8959-ada692497c12"
temas: []
---

# Finalizar o dto de saída de vídeo com null safe

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Use cases vídeo](f338-m23-use-cases-video.md)

← [Finalizar o dto de cadastro de video](../m23-use-cases-video/f338-m23-a15-finalizar-o-dto-de-cadastro-de-video.md) · [Criar os métodos para setar os objetos de valor na entidade de vídeo](../m23-use-cases-video/f338-m23-a17-criar-os-metodos-para-setar-os-objetos-de-valor.md) →

## Transcrição

**[00:00]** Agora que a gente já fez o nosso DTO de entrada, o próximo passo agora, a gente já pode definir exatamente como vai ser o nosso DTO de saída. Então eu vou vir aqui no nosso Create Output Video DTO, eu já vou deixar esses parâmetros aqui agora como obrigatórios, ou seja, esses atributos, eu só passo eles como obrigatórios. Então vou receber, toda vez que retornar, vai retornar o ID do vídeo, no caso vai ser o ID da identidade de vídeo, o título, descrição, todas as informações, posso até copiar aqui do nosso próprio DTO de entrada, deixa eu pegar aqui, que a ideia é mais ou menos a mesma. Deixa eu ver o que eu tenho até. Reading. Aqui para baixo, eu vou retornar, aparente que alguns vão dar seus riscos bem importantes. Por isso são dois DTOs diferentes. Categorias. Vou deixar para lá que pode informar, porque pode ser que tenha categorias vazias, então vou deixar esse valor opcional.

**[00:49]** Genres também, Cast Members também, e Vídeo, vídeo eu não vou receber um array, porque no momento que a gente fizer o upload da mídia do vídeo, que é o vídeo do vídeo, eu vou retornar o path aonde está armazenado esse vídeo, que é o que eu realmente preciso. Por exemplo, a gente armazenou lá na Google Cloud Storage, então o path vai ser basicamente o diretório, que no caso vai ser o ID, que a gente vai pegar esse ID, barra o nome do arquivo. Então basicamente é isso. Logo, aqui eu posso receber um string, sendo opcional também, então eu passo o string. Então eu vou fazer o mesmo aqui para todos, então no trailer eu não vou receber um array com todas as informações do trailer, simplesmente o path é onde armazenou isso. E, feito isso então, o nosso DTO de saída está pronto.

**[01:38]** Agora aqui já começa a acusar isso, porque a gente está utilizando o nosso DTO de saída, mas não passou os valores para ele. Aqui eu posso fazer a mesma coisa também, fazer o nosso primeiro processo de refactor. Eu posso montar ele aqui, mas perceba que esse DTO é bem grande, ou seja, tem várias coisas que eu tenho que passar nele aqui. Eu acho mais simples a gente pensar aqui no próprio princípio do SOLID, de responsabilidade única, que aplica não só no Eclipse, mas também no método, eu posso criar um método aqui embaixo. E eu vou criar esse método justamente porque ele é específico, bem específico desse nosso use case. Criar ele como privado, já que eu vou utilizar apenas aqui, e eu chamar de output, de saída. E aqui eu vou falar que esse output vai tornar justamente o nosso createOutputVideoDTO, então createOutputVideoDTO.

**[02:32]** Aqui no final então retorna o meu isso, e aqui eu passo realmente as informações, então aquilo pode ficar verboso, não tem problema. E para informar ele no nosso método output, eu vou receber aqui como parâmetro um objeto, eu posso ter a placa no nosso próprio input de entrada, não teria problema, mas a placa vai receber um objeto, que fica mais genérico. Então aqui o que eu vou receber? Eu posso receber diretamente a própria entidade, porque no final dos contos eu vou pegar a entidade que foi persistida no banco, que ela vai ter que estar atualizada, tudo bonitinho, com todas as informações que a gente precisa, retorna justamente essa entidade no formato de DTO. Então eu vou receber aqui a nossa entity, beleza? E aqui ainda vou retornar cada informação, o pior é que fica mais fácil para a gente. Vou pegar aqui onde tiver dólar, dar um CTRL D.

**[03:20]** Aqui onde tiver array, dessa forma, o negócio aqui muda de um formato para o outro, mas enfim, vamos passar um por um aqui para ficar mais fácil. Como parâmetro ID? A gente pega aqui a nossa entity ID, beleza? No title eu pego a nossa entity title, aqui eu pego a nossa entity description, entity URL, e vamos fazer aqui para os outros.

**[04:11]** Eu já tenho que pegar do próprio rating, ou seja, do nosso próprio N1. A gente não precisa pegar do rating, eu posso pegar o próprio entity, que já é um tipo rating, então eu pego o entity rating, o value, para pegar o valor, beleza? Categorias, o mesmo processo, se eu não me encontrar aqui. Aqui eu passo os valores certinhos, categorias, genres, cast members, na realidade lá não é categorias, deixa eu ver como é que está, a gente teve uma categorias IDs?

**[05:10]** Vou pegar aqui a nossa entidade que a gente fez direitinho, categorias IDs. Generals, o que que a gente tem? Generals ID, cast members, cast members IDs, e vamos finalizar aqui agora os demais. Aí aqui entra um ponto interessante, eu já quero mostrar um outro recurso, eu já peguei a P8, vamos no save, vou pegar entity, passo o nome, beleza. Então vamos começar a trabalhar aqui o nosso video file. No video file, para marcar ele, a gente já tem aqui um método, deixa eu ver se está vendo aqui, nosso video file, retorna justamente a mídia, ou retorna o novo.

**[06:02]** Aí entra um ponto bem importante, perceba que no nosso git outside a gente tem que retornar um string. Então para me pegar o string eu faço via entity, o método que a gente vê lá, que é este método aqui que retorna o video file, ou no, porque lembrando que esse cara é opcional, isso que me retorna justamente a mídia. E para me pegar o path, se eu olhar lá no nosso velho object de mídia, a gente tem aqui uma string com justamente o file path que é onde foi armazenado o video, que é justamente isso que eu preciso para retornar no nosso git out. Então, para me pegar esse cara, basta simplesmente já ter a mídia, ou seja, isso aqui está me retornando a mídia, e para me pegar o file path, simplesmente faço file path, mas agora entra um ponto que eu quero chamar atenção.

**[06:47]** E se esse cara quer retornar NULL? Se eu fizer isso aqui, já vai dar um erro, vai ser um exception. Então a gente pode utilizar o operador NULL SAFE, só isso. Então se for NULL, vai retornando NULL para lá. E se eu conferir o nosso tutorial de saída, se eu coloquei aqui, ele como opcionalmente NULL. Perfeito. Está exatamente como precisa. Esse mesmo processo faz para os outros, só que aqui eu vou pegar o trailer file, o mesmo eu vou fazer aqui, esse mesmo processo, se não me engano, para ThumbFile. Então eu pego lá do método ThumbFile, e aqui é path. Ficou bem errado. E lá no nosso Viewer, de image também, que é o que retorna aqui nesse caso, tem esse mesmo file path, que é um string, que é o que eu preciso retornar aqui.

**[07:37]** Então se for retornar, caso contrário, retorna NULL. E utilizando aqui o NULL SAFE, que já dá segurança para a gente, não vai gerar esse exception. Então pronto. Nosso método de output está criadinho aqui, bonitinho. Então aqui agora, obviamente podia ter feito aquilo NULL aqui, mas aqui agora, cadê, cadê, aqui em cima, eu retorno o nosso output. Então já dou um enxugado aqui nesse cara, e aqui eu passo a nossa entity. Perfeito. Vou dar o teste aqui de novo, para ver se quebrou alguma coisa. Só dá para pegar a parte no teste mesmo. E passou. Continua tudo ok. Porém agora a gente já tem nossa saída exatamente como precisa, reutilizando o operador no safe do PHP8.

**[08:22]** É isso aí, e bora para a nossa próxima aula.

---

← [Finalizar o dto de cadastro de video](../m23-use-cases-video/f338-m23-a15-finalizar-o-dto-de-cadastro-de-video.md) · [Criar os métodos para setar os objetos de valor na entidade de vídeo](../m23-use-cases-video/f338-m23-a17-criar-os-metodos-para-setar-os-objetos-de-valor.md) →
