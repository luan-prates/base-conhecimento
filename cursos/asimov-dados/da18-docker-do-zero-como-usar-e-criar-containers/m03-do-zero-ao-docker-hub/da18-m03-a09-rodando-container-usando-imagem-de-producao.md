---
tipo: aula
curso: "Analista de Dados"
disciplina: "Docker do Zero: como usar e criar containers rodando Python"
modulo: "Do Zero ao Docker Hub"
aula: 9
titulo: "Rodando Container usando Imagem de Produção"
duracao: "06:45"
status: transcrita
conteudo_id: 66060
video_id: "473a8652-0706-4a06-b83e-5980dda5a93d"
temas: []
---

# Rodando Container usando Imagem de Produção

[Analista de Dados](../../00-analista-de-dados.md) › [Docker do Zero: como usar e criar containers rodando Python](../da18-docker-do-zero-como-usar-e-criar-containers.md) › [Do Zero ao Docker Hub](da18-m03-do-zero-ao-docker-hub.md)

← [Construindo Imagem para Produção](../m03-do-zero-ao-docker-hub/da18-m03-a08-construindo-imagem-para-producao.md) · [Upload de Imagem para Docker Hub](../m03-do-zero-ao-docker-hub/da18-m03-a10-upload-de-imagem-para-docker-hub.md) →

Material: <https://drive.google.com/file/d/1nhYUu4uW5O0axmXXjOQ6Rg3A0m42Ikt5/view>

## Transcrição

**[00:00]** Olá, tudo bem? Muito bem-vindos a nossa aula aqui sobre docker. Na aula passada a gente construiu uma imagem. O comando utilizado tinha sido docker build "-t loja1.0 --" tagreproduction." Então aqui eu estou dizendo que eu estou construindo com docker build, dando um tag, um nome da imagem com tag 1.0 para a versão. E o alvo é production, diretório atual, ponto. Eu não lembro se eu apaguei essa imagem, então eu vou acabar reconstruindo aqui, tá? Parece que estava ok. Docker images, apareceu aqui loja, a imagem, 1.0, ótimo. Vou limpar a tela e vou colocar para rodar. Mas antes, como tem um volume gerenciado pelo docker que a gente vai utilizar, que vai montar na pasta barra data, a primeira coisa que tem que fazer, é muito importante, é criar o volume.

**[00:54]** Quando a gente for tratar em outro curso que a gente vai fazer, especificamente para um projeto ou curso para o devcontainer, desculpa, para o devcontainer não, para o docker compose, esse tipo de coisa que a gente está fazendo meio que manualmente, vai estar em um script específico para compose. Mas por enquanto a gente está fazendo uma coisa mais manual para entender como o docker funciona. Então vamos criar um volume, docker volume, create e o nome do volume. Eu vou chamar de data mesmo, você pode dar o nome que você quiser. Aí docker volume ls, beleza, apareceu o nosso volume local, ótimo. E agora eu posso colocar para rodar, então docker run para rodar, menos d para background, eu vou colocar o nome que às vezes eu esqueço, vou chamar de loja1, o volume, menos v para volume, o volume que eu vou colocar vai ser o volume data e o local onde ele vai montar dentro do container no barra data.

**[01:51]** E o nome agora da imagem, loja1.0, ok, vamos rodar. Se eu fizer docker ps, ele está rodando, loja, o entry point foi executado, que a gente queria. E se eu for em docker logs e o nome do container, que é loja1, a gente já deve observar o log. No log, no começo, o tail que é executado lá no entry point, ele não acha o arquivo data logs loja.log, por quê? Porque no começo o volume está vazio, não tem esse arquivo. Aí em um determinado momento ele diz, olha, o arquivo apareceu, vou seguir o novo arquivo. E aí começa os logs, baixando produtos, baixando cards. E com o passar dos minutos a gente pode executar novamente, docker logs e esse log vai aumentar.

