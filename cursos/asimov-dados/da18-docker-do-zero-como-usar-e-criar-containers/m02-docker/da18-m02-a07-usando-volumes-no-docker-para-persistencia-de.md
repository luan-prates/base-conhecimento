---
tipo: aula
curso: "Analista de Dados"
disciplina: "Docker do Zero: como usar e criar containers rodando Python"
modulo: "Docker"
aula: 7
titulo: "Usando Volumes no Docker para Persistência de Dados"
duracao: "07:59"
status: transcrita
conteudo_id: 66047
video_id: "6b362165-0289-4c06-9cd8-d6e71ea7181c"
temas: []
---

# Usando Volumes no Docker para Persistência de Dados

[Analista de Dados](../../00-analista-de-dados.md) › [Docker do Zero: como usar e criar containers rodando Python](../da18-docker-do-zero-como-usar-e-criar-containers.md) › [Docker](da18-m02-docker.md)

← [Volumes](../m02-docker/da18-m02-a06-volumes.md) · [Executando Script Python com Docker](../m02-docker/da18-m02-a08-executando-script-python-com-docker.md) →

Material: <https://drive.google.com/file/d/1nhYUu4uW5O0axmXXjOQ6Rg3A0m42Ikt5/view>

## Transcrição

**[00:00]** Olá, muito bem-vindos novamente a nossa aula e agora vamos trabalhar com a questão de persistência de dados no docker. Lembrando, quando você cria um container a partir de uma imagem, o container é efêmero, quer dizer, ele não dura. Depois que você para de executar o container, os dados são normalmente apagados. É claro que quando o container é criado, ou seja, a imagem com aqueles layers, aquelas camadas de somente leitura, se transformam em um container, o container cria uma camada de escrita. Mas essa camada de escrita só dura enquanto o container está rodando. Então você pode lá salvar arquivos dentro do container, fazer modificações, mas depois que o container para, esses dados vão ser perdidos.

**[00:47]** Então você precisa de uma maneira de persistência. Essa maneira de persistência do docker é chamada volumes. Aí a gente vai fazer uma maneira aqui de utilizar os volumes, que é você vai montar um diretório do seu sistema de arquivos para que esse diretório seja acessado dentro do container. Não necessariamente precisa ser o mesmo diretório dentro do container, pode ser um diretório diferente como a gente vai ver, mas de forma que eles compartilham os arquivos que estão dentro daquele diretório. E esse compartilhamento faz com que se o container for finalizado, como a sua máquina ainda está funcionando, aqueles arquivos que foram salvos no diretório compartilhado vão estar presentes. É muito parecido com o que a gente fez no curso de Linux em máquinas virtuais, quando a gente fez compartilhamento de diretórios, usando o adicional de convidados no VirtualBox. Só que aqui, no caso, vai ser o compartilhamento do container com a máquina host.

**[01:37]** Tá, ok. Então a primeira coisa que a gente vai garantir é que o diretório que a gente quer exista. No caso, o diretório já existe para mim, que é o diretório downloads. Mas vamos supor que eu não tivesse o diretório. Ah, é re-medir, tá? Re-medir para diretório vazio. Eu já sei que ele está vazio. Então, ele não está aqui mais, então eu poderia fazer mkdir, né? Downloads. Downloads. Ok. Pode ser mkdir-pdownloads também, a mesma coisa. O "-p", só força se ele já existir. Por exemplo, agora ele existe, né? Está aqui. É... Acho que na pochila eu botei mkdir-pdownloads. Downloads. Porque se ele já existir, ele não vai reclamar, tá?

**[02:26]** Agora, se você tentar escrever mkdir-pdownloads sem o "-p", ele reclama que o diretório já existe, tá? Então, é por isso que dá uma pochila até o "-p". Ok. Então, onde a gente vai salvar? No host está ok. Agora, a gente tem que fazer a ligação no container, né? Para a gente rodar o container de um diretório dentro do container e fora, que é no host, né? A gente tem que saber se o diretório no container existe. O diretório que a gente garante que existe nas distribuições Linux é o diretório mnt. E quando a gente viu o sistema de arquivos do container do alpine0, né? Que foi a imagem que a gente criou. Aí, a gente depois exportou o container dela no sistema de arquivos e viu lá. A gente viu que tem esse diretório mnt. Então, vamos utilizar esse diretório.

