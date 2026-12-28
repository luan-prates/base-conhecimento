---
tipo: aula
curso: "Analista de Dados"
disciplina: "Lendo e Escrevendo Arquivos"
modulo: "Copiando e movendo arquivos"
aula: 2
titulo: "Copiando, Movendo e Deletando Pastas"
duracao: "09:34"
status: transcrita
conteudo_id: 1221
video_id: "8245901b-a089-47b0-bbfe-d5b7d120e832"
temas: []
---

# Copiando, Movendo e Deletando Pastas

[Analista de Dados](../../00-analista-de-dados.md) › [Lendo e Escrevendo Arquivos](../da34-lendo-e-escrevendo-arquivos.md) › [Copiando e movendo arquivos](da34-m02-copiando-e-movendo-arquivos.md)

← [Copiando, Movendo e Deletando Arquivos](../m02-copiando-e-movendo-arquivos/da34-m02-a01-copiando-movendo-e-deletando-arquivos.md) · [Compactando e Descompactando Pastas](../m02-copiando-e-movendo-arquivos/da34-m02-a03-compactando-e-descompactando-pastas.md) →

Material: <https://drive.google.com/file/d/1QCGhG2lBlWlHTtpLn3w_qhp5nNmO6arc/view?usp=sharing>

## Transcrição

**[00:00]** Então, meus caros, bem-vindos a mais uma aula. E agora a gente vai tratar de alguns métodos, todos do pathlib e do shutil para movimentação de pastas, criação de pastas e deletar pastas. Então vamos para o código. Primeiro passo, digamos que a gente queira criar uma pasta nova. Vou só deixar os imports do shutil aqui. Perfeito. Acredito que são esses dois módulos que nós vamos utilizar nessa aula. Primeiro passo, obviamente, pasta atual com path do file. Acho que isso a gente não erra mais. Tenho 3 pastas aqui já, destino 1, destino 2 e destino 3.

**[00:46]** Vamos dizer que eu quero criar a destino 4. Então, caminho, essa variável de caminho, pasta, destino. É sempre importante a gente colocar nomes de variáveis que façam sentido, que digam para que essa variável existe. Porque facilita o código, facilita a leitura do código, facilita se outra pessoa for utilizar seu código e criar a partir dele. Então, pasta atual, destino 4. A gente quer criar a pasta destino 4 dentro da nossa pasta atual, que é onde está o nosso arquivo, nosso script que a gente está mexendo agora, que é o 10, copiando e movendo pastas.

**[01:31]** Vamos lá? Bem simples, caminho, pasta, destino.mkdir. mkdir vem de make, make em inglês é fazer. Então, fazer pasta, fazer diretório, que são similares. Vamos rodar. Opa, falei que a gente esqueceu aqui de dar o ponto parent. Eu falei que a gente não errava mais aqui, acabei de errar. Perfeito. Está criado o nosso destino 4. Show? Simples assim. O que acontece se eu rodo de novo esse script e tento criar de novo a pasta destino 4 sendo que ela já existe? Olha, ele retorna um erro. Não possível criar arquivo já existente.

**[02:17]** Como é que a gente faz para não criar esse erro? Para que o Python não grite esse erro caso já exista a pasta que a gente está tentando criar? É bem simples, eu posso utilizar exist="true". Agora vocês podem ver que não tem o erro. Quando eu coloco a flag exist="true", ele fala assim, se ele encontra já essa pasta, ele não faz nada. Se ele não encontra, ele a cria. Então aqui ele pode remover. E vocês vão ver que se eu rodar de novo, criou. Agora rodei de novo, não vai dar mais erro. Então depende, se alguns scripts a gente quer que de fato ele dê erro quando ele tenta criar uma pasta que já está criada e para mostrar ao usuário que estamos fazendo algo errado.

**[03:12]** E às vezes a gente só quer garantir que aquela pasta exista, então a gente coloca o exist="true". E agora, próximo passo. O que a gente vai tentar fazer aqui? A gente vai tentar criar uma pasta, a gente vai criar uma pasta destino 5 e dentro dela já criar a destino 5,1. Vamos fazer assim. Então a gente vai tentar criar uma pasta dentro de uma outra pasta, só que essa pasta não existe. Então dentro da destino 5, que não existe, a gente vai tentar criar a pasta 5,1. O que será que vai acontecer se a gente tentar rodar o mkdir? Ele retornou um erro.

