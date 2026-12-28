---
tipo: aula
curso: "Analista de Dados"
disciplina: "Lendo e Escrevendo Arquivos"
modulo: "Copiando e movendo arquivos"
aula: 4
titulo: "DESAFIO – Organizando Arquivos por extensão"
duracao: "11:21"
status: transcrita
conteudo_id: 1223
video_id: "65770c76-4e4d-44da-be68-6d43f7f9ac6e"
temas: []
---

# DESAFIO – Organizando Arquivos por extensão

[Analista de Dados](../../00-analista-de-dados.md) › [Lendo e Escrevendo Arquivos](../da34-lendo-e-escrevendo-arquivos.md) › [Copiando e movendo arquivos](da34-m02-copiando-e-movendo-arquivos.md)

← [Compactando e Descompactando Pastas](../m02-copiando-e-movendo-arquivos/da34-m02-a03-compactando-e-descompactando-pastas.md) · [Quiz – Copiando e movendo arquivos](../m02-copiando-e-movendo-arquivos/da34-m02-a05-quiz-copiando-e-movendo-arquivos.md) →

Material: <https://drive.google.com/file/d/1QCGhG2lBlWlHTtpLn3w_qhp5nNmO6arc/view?usp=sharing>

## Transcrição

**[00:00]** Então pessoal, bem-vindos a mais uma aula, e essa aula será um pequeno desafio, talvez não seja tão pequeno, acho que vai ser nível intermediário. Esse desafio ele consiste na criação de um backup, ou seja, a gente vai pegar vários arquivos que estão totalmente desorganizados dentro de uma pasta, a gente vai organizar eles pelos seus formatos e vai criar um backup, ou seja, um arquivo compactado de todos esses arquivos já organizados. Vou mostrar aqui para vocês um exemplo, aqui dentro dessa pasta arquivos desafio, a gente tem um monte de arquivos, .pdf, .csv, .xlsx, com diversas extensões diferentes, tá? São 50 arquivos que a gente tem aqui dentro. Inclusive ele foi gerado, esses montes de arquivos aqui, foram gerados por este script aqui.

**[00:50]** Então se vocês quiserem depois nos materiais dar uma olhada como a gente criou esse monte de arquivos, podem dar uma olhada aqui por curiosidade. Mas aqui não compete ao que a gente está aprendendo nesse curso, então não vamos nos delongar aqui. O resultado que a gente espera é este, o arquivo aqui já está pronto, não olhem, porque eu quero que vocês tentem fazer, mas quando a gente roda tem um erro. Bom, o resultado esperado que a gente gostaria de ter é este. Então aquela pasta lá que tinha um monte de arquivos desorganizados, agora a gente vai ter as pastas com todos esses arquivos organizados, então pode ver que todos os csvs vão estar dentro da pasta csvs, todos os htmls vão estar dentro da pasta htmls, todos os jsons, pdfs, arquivos .py, .txt, xlsx, então ele organizou todos os arquivos que estavam desorganizados aqui dentro, e ainda criou dentro dessa pasta backups um zip com todos esses arquivos que foram organizados.

**[01:54]** A gente pode até dar uma olhada nesse zip aqui, então vamos abrir ele, abriu aqui na outra tela, pode ver em backups, e pode ver que estão todos aqueles nossos arquivos, os .csv, os htmls, etc, então ele criou um backup de todos esses nossos arquivos organizados. Esse é o desafio, espero que vocês tentem fazer, acredito que a gente consiga resolver isso com todos os ferramentas que a gente aprendeu até agora, e voltamos daqui a um segundinho já com a solução, vamos desenvolvê-la também juntos. Perfeito pessoal, vamos fazer a solução deste desafio. Primeiro a gente começa com a nossa pasta atual, vocês já conhecem bem este código, vamos perto.

**[02:51]** Perfeito, a pasta que a gente vai querer organizar, pasta a organizar, vai ser igual a nossa pasta atual, desculpa, coloquei pasta a organizar, então vai ser a pasta que a gente vai organizar, que é arquivos-desafio. A pasta que a gente vai organizar, vai ser pasta atual, barra, organizada, e a pasta de backups, pasta atual, barra, backups.

**[03:44]** Perfeito? Então, primeira coisa, se a nossa pasta organizada, se ela já existe, a gente vai querer remover ela. Por que a gente vai querer remover ela? Porque a gente vai querer organizar todos os arquivos, pode ser que aqueles arquivos-desafio tenham sido modificados, e já não competem aqueles arquivos que estão dentro da organizada antiga que a gente tinha, então é melhor a gente zerar ela de início. Então, se ela existe, como é que a gente remove ela e já remove tudo que tem dentro dela? A gente usa o chute.removeTree, correto? Desculpa, pasta atual aqui. Que pasta atual não, gente? Pasta organizada.

