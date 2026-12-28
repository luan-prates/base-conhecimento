---
tipo: aula
curso: "Analista de Dados"
disciplina: "Docker do Zero: como usar e criar containers rodando Python"
modulo: "Docker"
aula: 9
titulo: "Trabalhando com Volumes Gerenciados pelo Docker"
duracao: "08:26"
status: transcrita
conteudo_id: 66050
video_id: "fa9f4624-aef0-4195-9ff1-9155e471ed07"
temas: []
---

# Trabalhando com Volumes Gerenciados pelo Docker

[Analista de Dados](../../00-analista-de-dados.md) › [Docker do Zero: como usar e criar containers rodando Python](../da18-docker-do-zero-como-usar-e-criar-containers.md) › [Docker](da18-m02-docker.md)

← [Executando Script Python com Docker](../m02-docker/da18-m02-a08-executando-script-python-com-docker.md) · [Fazendo Backup e Restauração de Volume Gerenciado pelo Docker](../m02-docker/da18-m02-a10-fazendo-backup-e-restauracao-de-volume-gerenciado.md) →

Material: <https://drive.google.com/file/d/1nhYUu4uW5O0axmXXjOQ6Rg3A0m42Ikt5/view>

## Transcrição

**[00:00]** Olá, tudo bem? Bem-vindos novamente à nossa aula e agora vamos fazer aquela história do volume, dos volumes de docker, gerenciados pelo próprio docker. Para isso, nós vamos criar o nosso primeiro volume. Eu vou utilizar o comando docker volume. Se você fizer o help, aparece um monte de coisas aqui que dá para você fazer com o volume. Então, vamos utilizar o comando create para criar o volume. Então, vai ser docker volume create e o nome do volume vai ser meu-volume. Ok, então o volume foi criado. Agora, vamos rodar um container que tenha associado a ele esse volume.

**[00:45]** Eu vou colar o comando e vou explicar, porque parei de perder tempo digitando muita coisa. Então, eu vou rodar com docker run, o "-idt", a gente já viu várias vezes. O nome do container vai ser container com volume, é só o nome do container. E aí, a gente vai montar o volume. Veja que esse tal de meu volume, foi um volume criado pelo docker. Eu não criei uma pasta dentro da minha pasta home, não tem uma pasta associada a essa montagem de volume. E a pasta barra data, vai ser uma pasta criada, montada dentro do container. A distribuição Linux utilizada, aqui vai ser o Alpine, para a gente não perder muito tempo. Ele vai baixar da internet bem rápido, se já não tiver. E o comando vai ser o tail-f dev null, para que ele fique paralisado.

**[01:31]** Então, vai ser um container que vai ficar parado lá no cantinho dele, com o volume montado. Ok, está baixando com uma imagem muito pequena do Alpine, já foi. Vamos ver se ele está executando. Está aqui o container com volume, o nome do container com volume ele está executando. O que a gente vai fazer agora é, vamos entrar nesse container e perceber que existe uma pasta barra data, que foi criada lá, ela está vazia, provavelmente está vazia, porque a gente não colocou nada lá. E a gente vai colocar um conteúdo dentro dessa pasta, que vai estar associado ao volume. Volume gerenciado pelo docker, não tem nada a ver com a nossa pasta home. Então, verificando só aqui o volume, volume antes, volume ls, que lista os volumes, a gente tem bem aqui. Está lá o volume, beleza.

**[02:17]** Aí eu vou fazer docker exec-it, o nome do container, que é container com volume. E eu vou executar o sh, eu não vou executar o bash, porque se eu não me engano o Alpine Linux, ele não vem com o bash por padrão, diferente do Debian, Bookworm ou Ubuntu, que já vem com o bash, porque o bash é bem grande. Acho que o bash provavelmente consome esses 15 MB tranquilamente da distribuição do Alpine, porque ela é bem pequenininha. Então, eu vou chamar para isso um shell mais simples, que é o sh. Aí eu entrei dentro do container, vamos olhar aqui o que tem na pasta barra. Apareceu a pasta data. Então, se eu botar data, não tem nada dentro.

**[03:03]** E eu vou agora colocar um conteúdo. Para eu conseguir colocar esse conteúdo aqui, como eu provavelmente não tenho nenhum editor, nem nada do tipo, deixa eu olhar aqui. Na pasta bin, eu acho que eu não tenho nenhum editor. Eu não estou vendo nenhum bin aqui. Eu não estou vendo, não tem nenhum editor, nada disso instalado. Eu não vou querer perder tempo instalando. Eu vou usar o comando eixo. Por exemplo, o comando eixo é o print. Vou botar aqui um texto. Esse texto é colocado na tela. Se eu colocar esse sinal de maior depois do texto e passar para ele um caminho de um arquivo, por exemplo aqui, arquivo.txt, o que ele vai fazer? Em vez de imprimir na tela, ele vai desviar a saída padrão para o arquivo.

