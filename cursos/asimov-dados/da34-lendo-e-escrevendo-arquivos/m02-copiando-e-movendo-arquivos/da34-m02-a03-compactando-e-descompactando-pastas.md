---
tipo: aula
curso: "Analista de Dados"
disciplina: "Lendo e Escrevendo Arquivos"
modulo: "Copiando e movendo arquivos"
aula: 3
titulo: "Compactando e Descompactando Pastas"
duracao: "04:13"
status: transcrita
conteudo_id: 1222
video_id: "efa0ee73-1309-4d64-8329-c1fb38b9dadf"
temas: []
---

# Compactando e Descompactando Pastas

[Analista de Dados](../../00-analista-de-dados.md) › [Lendo e Escrevendo Arquivos](../da34-lendo-e-escrevendo-arquivos.md) › [Copiando e movendo arquivos](da34-m02-copiando-e-movendo-arquivos.md)

← [Copiando, Movendo e Deletando Pastas](../m02-copiando-e-movendo-arquivos/da34-m02-a02-copiando-movendo-e-deletando-pastas.md) · [DESAFIO – Organizando Arquivos por extensão](../m02-copiando-e-movendo-arquivos/da34-m02-a04-desafio-organizando-arquivos-por-extensao.md) →

Material: <https://drive.google.com/file/d/1QCGhG2lBlWlHTtpLn3w_qhp5nNmO6arc/view?usp=sharing>

## Transcrição

**[00:00]** Bem vindos de volta pessoal, nessa aula vai ser bem breve, eu quero só mostrar mais uma função do shutil para compactação e descompactação de pastas e arquivos. Algo bem interessante, a gente pode utilizar em diversos scripts de automação, então vamos ver como é que se faz. É bem simples para compactar arquivos, então digamos que eu tenho uma pasta com diversos arquivos, com diversas outras pastas dentro, eu quero compactá-la para facilitar o envio dela, por exemplo. A gente utiliza métodos de compactação como o zip e algo bem comum em nosso ambiente de trabalho. Como é que a gente faz isso em python utilizando o shutil? Primeiro, adivinhem como começar, com pasta atual, pathfile.parent, tá?

**[00:50]** Então eu vou chamar essa pasta atual, tudo que tem aqui dentro da minha pasta atual, que é o que eu vou querer compactar. Então o nome da pasta que será compactada, eu já vou chamar aqui, a pasta a ser compactada é igual a pasta atual, vai ser essa mesmo que eu vou utilizar. Então o nome de onde eu vou deixar esse arquivo compactado vai ser o nome-arquivo-compactado vai ser pasta-atual-compactado. Então eu vou usar o shutil.make-archive, o nome-arquivo, primeira variável é o nome do arquivo onde ficará toda essa nossa compactação o segundo argumento é o formato de compactação, pode ser zip, tem outro formato de compactação, mas no windows provavelmente a gente vai utilizar o zip e no final a pasta que será compactada, que é a nossa pasta atual, perfeito?

**[02:06]** Então vamos rodar, compactado.zip, tá aqui o nosso arquivo compactado, obviamente a gente não consegue abrir porque o VSCode não consegue ler arquivos compactados Perfeito, muito simples, primeiro passo está feito. E agora como é que a gente descompacta essa pasta? Muito simples também, vamos pegar aqui a nossa pasta atual, aqui agora a gente vai chamar isso aqui de pasta, desculpa Agora o nome do arquivo vai ser, só vou ter que utilizar aqui com o ponto zip para garantir que ele encontre este arquivo compactado E a pasta descompactada vai ser a pasta atual, descompactada, então é para esta pasta que fica dentro da pasta atual, chamada descompactada Que vai ficar o resultado final da nossa descompactação, .unpackarchive, qual arquivo que a gente quer descompactar, nome do arquivo Qual pasta que será a resultante da nossa descompactação, é a pasta descompactada.zip, e zip é o formato de compactação para que o nosso script saiba qual o formato de compactação que foi utilizado

**[03:49]** Vamos rodar, e aqui está a descompactada, e podem ver que todo esse nosso script que a gente tinha anteriormente está dentro dessa descompactada Perfeito gente, bem simples, não tem muito erro, bem fácil E para essa aula era isso, espero que tenham gostado e vamos para a próxima

---

← [Copiando, Movendo e Deletando Pastas](../m02-copiando-e-movendo-arquivos/da34-m02-a02-copiando-movendo-e-deletando-pastas.md) · [DESAFIO – Organizando Arquivos por extensão](../m02-copiando-e-movendo-arquivos/da34-m02-a04-desafio-organizando-arquivos-por-extensao.md) →
