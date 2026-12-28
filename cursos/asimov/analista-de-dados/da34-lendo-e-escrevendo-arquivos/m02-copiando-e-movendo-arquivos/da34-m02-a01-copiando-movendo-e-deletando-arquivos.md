---
tipo: aula
curso: "Analista de Dados"
disciplina: "Lendo e Escrevendo Arquivos"
modulo: "Copiando e movendo arquivos"
aula: 1
titulo: "Copiando, Movendo e Deletando Arquivos"
duracao: "14:12"
status: transcrita
conteudo_id: 1220
video_id: "e6c04a6a-4285-470c-ae54-eefc0591df34"
temas: []
---

# Copiando, Movendo e Deletando Arquivos

[Analista de Dados](../../00-analista-de-dados.md) › [Lendo e Escrevendo Arquivos](../da34-lendo-e-escrevendo-arquivos.md) › [Copiando e movendo arquivos](da34-m02-copiando-e-movendo-arquivos.md)

← [Quiz – Arquivos e caminhos](../m01-arquivos-e-caminhos/da34-m01-a09-quiz-arquivos-e-caminhos.md) · [Copiando, Movendo e Deletando Pastas](../m02-copiando-e-movendo-arquivos/da34-m02-a02-copiando-movendo-e-deletando-pastas.md) →

Material: <https://drive.google.com/file/d/1QCGhG2lBlWlHTtpLn3w_qhp5nNmO6arc/view?usp=sharing>

## Transcrição

**[00:00]** Então bem-vindos a mais uma aula do nosso curso, agora eu acredito que vocês já tenham dominado toda a parte de caminhos, construção de caminhos, como se movimentar dentro dos diretórios do seu computador. E agora nós vamos começar com a parte de movimentação de arquivos e diretórios dentro dos diretórios do nosso disco, ou seja, que estamos com um arquivo dentro de uma pasta. Como é que fazemos para movimentá-lo para outra pasta? Como é que nós criamos cópias desses arquivos? Como é que nós deletamos esses arquivos? Como é que nós criamos diretórios novos? Esse tipo de funções agora a gente vai começar a desvendar nessa parte do curso. Então já vamos para o nosso código. Primeiro passo, como é que a gente faz para criar a cópia de um arquivo?

**[00:45]** Para criar cópia de arquivos tem duas bibliotecas principais em Python. Tanto o módulo OS, a gente pode fazer através do módulo OS, que é o módulo base do Python, e também com o módulo SHUTIL, que a gente chama de SHUTIL. O módulo SHUTIL é construído sobre o módulo OS, então por debaixo das funções que o SHUTIL utiliza, ele está utilizando também o módulo OS. Só que ele permite algumas facilidades para o usuário, ele evita alguns erros no momento de copiar e movimentar arquivos. E por isso, pela facilidade e porque é um modo mais eficiente e consistente de copiar e movimentar arquivos, por isso a gente vai utilizar o SHUTIL.

**[01:35]** Primeira coisa, como é que a gente copia um arquivo? Eu tenho aqui 3 pastas, destino 1, destino 2, destino 3, e eu tenho um arquivo de texto, texto.txt. Eu vou querer copiar esse arquivo aqui para dentro da pasta destino 1. Vocês podem ver que essa pasta agora está vazia. Para isso, primeiro, a gente já tem importado aqui o nosso texto livre, que a gente sempre utiliza, e o SHUTIL, que é o módulo que a gente vai começar a utilizar para movimentar arquivos e copiá-los. Primeiro, a primeira coisa sempre vai ser onde nós estamos. Nós estamos nessa pasta atual, como eu vou chamar, e como a gente pega a pasta atual, a gente já viu nas aulas anteriores, file.parent.