**[03:59]** Retornou um erro porque a destino 5 não existe. Mas se a gente quer criar todas as pastas de uma vez, a gente não se importa de que no momento que a gente vai criar a pasta 51 já crie a pasta 5 Então a gente pode utilizar outra flag do método mkdir, que é parent="true". Quando eu rodo com parent="true", olha o que ele faz. Ele já cria a destino 5 e cria a destino 5,1 dentro da destino 5. Então facilita caso eu queira criar uma lista, uma sucessão de pastas. Então um caminho com várias pastas dentro. Isso também vai depender do que o usuário quer. Às vezes ele quer garantir que o código dele não faça isso, não crie várias pastas de uma vez só.

**[04:47]** Porque essas pastas já deveriam estar criadas anteriormente. Mas às vezes ele quer que crie já diversas pastas, todas as pastas necessárias para criar esse destino final dele. Depende do que o usuário vai querer, mas essa flag também pode ser bastante utilizada. Agora, como é que a gente faz para copiar pastas? A gente já falou antes de como copiar arquivos e agora vamos querer copiar uma pasta. Então digamos que a gente queira copiar essa pasta 5 para dentro da pasta destino 1. Então é isso que a gente vai fazer. Primeiro, pasta atual, naturalmente. Eu posso usar para isso o método shootChill.

**[05:34]** ShootChill tem uma função copyTree que copia toda a pasta e tudo que tem dentro dela para uma outra pasta que for de meu interesse. Então eu vou dar shootChill.copyTree Vou copiar a pasta destino 5. Estou copiando, não estou movendo. Destino 5 para dentro da destino 1. Vou colocar dentro da destino 5. Então o que ele está fazendo? Está pegando tudo que tem dentro da destino 5 e levando para a destino 1 e destino 5. Colocando dentro dessa destino 5.

**[06:21]** E está aqui. Destino 1, agora dentro da destino 1 tem a destino 5 e destino 51 que é o que tinha dentro da destino 5. Copiei todas as pastas, se tivesse arquivos dentro dela também seriam copiados juntos. E é assim que a gente copia pastas e seus conteúdos. Agora vamos começar a deletar pastas. Outra função que pode ser importante e que a gente pode utilizar bastante. Vamos começar deletando esta pasta destino 51. Não queremos mais ela. Então vamos utilizar, vamos voltar agora para o path. Isso aqui é uma variável de path.

**[07:07]** Então a pasta que a gente quer remover. Remover vai ser esta pasta atual, barra, destino 5, barra, destino 51. Como é que a gente desce? remove.rmg, remove diretório. Rodamos. Sumiu aqui a pasta 51, não tem mais pasta 51 dentro da destino 5. Tá bom gente? Agora digamos que eu vou tentar com essa mesma função deletar a pasta destino 1.

**[07:55]** Vamos ver o que acontece. Isso aqui eu já vou comentar. Vamos tentar deletar a destino 1. Opa, erro. Deu um erro aqui. E esse erro é esperado, porque esse método removeDir, ele só deleta pastas vazias. Isso é bem importante. Então a gente tem duas opções. Uma, a gente pode deletar primeiro todos os arquivos dentro da pasta para depois utilizar o removeDir. Ou a gente pode utilizar outro método do chuteu para remover pastas com conteúdos dentro.

**[08:46]** Então isso aqui não vai funcionar. A gente vai usar o removeTree. chuteu.removeTree E a gente vai querer remover a destino 1. Isso aqui eu vou deletar porque isso não funciona. Eu vou tentar remover a destino 1. Pronto, sumiu aqui a destino 1, vocês podem ver. RemoveTree então, ele deleta pastas que tem conteúdos, tem pastas dentro ou outros arquivos. Já o removeDir, ele só remove pastas vazias. E por hoje é isso pessoal, espero que tenham gostado dessa aula e nos vemos na próxima.

---

← [Copiando, Movendo e Deletando Arquivos](../m02-copiando-e-movendo-arquivos/da34-m02-a01-copiando-movendo-e-deletando-arquivos.md) · [Compactando e Descompactando Pastas](../m02-copiando-e-movendo-arquivos/da34-m02-a03-compactando-e-descompactando-pastas.md) →