**[04:37]** Perfeito, pasta organizada, então a gente, primeira coisa, se ela já existir, a gente vai remover e começar do zero. Então, como a gente não vai ter mais essa pasta organizada, a gente vai ter que criar essa pasta organizada. Então, primeira coisa, .mkdir, criamos a pasta organizada, perfeito. Já a pasta backup, a pasta backup em geral a gente não vai querer deletar a pasta backup, porque ela pode ter backups de anos anteriores, mas caso ela não exista, sim, a gente vai querer criá-la. Então, se a pasta backup não existe, aí sim a gente vai querer criar ela.

**[05:25]** Perfeito, pessoal? Então, agora a gente vai fazer um for de todos os arquivos que estão aqui dentro, e a gente vai pegar todos os arquivos mesmo, digamos que tivessem arquivos dentro de outras pastas aqui, e a gente vai pegar todos os arquivos que estão aqui dentro de arquivos-desafio. E para garantir que a gente está pegando todos, como é que a gente faz essa iteração? for arquivo-in pasta-organizar.glob, para pegar tudo dentro é essa barra, perfeito. Começamos a iterar, if arquivo.isfile, para a gente só copiar os arquivos, tem que ter as extensões para a gente organizar por extensões, se-file, agora como é que vai ser o nome da pasta onde a gente vai colocar esse arquivo? Vai depender sempre da extensão dele.

**[06:32]** Então, a pasta organizada com extensão vai ser a pasta organizada, barra, arquivo.suffix, só que aquele suffix vem com ponto alguma coisa, .py, eu quero remover aquele ponto, então como é que a gente pode fazer isso? posso dar um replace, é uma string isso aqui, posso dar um replace, pegar o ponto e substituir por nada, então isso aqui acaba removendo todos os pontos, se essa pasta aqui não existe, então pasta organizada com extensão .exist, se não existe, o que a gente vai ter que fazer? Criar ela, .mkdir, simples assim, e eu vou fazer um subtil .copy, simples, deste arquivo, que aqui vai estar o caminho completo do nosso arquivo que estamos trabalhando agora, para a pasta organizada com extensão, vamos rodar, até vou apagar esse backup antigo que a gente tinha, para ter certeza que está rodando certinho, vou apagar essa organizada que a gente tinha,

**[08:19]** e agora sim vou rodar, perfeito, está aqui a nossa organizada, bem certinho, primeira parte está feita, e agora como é que a gente faz a parte de criação de arquivos? eu fiz aquele backup, não sei se vocês tinham visto anteriormente, mas eu fiz o backup do nome dele com a data de hoje, como é que eu pego a data de hoje? vou utilizar um outro método, um outro módulo da biblioteca padrão, portDateTime, não sei se você conhece, se não conhece não tem problema, então nomeBackup vai ser DateTime.Now, que é o momento atual, então eu posso até, se vocês querem ver isso aqui, está aqui o nosso momento atual, se eu quero transformar isso para uma String, eu aponto, StringFTime, e eu mostro o formato da String que eu quero a partir deste DateTime, então vou querer ano, underline, mês, y é year em inglês, então y é de ano, m month, day de day, de dia, então vamos ver agora como é que vai ficar esse nome.

**[10:00]** O nome do backup, eu estou passando ele para uma string, vamos ver como é que fica, 2023.8.24, perfeito, gostei deste nome. Então vamos lá, a gente já tem o nome do backup. Como é que a gente faz backups? Como é que a gente faz compactação no caso? MakeArchive, então a nossa pasta backup, lembra que a gente já criou, barra o nome do backup, o formato do backup vai ser zip e a pasta que a gente está fazendo o backup é a pasta organizada. Correto? Perfeito, o backup está aqui, o nosso backup, vamos verificar se o backup ficou certinho, vamos ver no explorador de arquivos, backups de hoje, HTML, CSV, aparentemente está tudo certinho.

**[11:05]** Então era isso o nosso desafio, acho que ficou bem legal, espero que vocês tenham gostado, acho que é outro script útil, eu até utilizo scripts de organização de arquivos no meu dia a dia e nos vemos na próxima aula.

---

← [Compactando e Descompactando Pastas](../m02-copiando-e-movendo-arquivos/da34-m02-a03-compactando-e-descompactando-pastas.md) · [Quiz – Copiando e movendo arquivos](../m02-copiando-e-movendo-arquivos/da34-m02-a05-quiz-copiando-e-movendo-arquivos.md) →
