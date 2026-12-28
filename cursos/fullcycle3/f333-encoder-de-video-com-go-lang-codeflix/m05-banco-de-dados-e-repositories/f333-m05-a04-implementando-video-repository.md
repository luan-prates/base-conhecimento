---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Encoder de Vídeo com Go Lang - Codeflix"
modulo: "Banco de dados e repositories"
aula: 4
titulo: "Implementando vídeo repository"
duracao: "11:43"
status: transcrita
conteudo_id: 6208
video_id: "6da6061f-5bf2-4fcc-9772-195484c892cc"
temas: []
---

# Implementando vídeo repository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Encoder de Vídeo com Go Lang - Codeflix](../f333-encoder-de-video-com-go-lang-codeflix.md) › [Banco de dados e repositories](f333-m05-banco-de-dados-e-repositories.md)

← [Configurando entidades](../m05-banco-de-dados-e-repositories/f333-m05-a03-configurando-entidades.md) · [Testando vídeo repository](../m05-banco-de-dados-e-repositories/f333-m05-a05-testando-video-repository.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente finalmente vai colocar a mão na massa e começar a codificar o nosso repositório Go. O nosso repositório Go, não. O nosso repositório vídeo com Go. Legal? E a gente depois vai fazer o mesmo com o nosso repositório Job ali com GoLang. E pra isso, a gente sabe que os nossos repositórios ficam na camada de aplicação. Então eu vou criar uma pastinha aqui, tá? Chamada repositories. Repositories. Ok? E aqui eu vou criar um arquivinho chamado de Video Repository.

**[00:49]** Legal? Repository. Escrevi certinho. Beleza? Nesse Video Repository, o que a gente tem que entender, e eu falei pra você no vídeo de introdução aqui nesse capítulo, tá? Que é o seguinte. Todo repositório, ele é baseado em uma interface. A interface basicamente apenas mostra quais são os métodos que você precisa implementar. E no Golang, diferente de linguagens orientadas aos objetos como Java, C Sharp, PHP e tudo mais, você não precisa falar qual interface a sua classe está implementando. Você já vai ver isso logo logo. Vamos criar primeiramente uma interface. Eu vou criar aqui um type chamado VideoRepository.

**[01:36]** Legal? E eu vou falar agora que ele não é uma struct, ele é uma interface. E eu vou falar que esse, todo repositório, VideoRepository, ele tem que ter um método de insert, que recebe um vídeo, tá? O domínio vídeo, e retorna o próprio vídeo, ou um erro. E ele também tem que ter um método find onde você passa o id e tem tá o vídeo retornado pra você ou um erro legal então o que eu estou dizendo aqui? Agora, se eu quiser, eu posso criar quantos structs que eu quiser sobre vídeo repositório, e cada struct pode buscar num banco de dados, pode buscar numa API, mas o importante é que esses caras tenham que ter esses métodos, tá?

**[02:38]** Agora o mais interessante, é isso que eu quero que você entenda, é isso aqui. Olha só que maneiro, pessoal. Eu vou falar aqui o seguinte. Eu vou criar um type aqui chamado VideoRepositoryDB, por exemplo. Porque eu vou estar usando um repositório com banco de dados. Legal? E aqui eu vou criar uma struct. Legal? Perceba que nessa struct eu não estou falando algo implementes, video, repositório, nada disso. Por quê? Porque isso no Go não existe. O Go é inteligente o suficiente para saber se você está implementando uma interface ou não. Isso significa que o Go vai fazer o seguinte. que o Go vai fazer o seguinte, se eu chegar aqui, funk, e colocar assim, repo, video repository db, insert, eu vou falar aqui, que ele recebe um vídeo, de domen vídeo, e retorna, um vídeo do domen vídeo e um erro, ele já fala assim, o Gol já sabe automático.

**[03:57]** Hum, o Wesley aqui já implementou um método. Se ele implementar mais um, ele implementa essa interface é isso que ele faz ele declara ele sabe automaticamente isso é de uma forma implícita e não de uma forma explícita como tá nas outras linguagens de programação então aqui por exemplo se eu colocar funk réplica tá a a video repository db e colocar assim find id string e ele retornar pra mim um video e um error prontinho, agora esse meu video repository já tá implementando essa interface então em qualquer local desse programa que eu falar que vai receber um vídeo repositório eu posso enfiar ali como injetar um vídeo repositório e bebê porque ele implementa essa interface a gente vai ver isso tá mais pra frente é quando a gente for utilizar essa parada porém o que acontece como a gente vai utilizar um banco de dados no nosso repositório, eu preciso de uma conexão com um banco de dados.

**[05:09]** Então, olha só o que eu vou fazer. Aqui na minha video repositório DB, dentro dessa minha search, eu vou falar que eu recebo um GoRM DB, que é a minha conexão com o banco de dados. Basicamente isso. Legal? E outra coisa que eu vou fazer, tá? Eu vou criar aquele metodozinho maroto chamado New Video Repository, onde eu recebo um Go, um GoRM.db e retorno um vídeo repositório db aqui pra mim legal e aqui eu vou dar um return um vídeo repositório db que tem esse db aqui retornando o d aqui pra mim, tá?

**[06:06]** Então é isso que eu tô fazendo. Então toda vez que eu der um new video repository, obrigatoriamente eu tenho que injetar aqui a minha conexão, e daí automaticamente ele vai criar meu objeto já com a conexão aqui funcionando. E uma vez que ele tem essa conexão aqui funcionando, o que a gente vai fazer? Simplesmente a gente vai poder sair utilizando as paradas. Olha só que interessante, pessoal. Olha só. Agora, vamos imaginar que eu quero implementar o meu método de insert no meu banco de dados. Então eu vou fazer o seguinte. Primeiramente, para eu inserir algo, eu tenho que saber se eu tenho o ID gerado automaticamente com o UUID. Então, para isso, eu vou fazer o seguinte. Olha só. If vídeo... Opa, é isso mesmo. If vídeo, que é esse vídeo que eu recebi aqui, ponto ID, for igual em branco, eu vou ter que falar que o vídeo ponto ID, ele vai receber um Uuid newv4.string, legal? Esse é o ponto importante, opa, se ele for, se o video.id for igual a vazio, é isso mesmo, ele recebe esse camarada aqui, legal? E agora o que a gente vai fazer?

**[07:27]** A gente vai fazer o seguinte, eu vou fazer o processo de inserir no banco de dados. E olha como é simples inserir algo no banco de dados usando o GoRM. Olha só, eu vou colocar aqui error, dois pontos igual é repo ponto db que é esse cara aqui ponto create e aqui eu vou passar o meu vídeo. Legal? E aqui eu quero saber se essa operação deu um erro. Então eu coloco aqui ponto error. E agora, se tiver algum erro esse erro vai cair aqui. Se tiver em branco é porque não teve erro nenhum. Então eu vou fazer o seguinte, if error for diferente de new, eu vou falar que o vídeo é new e o error retornou o erro.

**[08:19]** Caso contrário, eu vou retornar o vídeo e o erro retorna em branco. O que eu estou dizendo basicamente? Ele vai inserir. Se ele encontrar um erro, ele vai retornar o vídeo em branco aqui para mim. Porque errou, então o vídeo eu não quero retornar. E eu vou retornar qual é o erro que aconteceu. Agora, se ele não encontrou o erro, ele vai retornar o vídeo, bonitão aqui para mim. E ele vai retornar o vídeo, bonitão aqui pra mim, e ele vai retornar o erro em branco ali pra gente. Então a gente já implementou nesse momento aqui o nosso método de insert. Agora a gente vai fazer o nosso método implementar o método define, que ele é bem simples também aqui no nosso processo aqui. Basicamente o que eu vou fazer vai ser o seguinte, eu vou colocar var vídeo é igual a domain.video ou seja, eu estou gerando aqui resultado. E quando eu executar essa informação, eu quero preencher essa struct aqui com o vídeo que você achou.

**[09:35]** Então eu vou colocar uma referência. Então significa que quando ele achar, ele vai pegar a referência dessa variável vídeo e vai preencher aqui esse vídeo com esses resultados tá então por isso que eu não tenho isso aqui tá eu não tenho isso porque esse cara ele preenche o vídeo por referência então por isso estou colocando o e comercial aqui, basicamente, é id, opa, id é igual a interrogação, para evitar esse que é o injection, e eu vou passar o id que a gente tem aqui. Legal? Então eu estou passando esse cara aqui. Então se a gente tiver alguma coisa, foi preenchido aqui nesse nosso vídeo.

**[10:21]** E agora eu vou verificar como que eu sei que realmente ele encontrou algo ou qualquer coisa desse tipo. Eu posso fazer uma verificação, por exemplo, if vídeo.id for igual em branco, por exemplo, eu posso falar o seguinte, olha, return new, ou seja, retorne o vídeo vazio, porque ele não encontrou o vídeo. Legal? E dê um erro, talvez, por exemplo, falando o seguinte. fmt.errorf falando vídeo does not exist. Por exemplo, tá? Eu poderia trabalhar dessa forma aqui pra mim. E aqui eu vou dar um return.

**[11:08]** Vídeo. E o aqui para mim. Então o que acontece nesse meu caso? Eu vou retornar esse vídeo preenchido bonitinho. Legal? E caso ele não encontre, a gente está aqui. Então basicamente, pessoal, a gente implementou e a gente criou o nosso primeiro repositório. No próximo vídeo, eu quero ver se definitivamente essa parada está funcionando, tá? E a melhor forma de a gente fazer é criar alguns testezinhos pra ver se está tudo em ordem. Então, vamos lá!

---

← [Configurando entidades](../m05-banco-de-dados-e-repositories/f333-m05-a03-configurando-entidades.md) · [Testando vídeo repository](../m05-banco-de-dados-e-repositories/f333-m05-a05-testando-video-repository.md) →