**[02:42]** Mas por enquanto fica assim, vou limpar a tela. E vamos executar um bash dentro do container, com docker exec, docker exec-it, o nome do container, que é loja1 e o comando bash, que eu sei que tem o bash, porque é baseado, acredito que no Debian Bookworm, não foi isso que a gente fez? Então executando, eu vou observar que no diretório barro eu tenho data, que é onde estão os dados. Eu tenho o home, provavelmente está aqui o diretório do Asimov e tem o diretório app. Vamos olhar primeiro o data. Data tem o diretório JSON, como a gente quis. Com os arquivos JSON, já tem mais alguns, já baixou de novo. E tem o arquivo de logs. Por enquanto só tem o arquivo de logs porque ele não encheu.

**[03:27]** Quando ele encheu, que ele chega a um determinado tamanho que a gente setou, na configuração dele a gente setou o tamanho máximo, ele vai fazer uma rotatividade, tá certo? Então vai fazer uma rotatividade, se eu não me engano, de três arquivos que a gente tinha colocado. Além disso, nós temos o diretório app, que tem exatamente os arquivos Python, os py, e o arquivo requirements, e também os scripts, runsh e entrypointsh, tá certo? Está tudo funcionando tranquilamente. E vamos olhar agora o diretório home do seu Asimov, que tem o venv, então está tudo ok, ótimo. E o volume? Ele está sendo realmente montado o volume? Ele está sendo realmente utilizado no local que a gente espera? Bom, como é um volume gerenciado pelo Docker, a gente está agora fora do container, estamos na máquina do Daniel mesmo, VirtualBox.

**[04:18]** Nós podemos ver os dados de um container, desculpa, os dados de um volume, os dados de um volume gerenciados pelo Docker num diretório bem específico na sua máquina, esses dados tem que estar em algum lugar. Então vai ser ls barra var barra lib docker volumes, só que eu não tenho permissão, então vamos lá para o sudo, eu já tinha colocado a senha antes, aí aparece aqui volumes, dentro de volumes vai ter o data, então vamos colocar volumes barra data, e dentro dele tem underline data, então vamos colocar underline data. Aí pronto, aparece os dados, os dados que estão lá sendo acessados pelo container. Os arquivos JSON, que eu posso inclusive olhar o conteúdo de algum deles, copiar esse cartes por exemplo, copiar, seleção, aí eu vou colocar uma barra, CTRL SHIFT V, e está aqui o conteúdo, que é um JSON enorme.

**[05:16]** Então está funcionando tranquilo, está o nosso container, esse container foi criado a partir da nossa imagem, que a gente fez aqui, a gente desenvolveu, só que a imagem que utilizou estágio production, então a gente primeiro copiou arquivos nos locais corretos, a gente criou diretórios, declarou volumes, mudou permissões, instalou dependências, e garantiu que o entry point funcionasse, foi isso que a cor acertou de novo. Só mais uma coisinha, vamos fazer um docker exec, vamos fazer aqui um CTRL R para fazer uma busca, docker exec, pronto, aí bota a seta para a direita e ele mostra o último comando que eu executei como docker exec. Eu queria ver onde é que está aquele MicronTab, então ls, ls barra de seta, barra cron ponto D, e está aqui o MicronTab, eu posso ver até o conteúdo dele, está tudo aí, do jeito que a gente planejou, do jeito que a gente fez bem direitinho.

**[06:23]** Então na próxima aula a gente vai ver como criar uma conta no Docker Hub para a gente poder fazer um upload dessa imagem, para a gente colocar ela realmente em produção, para poder ser baixada por outras pessoas, ou por uma máquina virtual, ou por algo que esteja na nuvem que você tenha em execução, está certo? Então até a próxima aula, tchau, tchau.

---

← [Construindo Imagem para Produção](../m03-do-zero-ao-docker-hub/da18-m03-a08-construindo-imagem-para-producao.md) · [Upload de Imagem para Docker Hub](../m03-do-zero-ao-docker-hub/da18-m03-a10-upload-de-imagem-para-docker-hub.md) →
