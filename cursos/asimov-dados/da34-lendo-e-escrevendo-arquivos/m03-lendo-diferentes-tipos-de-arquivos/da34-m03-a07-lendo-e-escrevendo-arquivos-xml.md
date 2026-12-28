---
tipo: aula
curso: "Analista de Dados"
disciplina: "Lendo e Escrevendo Arquivos"
modulo: "Lendo diferentes tipos de arquivos"
aula: 7
titulo: "Lendo e Escrevendo Arquivos XML"
duracao: "12:01"
status: transcrita
conteudo_id: 1231
video_id: "b0cc950d-7b09-4705-9a45-62b25ed38fb0"
temas: []
---

# Lendo e Escrevendo Arquivos XML

[Analista de Dados](../../00-analista-de-dados.md) › [Lendo e Escrevendo Arquivos](../da34-lendo-e-escrevendo-arquivos.md) › [Lendo diferentes tipos de arquivos](da34-m03-lendo-diferentes-tipos-de-arquivos.md)

← [Lendo e Escrevendo Arquivos Pickle](../m03-lendo-diferentes-tipos-de-arquivos/da34-m03-a06-lendo-e-escrevendo-arquivos-pickle.md) · [Quiz – Lendo diferentes tipos de arquivo](../m03-lendo-diferentes-tipos-de-arquivos/da34-m03-a08-quiz-lendo-diferentes-tipos-de-arquivo.md) →

Material: <https://drive.google.com/file/d/1QCGhG2lBlWlHTtpLn3w_qhp5nNmO6arc/view?usp=sharing>

## Transcrição

**[00:00]** Bem-vindos a mais uma aula do nosso curso, e nessa aula a gente vai tratar de arquivos XML. Não sei se vocês já ouviram falar também de arquivos XML, talvez seja um tipo de dado desconhecido para vocês, mas ele é muito utilizado na web, ele faz parte da estrutura de maior parte dos sites web. Eu já vou começar mostrando um exemplo de o que é um arquivo XML. Vocês vão notar que ele tem uma similaridade grande com arquivos HTML, que a gente já viu na aula anterior, no desafio, e caso vocês nunca tenham visto um arquivo XML, não tem problema. Caso vocês também não tenham interesse em se aprofundar nesse tipo de arquivo, também podem passar para a próxima aula, até porque o parciamento, ou seja, a manipulação desses dados, são um pouquinho mais difíceis, então a gente vai aprender isso de uma forma bem introdutória nessa aula.

**[00:53]** Então, mostrando aqui para vocês, a gente tem um exemplo de um arquivo XML, ele seria um exemplo de um catálogo de livros. O catálogo tem diversos livros dentro, então a gente está armazenando informações sobre os livros que a gente tem disponíveis na nossa biblioteca, na nossa livraria, por exemplo. Então vocês podem ver que cada livro tem o seu ID, e cada livro tem características que são iguais entre eles, que é autor, título, gênero, preço, data de publicação e descrição. Bom, se tem preço, na verdade, deve ser uma livraria, né? Autor, título, gênero, preço. E assim a gente tem um, dois, até... São 12 livros aqui no nosso exemplo, tá bom? Vocês podem ver que a estrutura, caso vocês conheçam, é bem similar à HTML, que tem as tags, tem elementos dentro deles, tem tags aqui, e aqui essas tags também às vezes têm atributos, né?

**[01:50]** E dentro das tags também tem os valores, tá? Então quem está acostumado mais com HTML já vai conhecer um pouco dessa notação. Primeira coisa, como é que a gente lê um arquivo .xml? Há diversas formas em Python para fazer isso, o que a gente vai utilizar aqui é o .xml.dom. .xml.dom, tá? Isso aqui já revela o que esse modo de parciamento de dados, de leitura de dados de .xml vai fazer. Ele vai fazer a conversão daquele .xml em um .dom. Não sei se vocês conhecem a estrutura .dom de dados, mas é uma representação bem padrão de dados dentro da web, tá? Ela é utilizada para representar tanto arquivos HTML quanto arquivos .xml.

**[02:40]** E ela tem algumas funções, métodos padrão que a gente é muito utilizado dentro de JavaScript, não sei se alguém já programou em JavaScript, caso já tenha programado vai ver algumas similaridades aqui, caso não, não tem problema também. Então, primeira coisa, como é que a gente lê este dado? Pasta atual. E aqui a gente já vai... DOM Tree. A gente vai criar a nossa estrutura de árvore DOM, porque DOM é formado em uma estrutura de árvores, onde tem nodos e filhos, que se chamam child nodes, e vai criando uma estrutura hierárquica dentro do arquivo.

**[03:33]** A gente tem uma estrutura que concebe que dentro dela tem outra estrutura, que dentro dela tem outra estrutura, por isso a gente chama de uma estrutura de árvore. E tree em inglês é árvore, justamente. .xml.dom.minidom, que é o que a gente já tinha. .parse, e agora a gente vai pegar o nosso livro, que ele vai ficar na pasta atual. Vocês podem ver que a gente tem aqui... a gente tem uma pasta .xml, .xml.livros.xml.