**[02:26]** Assim a gente não vai ter erro. Agora a gente garante que a gente está na pasta atual. Qual é o caminho para o arquivo que a gente quer movimentar? caminho arquivo igual pasta atual, e a gente adiciona o texto.txt. Então agora a gente já tem o caminho do arquivo. E qual é o caminho do arquivo destino? Ou seja, como é que esse arquivo, quando copiado, vai se chamar? Onde é que ele vai estar? Tudo isso tem que estar presente dentro do caminho do arquivo em seu destino. caminho arquivo destino vai ser igual pasta atual, então eu vou colocar ela dentro do destino1, e aqui eu posso dar o nome que eu quero, posso dar o mesmo nome, por exemplo, mas poderia modificar esse nome já na cópia.

**[03:33]** Perfeito? Então, tudo parte da pasta atual, de onde eu estou, qual é o arquivo que eu vou querer copiar? É este, e para onde eu vou querer levar? Para dentro da pasta destino1, e o nome dele vai se chamar também texto.txt Então eu vou utilizar o if2.copyfile, file em inglês é arquivo, então é cópia de arquivo. Qual arquivo? Caminho arquivo, para onde ele vai? Caminho arquivo destino. Vamos rodar, não apresenta nada, mas está aqui, copiado o nosso texto.txt, perfeito, simples, fácil, não tem erro, aqui está resolvido.

**[04:27]** Só que agora a gente vai ver que o tutu te dá mais duas formas de copiar arquivo, uma é através do método copy e outra através do copy2, quais são as diferenças disso? Quando a gente utiliza o copyfile, essa cópia, esse arquivo novo, ele não copia as permissões do arquivo original, por exemplo, se esse arquivo só poderia ser aberto por administradores, no caso eu sou um administrador, esse arquivo final não teria as mesmas permissões, as permissões poderiam mudar completamente. Em geral nós não queremos isso, nós queremos manter a permissão do arquivo original, claro vai depender do uso, mas então como é que a gente faz para fazer uma cópia e mantendo as permissões desse arquivo?

**[05:14]** Vamos pegar a mesma coisa que a gente tinha feito anteriormente, e vai utilizar o método copy, só que o método copy tem uma pequena diferença, ao invés de a gente utilizar o caminho do arquivo com o nome completo de onde ele vai ficar, a gente vai só mostrar pra ele qual pasta a gente quer copiar. Então caminho, vou chamar aqui de pasta, pasta destino, então a gente vai dizer, queremos movimentar este arquivo aqui, texto.txt, para dentro da pasta destino2, vou mostrar pra vocês antes que a pasta destino2 está vazia, e agora vou rodar o código.

**[06:02]** E tá aqui, texto.txt, desculpa, dentro da pasta destino2, bem fácil, bem simples, não tem mistério, novamente. E mais a última forma de copiar que o tutorial permite é através do copy2, e qual é a diferença do copy2? Quando a gente utiliza o copy2 também são copiados além do arquivo os metadados deste arquivo, o que são os metadados? Eles são aqueles dados de, por exemplo, criação, o arquivo foi criado em tal momento, o usuário que criou aquele arquivo, e uma série de outros metadados que às vezes podem ser relevantes e às vezes não.

**[06:52]** Em geral eu utilizo o copy, não copio os metadados, até pra mostrar que este é um arquivo novo, não é o arquivo original que eu tinha criado da primeira vez, ele já é uma cópia do arquivo original, por isso eu sempre acabo em geral substituindo os metadados, que é o que o copy faz. Mas caso eu queira copiar um arquivo e manter os metadados originais, então eu utilizo o copy2 que funciona da mesma forma que o copy1, vou utilizar o copy2 para o destino3, e vocês vão ver que surgiu o .txt no destino3, então as 3 formas de copiar arquivos com o tutorial eu em geral utilizo o .copy Perfeito, eu vou limpar os arquivos que eu tinha copiado, vou excluir, vou excluir e vou excluir, e agora a gente vai ver como a gente movimenta os arquivos, a gente não quer mais copiar esse arquivo, a gente só quer levar ele pra dentro de uma das pastas, como se fosse assim, por exemplo aqui eu estou movimentando esse texto .txt pra dentro do destino1 E agora como é que a gente faz isso em Python? A gente vai de novo utilizar o sutil, só que agora o sutil move, ou move de movimentação, vamos pegar aquele código que a gente já tinha anteriormente, pasta atual pathfile.parent, aqui está o caminho para o nosso arquivo, pasta atual barra texto .txt, agora vamos movimentá-lo para a destino1

