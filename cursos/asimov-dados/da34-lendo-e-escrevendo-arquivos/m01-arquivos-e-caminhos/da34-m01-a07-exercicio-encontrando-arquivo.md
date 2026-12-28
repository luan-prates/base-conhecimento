---
tipo: aula
curso: "Analista de Dados"
disciplina: "Lendo e Escrevendo Arquivos"
modulo: "Arquivos e caminhos"
aula: 7
titulo: "EXERCÍCIO – Encontrando arquivo"
duracao: "06:06"
status: transcrita
conteudo_id: 1218
video_id: "c6efc9ce-b2a2-433a-8591-4a752dbb634e"
temas: []
---

# EXERCÍCIO – Encontrando arquivo

[Analista de Dados](../../00-analista-de-dados.md) › [Lendo e Escrevendo Arquivos](../da34-lendo-e-escrevendo-arquivos.md) › [Arquivos e caminhos](da34-m01-arquivos-e-caminhos.md)

← [Retornando Conteúdos de uma Pasta](../m01-arquivos-e-caminhos/da34-m01-a06-retornando-conteudos-de-uma-pasta.md) · [DESAFIO – Tamanho de uma pasta](../m01-arquivos-e-caminhos/da34-m01-a08-desafio-tamanho-de-uma-pasta.md) →

Material: <https://drive.google.com/file/d/1QCGhG2lBlWlHTtpLn3w_qhp5nNmO6arc/view?usp=sharing>

## Transcrição

**[00:00]** Então pessoal, bem-vindos de volta. E nessa aula a gente vai fazer um exercício rápido, mas já para ir utilizando um pouco das coisas que a gente está aprendendo para reforçar o aprendizado. Espero que vocês vão fazendo juntos, não precisamos se sentir desafiados quanto a isso, porque na próxima aula sim, vai ser um desafio bem interessante também. Então, nesse exercício, o que a gente vai querer fazer? A gente vai querer encontrar um arquivo que está dentro da pasta home do nosso usuário. Sabe aquele arquivo que a gente nunca encontra, nunca sabe onde é que está, perde e depois quer encontrar e não sabe se está no download, document, onde é que a gente colocou. Então é isso que a gente vai tentar resolver com o script simples em python. Então, a gente vai procurar isso dentro da pasta home.

**[00:45]** Então, o caminho vai ser o path.home Certo? Então a gente vai ter que iterar sobre tudo que tem dentro dessa pasta home. Como é que a gente faz isso? A gente utiliza o nosso glob. caminho.glob Vocês lembram que a gente pode utilizar um asterisco, mas dessa forma a gente encontra apenas os arquivos que estão dentro da home.

**[01:31]** Exatamente na pasta home, e não encontra os arquivos que estão dentro de outras pastas que podem estar dentro da home. Então, e para encontrar o arquivo em todas as pastas a seguinte, a gente tem que utilizar dois asteriscos, barra. Perfeito. Agora, estamos passando, a gente vai ver se isso é um arquivo ou não. Porque o que a gente está procurando? A gente está procurando um arquivo neste caso, a gente não está procurando pastas. Então, if arquivo.isFile Agora a gente verificou se é um arquivo ou não, e não é uma pasta, tem que ser um arquivo.

**[02:26]** Agora a gente vai querer saber se o arquivo if arquivo.name="o nome do arquivo que eu quero, digamos que eu quero encontrar esse arquivo primeira pasta Eu quero encontrar esse arquivo primeira pasta.txt Então eu vou printar todo o caminho absoluto, porque aqui o glob retorna sempre os caminhos absolutos, então vai retornar todo o caminho absoluto.

**[03:15]** Vamos ver se isso funciona. E ele é um pouco demorado, porque ele está todos os arquivos e todas as pastas que estão dentro do home, pode demorar um tempinho. E está aqui, ele encontrou, dentro do arquivo, caminhos, primeira pasta, encontramos nosso arquivo primeira pasta. Digamos que a gente não quer passar a extensão, porque a gente não sabe qual é a extensão. Então a gente poderia fazer assim. Steam, vocês devem lembrar disso. arquivo primeira pasta, vamos lá.

**[04:03]** Vai demorar uns segundinhos novamente. Perfeito, está aqui. Agora vamos transformar isso em uma função mais genérica para receber argumentos diferentes. def encontraArquivo, e a gente vai passar o caminho que a gente quer procurar e o nome do arquivo. Perfeito, a gente vai colocar essa nossa função. Aqui ele substituiu o nome do arquivo. E agora a gente pode colocar caminhos diferentes, então vou fazer o encontraArquivo, mas agora vou só utilizar o meu cwd.

**[04:59]** Então agora vou pedir para ele buscar dentro do cwd, current working directory, o nome do arquivo vai ser, vamos ver o nome dos arquivos que a gente tem aqui. arquivo1.txt, então vou colocar o arquivo1. Está aqui, encontrou o arquivo1. Claro que é bem mais rápido, porque o nosso cwd tem muito menos arquivos e pastas em comparação a nossa home. Mas eu posso passar aqui o arquivo2. E assim por diante ele achou o caminho absoluto de todos. Essa é uma funçãozinha bem simples, mas pode ser bem útil, inclusive eu utilizo ela às vezes quando estou procurando algum arquivo. E espero que vocês também vejam utilidade nela.

**[05:47]** Então é isso, um exercício simples, espero que vocês estejam praticando, espero que vocês explorem essa função e consigam criar mais coisas além dela. Na próxima aula vai ser um desafio, então vai ser um pouquinho mais difícil, mas vai ser nessa mesma base. Espero que vocês estejam gostando e nos vemos na próxima aula.

---

← [Retornando Conteúdos de uma Pasta](../m01-arquivos-e-caminhos/da34-m01-a06-retornando-conteudos-de-uma-pasta.md) · [DESAFIO – Tamanho de uma pasta](../m01-arquivos-e-caminhos/da34-m01-a08-desafio-tamanho-de-uma-pasta.md) →