**[04:19]** Aqui a gente vai ter que passar como uma string, e não como um path, mas não tem problema. Vou rodar só pra ver se tá tudo certo. Pronto, não apresentou nenhum erro. Vamos printar essa DOM Tree e a gente vai ver que a gente não vai ver grande coisa. É só um objeto. Agora desse DOM Tree a gente vai pegar os elementos principais da estrutura dele, e a gente pega isso por DOMTree.documentElement. Mesma coisa, agora vocês podem ver que a gente tá já pegando o catálogo, que é o catálogo, essa parte toda. Basicamente a gente já aberto todo o arquivo .xml e agora a gente já tá preocupado na essência dele, que é o que tá dentro do catálogo, que é o que a gente pegou pegando o documentElement.

**[05:15]** Beleza? Agora digamos que a gente quer pegar todos os livros, todos esses nodes de livros. Então a gente vai pegando, e aqui vocês começam a achar familiaridades com o JavaScript, ou com os métodos de DOM. .getElementsByTagName E o nome da tag aqui no caso é livro. E agora a gente pegou todos os elementos de DOM de livros, então basicamente o que a gente fez é pegar e separar.

**[06:02]** Agora a gente tem uma lista com esse elemento, antes a gente tava com todo o elemento, todo o catálogo, e agora a gente tem uma lista com esse elemento, com esse elemento, com esse elemento e assim por diante. Então a gente deve ter 12 elementos dentro dessa lista, vamos ver. 12, perfeito. Então a gente pegou todos os elementos que tem a tag, isso aqui é a tag, tag sempre inicia e fecha, com a tag livro, perfeito? Então agora a gente vai, vamos, por exemplo, a gente quer pegar o nome de todos os livros, título, tá? Então a gente vai fazer for livro em livros, for livro em livros, eu vou pegar o título, que é igual ao livro, .getElementsByTagName Perfeito? E qual é a tag do título? É exatamente o título.

**[07:26]** E agora pra pegar o valor que tá dentro dessa tag, ele vai retornar também uma lista, então a gente vai pegar uma lista, claro que só vai ter um elemento, porque só tem uma tag título dentro de livros, só tem um título, se tivesse mais vezes título teria uma lista maior, mas só tem uma vez, então primeiro vamos pegar só o elemento 0, depois a gente pega o childNodes, childNodes, também só tem um no de 0, .nodeValue, e vamos pintar esses títulos.

**[08:15]** Tá aqui, semelhante a devolverGuide, MidnightRain, Mave, Spliff, então tá aqui os títulos dos livros, e assim a gente pode ir pegando também o autor, por exemplo, aqui tá escrito seguro, autor, então vou botar título, autor, e aqui, a barriga tá separando, título e autor.

**[09:04]** E assim a gente pode ir pegando todos os elementos que tem aqui dentro desse elemento de livro. A gente poderia explorar um pouco mais o funcionamento das tags, como pegar as tags, como manipular um pouco melhor esse arquivo XML, na verdade esse DOM, mas não tá no escopo também desse curso, ele é só uma introdução para vocês verem como fazer. Depois em outros projetos e outros cursos a gente explora mais isso. Agora beleza, por enquanto tudo certo, agora digamos que eu queira salvar esse arquivo XML, fazer uma modificação e salvar. Então, por exemplo, eu posso, digamos que eu vou, ó, eu tô pegando o primeiro elemento de livro, tá, dentro do meu grupo, primeiro elemento de livro.

**[10:00]** Então eu vou pegar o título, o autor, o node value, então a gente já deve saber que isso aqui, vamos ver qual o valor disso, vai ser o último valor né, gambardellamethyl, ou seja, aqui é o primeiro, gambardellamethyl, estou pegando o zero. E agora eu vou substituir esse valor por soaresadriano, meu nome, estou me apropriando desse livro, digamos que fui eu que escrevi. E esse é o poder do programador, ele vai lá, pode modificar uma base de dados e quando vê ele é autor de todos os livros do mundo.

**[10:48]** Estou brincando gente. E agora como é que a gente escreve isso? with open pasta atual, barra, xml, barra, como é que é, livros, cópia, ponto xml, f, claro a gente tem que estar no modo w para escrever. Daí a gente faz DOM3.write xml f, que é a nossa DOM3 inicial. Escreveu, livros, cópia, está aqui, soaresadriano, conseguimos modificar o primeiro elemento, nosso primeiro livro.

**[11:42]** Perfeito gente, isso foi uma introdução breve a xml, depois a gente vai explorar como eu falei em outros projetos, outros cursos de xml, mas espero que vocês tenham conseguido ter uma visão geral do que é capaz de fazer com Python e xml. Muito obrigado, nos vemos na próxima.

---

← [Lendo e Escrevendo Arquivos Pickle](../m03-lendo-diferentes-tipos-de-arquivos/da34-m03-a06-lendo-e-escrevendo-arquivos-pickle.md) · [Quiz – Lendo diferentes tipos de arquivo](../m03-lendo-diferentes-tipos-de-arquivos/da34-m03-a08-quiz-lendo-diferentes-tipos-de-arquivo.md) →