**[08:34]** Como é que a gente faz isso? sutil.move caminho do arquivo para caminho pasta destino Perfeito, vocês podem ver que sumiu aqui o texto .txt e ele foi parar dentro da destino1, e um detalhe que eu queria comentar é que o move, esse método ele permite utilizar tanto como a gente utilizou agora a pasta destino, como também o nome de arquivo destino Então eu poderia dizer que eu quero movimentar ele para a pasta 2, vou trazer o texto .txt de volta, eu posso utilizar o caminho do arquivo destino, nome completo do arquivo que vai ficar no seu destino, de novo ele se movimentou Então pode utilizar tanto de uma ou de outra forma, acredito que é mais fácil seja dando o caminho da pasta destino, perfeito gente? Então vamos lá, a próxima coisa que a gente vai aprender é deletar arquivos, e para isso a gente vai utilizar um outro módulo, o OS, o famoso OS, a gente já utilizou algumas vezes Vamos copiar o arquivo para destino 3 e depois apagar o original.

**[10:30]** Vamos lá, já tenho meus imports todos aqui em cima. Então, o caminho do arquivo é o .txt. E agora a gente vai levar isso, caminho, arquivo, destino, igual a pasta atual, barra, destino 3, barra, texto, .txt.

**[11:36]** Perfeito, então a primeira coisa que a gente falou que a gente vai fazer é copiar. Posso usar qualquer um dos métodos que eu falei antes. Vamos usar o copyfile. Caminho, arquivo, destino. Então vamos rodar aqui e a gente vai ver, perfeito, está copiado. Agora, já copiamos, vou até comentar aqui, não precisa mais. Agora, como é que se deleta esse arquivo que a gente acabou de criar? Ou vamos deletar o original? É com os.remove.

**[12:23]** E o caminho do arquivo original. Vamos rodar isso, a gente já comentou a parte de cópia, então não vai mais copiar isso aqui, vamos ver. Sumiu o nosso arquivo. Bem fácil, olha esse .remove. O que acontece se a gente roda ele de novo e não tem mais o arquivo? Olha, viu que deu um erro. Ele chamou um erro e disse que não conseguiu rodar essa função porque o sistema não pôde encontrar o arquivo especificado. Então, nesses casos, é sempre interessante a gente fazer uma proteção para que esse tipo de erro não ocorra. Então a gente poderia fazer assim, caminho, arquivo, ponto, existe.

**[13:10]** Então, se o arquivo existe, a gente faz um s.remove. E podem ver que agora não gerou nenhum erro, porque ele viu que o arquivo já tinha sido deletado, então ele não rodou essa função s.remove. Se o arquivo existisse, esse caminho, arquivo, ponto, existe, daria true, ele entraria dentro desse if e rodaria o s.remove e removeria o arquivo. Então é sempre importante quando a gente for lidar com criação, com remoção de arquivos, por exemplo, cópia de um arquivo, para evitar erros, a gente tem que conferir se de fato esse arquivo que a gente está copiando, esse arquivo que a gente está deletando, realmente existe, senão vai acarretar em algum erro no nosso script e ele pode crashar. Por isso que a gente falou que é importante essas funções, estudaismaster.exists, .isdir, .isfile, porque eles vão fazer várias verificações que evitam erros depois no nosso script.

**[14:07]** E para essa aula é isso pessoal, nos vemos na próxima aula.

---

← [Quiz – Arquivos e caminhos](../m01-arquivos-e-caminhos/da34-m01-a09-quiz-arquivos-e-caminhos.md) · [Copiando, Movendo e Deletando Pastas](../m02-copiando-e-movendo-arquivos/da34-m02-a02-copiando-movendo-e-deletando-pastas.md) →