**[03:14]** Vou limpar aqui a tela. Já tem o diretório downloads no host. Primeiro, vamos ver as imagens que eu tenho. Então, já está aí o alpine0. Ok. Então, vou fazer docker run "-rm", para que depois que o container terminar, ele não seja salvo, para não aparecer naquela lista de containers, para não ficar sujando um monte de containers aqui na minha máquina, tá? Aí, agora eu vou montar o volume. Então, vai ser "-v", a pasta na minha máquina. Onde eu vou salvar os dados, eu poderia colocar "-home", "-daniel", "-downloads", tá? Mas, para funcionar na sua máquina e ser mais portável, eu vou botar "-home", desculpe, é dólar, né? São de dólar, de moeda, "-home", que significa a sua pasta.

**[04:06]** "-home", se for, por exemplo, se eu não for José, vai ser "-home", "-José". Se for, no meu caso, Daniel, né? "-home", "-daniel". Ok. Aí, depois, dentro da sua pasta home, tem a pasta downloads, que você criou. E aí, isso aqui é fora, né? É no host. Agora, dentro do container, vai ter a pasta "-mnt", que vai ser a pasta que a gente sabe que existe dentro do container, quando ele é criado. Aí, depois, a gente passa a imagem, alpine0, para dizer que, olha, esse container eu vou criar a partir dessa imagem. E, agora, o comando que eu quero que execute nesse container. Eu vou colar o comando, porque ele tem uma URL, ele é muito longo, tá? Mas, eu vou explicar passo a passo o que está acontecendo. Vou apertar aqui o meu Ctrl-Shift-V e colar. Vamos lá, vamos ver depois do alpine0 o que acontece.

**[04:57]** A partir desse momento, se eu não fizesse nada, não botasse nenhum comando depois da palavra alpine0, o container ia utilizar o comando curl como padrão. Então, eu vou passar um comando para ele. Vou passar o comando sh, que é o shell, é o equivalente ao bash, só que é mais simples. Vou passar o parâmetro "-c", para esse shell, que diz que, entre aspas, eu posso botar um comando que eu quero que execute. Então, o comando mais complexo, eu preferi fazer o comando na mão, o curl, que é o programa que eu sei que existe, que está no meu container. Eu vou colocar o arquivo de saída do curl com parâmetro "-o", dentro do diretório mnt, que é o diretório compartilhado, que está montando o volume a partir dele.

**[05:44]** Vou salvar como arquivo simple, .txt, e aqui é o url. Então, o curl precisa disso, um url e um arquivo para salvar. Se não tiver um arquivo para salvar, ele vai botar na tela, mas eu não quero que faça isso. Aí, termina depois do url com aspas duplas. Ok, entenderam o comando, vamos executar. O curl bota uma mensagem que ele terminou de fazer o download. Se eu fizer docker ps, não tem nenhum container rodando, docker ps "-a", diz que nosso container não saiu faz nada, porque eu botei o "-rm", ele foi removido, lembra? Eu gravei o vídeo anterior com esse container aqui, por isso que está 22 minutos atrás, mas não, esse aqui não é o nosso container, tá?

**[06:31]** O nosso container foi removido, porque eu botei o "-rm". Se eu não botar, ele apareceria nessa lista. Beleza, eu tinha esquecido disso. Então, vamos olhar agora se o nosso arquivo está lá, a persistência está ocorrendo. ls, downloads, apareceu o arquivo, vamos utilizar o comando cat para verificar o conteúdo do arquivo, que é aquela url que eu mostrei na aula passada, não lembro qual foi a aula exata, mas a aula anterior. E está ok, está aqui o conteúdo do arquivo. Então, com isso, por exemplo, a gente pode usar alguma imagem que tem um Python instalado, que vai ser em outra aula, a gente vai chegar lá, eu sei que você está com vontade de chegar lá, mas a gente vai chegar lá. A gente pode ter uma imagem que tem um Python, e eu posso, com esse volume, acessar o script Python, e o script Python também pode ter uma saída em arquivo.

**[07:18]** Isso é interessante, porque se eu tiver uma imagem docker, lá no docker hub, e essa imagem tem uma versão do Python que eu não tenho instalado na minha máquina, eu posso testar outras versões do Python, que a gente vai fazer em outra aula, está certo? Então, você entendeu aqui para que serve o volume, ele serve para você compartilhar arquivos, compartilhar dados, ou garantir persistência de dados, porque o container em si é volátil, ele desaparece, ele é efêmero, ele desaparece com o tempo. E os dados não persistem, a não ser que você tenha um volume, está ok? Então, na próxima aula, a gente vai ver, vai explorar uma imagem do Python, finalmente, está certo? Então, até a próxima aula.

---

← [Volumes](../m02-docker/da18-m02-a06-volumes.md) · [Executando Script Python com Docker](../m02-docker/da18-m02-a08-executando-script-python-com-docker.md) →
