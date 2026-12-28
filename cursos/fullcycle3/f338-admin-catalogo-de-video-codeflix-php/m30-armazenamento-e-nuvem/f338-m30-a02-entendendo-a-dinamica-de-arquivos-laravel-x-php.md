---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Armazenamento e nuvem"
aula: 2
titulo: "Entendendo a dinâmica de arquivos laravel x php"
duracao: "04:10"
status: transcrita
conteudo_id: 9004
video_id: "95c51c84-f818-4572-bb40-f8306add4768"
temas: []
---

# Entendendo a dinâmica de arquivos laravel x php

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Armazenamento e nuvem](f338-m30-armazenamento-e-nuvem.md)

← [Boas vindas ao módulo de armazenamento de arquivos e google cloud storage](../m30-armazenamento-e-nuvem/f338-m30-a01-boas-vindas-ao-modulo-de-armazenamento-de.md) · [Converter files para uploadfile do laravel](../m30-armazenamento-e-nuvem/f338-m30-a03-converter-files-para-uploadfile-do-laravel.md) →

## Transcrição

**[00:00]** Então, o que a gente vai fazer agora? Nós vamos fazer a nossa implementação, a implementação real, onde nós vamos agora fazer a upload de arquivos, lembrando que por hora a gente vai fazer essa upload local, diretamente na nossa aplicação, também pra depois trabalhar com testes, armazenar local, e a gente vai fazer já, neste módulo aqui também, toda a questão pra upload do arquivo em nuvem, utilizando no caso, a nuvem da Google, utilizando o serviço da Google Cloud Service, no caso, a Google Cloud Storage. Então é isso aí, e bora lá. Vamos só ver o que a gente tem, nós já temos aqui toda aquela questão do bind, onde nós temos o nosso serviço, está dentro de app, serviços, temos aqui dentro de storage, nosso file storage, ele já implementa a interface file storage, que precisa ter os dois métricas, no caso, o store e o delete, um obviamente vai armazenar o arquivo, fazer o upload dele, e o outro vai fazer o delete. Lembrando que, é importante ressaltar, como esse arquivo aqui não chega pra gente diretamente lá do controller do larvel, por exemplo, o controller do larvel. Se esse arquivo lá do controller do larvel, você poderia pegar, por exemplo, o próprio request file, e ter um arquivo nativo do larvel ali, que é um tipo específico que o larvel utiliza pra trabalhar com arquivo. Mas a gente não tem esse benefício, por quê? Porque trabalhou com arquitetura limpa, a gente manda esse cara lá pro nosso use case, o use case sobra isso pro domínio, o domínio valida, tudo certinho, tudo bonitinho, devolve isso pra gente, tá tudo certo. Então, eu não posso trabalhar com um tipo específico do larvel, então logo, o que chega aqui pra mim, é um tipo específico do PHP. Então, que tipo específico é esse? Vou abrir aqui pra mostrar. A gente vai trabalhar com esse tipo aqui, não necessariamente precisa usar o files, porque quando você trabalha com esse tipo de variável aqui, com get, com push, com files, a gente abre portas de segurança, ou seja, você abre brechas de segurança,

**[01:42]** não é isso que eu quero, embora a gente vai validar, vai tá tudo bonitinho, nunca é interessante trabalhar diretamente com files, por exemplo, eu faço files e pego lá um arquivo com nome de foto, vídeo, é perigoso isso, embora a gente possa validar todos os requests, mas é bom evitar, é bom evitar, não vai ter problema, mas tudo que dá pra gente evitar, a gente evita. Mas o grande ponto desse cara daqui, que eu quero mostrar aqui abaixo, na própria documentação real do PHP sobre files, é que eu quero mostrar aqui o que ele retorna pra gente, deixa eu achar aqui algum exemplo, aqui ó, o que nós temos. Então quando você lida com files, você tem o nome do arquivo, aí pega o nome e a extensão, você tem o tipo, que é o MIME type dele, no caso o image, o jpeg, no nosso caso esse vídeo, o mp4, o caminho temporário, isso que é bem importante, porque quando você, o usuário vai lá e seleciona um arquivo no browser, ele armazena isso em um lugar temporário na máquina, no caso aqui no nosso caso é um docker, uma máquina que tá rodando em cima de containers docker, dentro de um linux, enfim, ele armazena isso temporariamente lá, então a gente vai precisar disso, pra depois pegar esse arquivo temporário e mover pra dentro do diretório do Laravel, pra depois a gente mover isso pra nuvem, temos o error, pra indicar se tem algum erro ou não durante o processo, e temos o size, então essas informações são bem importantes, e grava elas. Eu só queria mostrar porque a gente tem essas informações e elas que eu preciso. Então, vamos ver se funciona nessa dinâmica. Só pra conferir também outra coisa, antes de mostrar como a gente vai fazer toda a conversão e etc.

**[03:15]** Nós temos aqui também, dentro de providers, nós temos aqui o nosso CleanXRsProvider, e a gente já tá fazendo o bind. O confessor realmente fez isso, tá aqui ó, o nosso bind, inclusive com singleton, então eu tô falando que a gente já tá na interface. FireStorageInterface, não vou utilizar ela, e sim a nossa classe concreta, que é a nossa FireStorage, então a gente já trabalhou aí com a segregação de interface, então a gente tem a interface, mas eu não vou utilizar ela, vou utilizar a interface. Então, em todo lugar, a gente já tá numa interface e não na classe real. Perfeito. Então, já tá bem encaminhado aqui pra gente, e é isso que a gente precisa. Então, tem que entender esses pontos, então veja que aqui tá bem documentado também, falando que eu vou receber um files, vai ser um tipo específico, um único arquivo, e é isso. Então, por ora, entenda essa dinâmica, e na próxima aula a gente já começa a enfiar a mão na massa aqui e fazer acontecer. Então, até aqui, e bora pra nossa próxima aula.

---

← [Boas vindas ao módulo de armazenamento de arquivos e google cloud storage](../m30-armazenamento-e-nuvem/f338-m30-a01-boas-vindas-ao-modulo-de-armazenamento-de.md) · [Converter files para uploadfile do laravel](../m30-armazenamento-e-nuvem/f338-m30-a03-converter-files-para-uploadfile-do-laravel.md) →