**[03:48]** Ou seja, em vez de texto aparecer na tela, vai aparecer dentro do arquivo. Então, não apareceu na tela. Agora, se eu fizer um cat data arquivo.txt, está lá o arquivo. Eu vou botar aqui um string mais bonitinho para os nossos arquivos aqui no volume, mais significativos. Eu vou copiar esse string. Vou colocar aqui esse string e vou desviar para barra data txt.txt. Então, agora eu tenho dois arquivos dentro do volume. Lembre-se, é um volume gerenciado pelo Docker. Eu não tenho nada a ver com ele. Meu sistema de arquivos do host, melhor dizendo, não tem nada a ver com ele. É o Docker que está gerenciando de alguma maneira. Vou fazer o CTRL D para sair desse container que eu estou executando. O container continua executando.

**[04:35]** Eu só saí dele, do shell. Ele continua executando aqui. Está em pé há quatro minutos. Beleza. Agora eu vou deletar o container. Lembre-se, o container é efêmero. Então, o conteúdo que está dentro dele é destruído. Quando eu destruo ele, acabou. Só que eu tenho um volume. Então, o volume vai garantir a persistência de dados. Vou fazer docker rem-f para forçar ele parar e botar aqui container com volume. Então, ele morreu. Inclusive, foi removido. Não está mais aí. Não tem mais nada. E o volume está lá. Docker volume ls. Ele continua lá o volume. Então, a gente está garantindo a persistência de dados. Então, o que a gente vai fazer agora? Vamos criar outro container a partir da mesma imagem alpine e mudar o nome.

**[05:24]** Vou colocar o comando aqui direto. A única coisa que mudou em relação ao comando anterior é que eu botei container com volume. Botei agora um tal de novo para dizer que é um novo container. Não é o mesmo. Também, aquele anterior foi removido de qualquer forma. A gente poderia botar o mesmo nome, só para deixar diferente. E ele está montando o volume da mesma forma que antes. Beleza. Se eu fizer docker ps, você vai ver que esse cara está executando. O volume está lá. Certo? E o que eu vou fazer? Eu vou entrar, usando docker exec, nesse container e ver o conteúdo do volume. Já que ele montou o volume também nesse container. Então, docker exec menos id, o nome do container e o comando que eu quero executar, que é o sh.

**[06:10]** Ok. Está lá o diretório data. Eu estou na pasta barra mesmo. P, W, D. Estou na pasta barra. Então, está aí o data. Se eu fizer ls data, está aí todo o conteúdo que eu tinha colocado no volume. Então, eu posso fazer cat data arquivo, que foi aquele que eu botei texto. E cat data teste, que foi aquele texto mais longo que eu colei. Então, isso é interessante, esse tipo de volume, porque eu posso ter containers diferentes que podem estar acessando ele. Então, por exemplo, eu poderia ter um arquivo compartilhado, uma pasta compartilhada, poderia ter uma base de dados nesse volume. E mesmo que eu destrua o container, eu preservo o volume.

**[06:56]** Então, por exemplo, eu tenho uma aplicação que usa o PostgreSQL. E aí, eu tenho um volume onde ficam salvos a base de dados. Não o PostgreSQL, não o executável, não o programa. Aí, o programa está no container. E o volume, são os dados, estão em uma coisa separada. Então, por exemplo, se eu precisar atualizar o PostgreSQL porque foi detectada uma vulnerabilidade. Eu posso destruir o container e pegar a nova versão do PostgreSQL e eu não vou corromper meus dados. Por quê? Porque o volume está salvo. Não vão sumir. Melhor não corromper, bem dizer. Não vão sumir os dados. Porque o volume é uma coisa separada do container. Ele não é efêmero, ele é persistente, ele é permanente. Então, vamos sair agora do container.

**[07:41]** Ele continua executando. E agora, eu vou remover esse container. Verificar se ele sumiu mesmo. Sumiu. E o docker volume está lá. Eu vou removê-lo. Vamos perguntar ao docker volume quais são os seus comandos. Tem um para remover, que é o rm. Então, docker volume, rm. E o nome do volume, que é meu volume. Pronto. Quando eu fiz isso, acabou. Você perdeu os dados. Aí, você ficou esperando. E aí, como é que eu faço o backup? É na próxima aula. Está certo? Então, até a próxima aula. Tchau, tchau.

---

← [Executando Script Python com Docker](../m02-docker/da18-m02-a08-executando-script-python-com-docker.md) · [Fazendo Backup e Restauração de Volume Gerenciado pelo Docker](../m02-docker/da18-m02-a10-fazendo-backup-e-restauracao-de-volume-gerenciado.md) →
