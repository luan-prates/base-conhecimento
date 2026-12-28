---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "gRPC"
aula: 8
titulo: "Instalando compilador e plugins"
duracao: "05:17"
status: transcrita
conteudo_id: 9938
video_id: "d80470a1-786d-49ea-bb44-b326fa9adc87"
temas: []
---

# Instalando compilador e plugins

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [gRPC](f316-m05-grpc.md)

← [gRPC vs Protocol Buffers](../m05-grpc/f316-m05-a07-grpc-vs-protocol-buffers.md) · [Fazendo setup do projeto](../m05-grpc/f316-m05-a09-fazendo-setup-do-projeto.md) →

## Transcrição

**[00:00]** Bom pessoal, temos agora uma listinha de coisas que você vai precisar para começar a trabalhar com o gRPC, principalmente quando nós estamos falando de Go. Lembrando que a gente tem diversas linguagens aqui que você pode trabalhar, mas a gente obviamente vai utilizar Go aqui. Então o que acontece aqui, galera? Vamos pensar o seguinte, quando você vai trabalhar com o gRPC, você vai precisar de duas bibliotecas instaladas no seu Go. Uma é o protoc gengo, que vai conseguir pegar o seu arquivo .proto do protocol buffer e gerar, vamos dizer assim, as suas entidades.

**[00:51]** Vai pegar todas as suas mensagens e vai preparar e fazer toda aquela geração de arquivos. E você vai ter um segundo caso que você vai trabalhar também, isso aqui são como se fossem plugins, para que você consiga fazer a compilação e geração do seu código, que é o protoc gengo gRPC. Qual que é a diferença? Esse aqui vai como se fosse gerar as suas entidades, as suas mensagens. E esse aqui vai gerar todas as interfaces de comunicação usando o gRPC para você. Então você precisa desses dois plugins. Agora normalmente quando a gente fala em plugin, a gente fala em plugin por quê?

**[01:36]** Porque nós precisamos ter o compilador do gRPC, do gRPC não, do protocol buffers. Esse compilador, vamos dizer assim, ele é chamado de protoc, é esse cara aqui. Então o que acontece? A primeira coisa que você vai precisar ter é o protoc instalado. Você instalando isso, aí você vai ter que instalar esses dois caras, que são plugins que vão poder ser utilizados em conjunto com o protoc. Como que eu instalo esse cara aqui? Tem aqui na instrução do quick start esse link aqui, protocol buffer compiler installation.

**[02:25]** E como que você faz essa instalação? Se você está utilizando o Mac, você vai utilizar o homebrew. Se você está utilizando o Windows com o WSL2, o que que você vai fazer? Você vai utilizar o apt, apt-get install o protoc. Eu já vou mostrar aqui os comandos para você. Se você não está utilizando o WSL2, eu mais do que encorajo você agora parar tudo que você está fazendo no seu Windows e trabalhar com o WSL2. Ou você pode ir no site, baixar um binário e tudo mais, mas assim galera, não tem mais essa nos dias de hoje. Ou você está com o WSL2, ou está com o Linux, ou está com o Mac.

**[03:13]** Então é o seguinte, se você estiver utilizando um Ubuntu da vida, você vai dar um apt-get install protobuf-compiler. Isso vai instalar o compilador. E se você está utilizando o Mac, você vai utilizar o homebrew. Se você não sabe o que é o homebrew, você acessa esse site, vai instalar esse cara aqui, clica aqui. O homebrew é um gerenciador de pacote para o Mac. E daí você vai dar um brew install a protobuf, ele vai baixar e instalar o protoc para você. O que isso significa? Significa que após você fazer essa instalação, você vai ter que conseguir rodar esse comando aqui.

**[03:59]** Deixa eu colocar aqui no meu VSCode, aumentar a fonte aqui para todo mundo. Você vai ter que conseguir rodar isso aqui, protoc, menos, menos, version. E você tem que ter certeza que a versão tem que ser maior que 3, legal? Então esse aqui é o nosso ponto. Se você conseguiu fazer isso, estamos felizes. Então protoc instalado, compilador funcionando. O que a gente precisa fazer agora é instalar os plugins para a gente conseguir trabalhar com o Go e protocol buffers. Como que você vai fazer? Vai rodar aqui o Go install, vai rodar a instalação, Go install esse outro cara aqui, e pronto.

**[04:50]** Você vai ter tanto o generator para o Go e o generator para o gRPC para o Go. São dois plugins que ficam instalados, que você utiliza em conjunto com o seu grande amigo protoc, que vai ser o compilador do protocol buffer, beleza? Então eu acho que é essa pegada aqui nesse vídeo, no próximo vídeo a gente vai inicializar o nosso projeto. Então vamos nessa.

---

← [gRPC vs Protocol Buffers](../m05-grpc/f316-m05-a07-grpc-vs-protocol-buffers.md) · [Fazendo setup do projeto](../m05-grpc/f316-m05-a09-fazendo-setup-do-projeto.md) →
