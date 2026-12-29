---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Avançando em imagens Docker com Dockerfile"
aula: 6
titulo: "COPY"
duracao: "03:21"
status: transcrita
conteudo_id: 489
video_id: "7f47c57d-15cd-41a5-81c9-a610fc50c7ce"
temas: []
---

# COPY

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Avançando em imagens Docker com Dockerfile](dp05-m09-avancando-em-imagens-docker-com.md)

← [WORKDIR](../m09-avancando-em-imagens-docker-com/dp05-m09-a05-workdir.md) · [ADD](../m09-avancando-em-imagens-docker-com/dp05-m09-a07-add.md) →

## Transcrição

**[00:00]** Um outro que você vai utilizar bastante na hora de construir a sua imagem é o copy. O que o copy faz? Ele faz a cópia de arquivos que estão na sua máquina e coloca lá dentro da imagem. Igual a gente fez na construção da nossa imagem utilizando o Docker commit. Lá no container eu fiz o Docker container copy. Aqui é muito parecido. Só que aí eu vou estar pegando do meu diretório e colocando lá dentro da minha imagem é importante que o arquivo que você quer fazer a cópia ele esteja naquele diretório que você utilizou como contexto você não pode colocar ali para ele fazer a cópia de um arquivo que não está nesse diretório, já que esse é o diretório que você envia para o Docker Dimon para ele fazer ali a construção da imagem.

**[00:50]** Então, isso é um ponto muito importante. Tudo que você vai copiar vai ter que estar ali dentro do diretório, claro, utilizando o copy. Então, aqui, por exemplo, eu posso ver aqui, deixa eu criar aqui um arquivo vou botar aqui um arquivo.txt um arquivo de teste inclusive vou botar aqui arquivo de teste dessa forma e aí eu vou fazer aqui o copy pegando o arquivo.txt e colocando aqui no meu diretório como arquivo .txt. Eu posso colocar só isso aqui, né? Posso colocar aqui dessa forma que aí vai botar onde? Dentro do barra app, já que o barra app é o meu workdir.

**[01:38]** Então, eu posso agora executar aqui novamente o build. Ele vai fazer a construção, utilizar o cache né de todos os comandos que eu já tinha e adicionou aqui o copy e se eu adicionar agora o melhor se eu executar agora um container a lá e executou e se eu der um ls tá lá ó o arquivo.txt se eu pegar aqui um cat, olha lá, arquivo de teste então eu peguei um arquivo que tava no meu diretório e coloquei lá dentro da imagem e por conta disso eu tenho ele aqui no meu container então o copy ele faz exatamente isso ele faz a cópia de arquivos que estão na sua máquina e colocam dentro da imagem eu posso também junto no processo aqui de cópia adicionar aqui é inclusive olha que legal ele mostra que o autocomplete eu posso botar aqui ó o ch-own eu posso colocar um usuário aqui foi criado né quem é o proprietário, o usuário proprietário desse arquivo e também o grupo que pertence a esse arquivo.

**[02:48]** Além disso, além do chown, eu posso também colocar o chmod para poder colocar as permissões de escrita, leitura, execução. Então é bem legal você especificar aqui o ch-own e o ch-mod também quando você vai fazer a cópia de um arquivo certo se você não colocar aqui beleza ele vai pegar o padrão o proprietário vai ser o usuário corrente aqui na execução no caso aqui o root

---

← [WORKDIR](../m09-avancando-em-imagens-docker-com/dp05-m09-a05-workdir.md) · [ADD](../m09-avancando-em-imagens-docker-com/dp05-m09-a07-add.md) →
