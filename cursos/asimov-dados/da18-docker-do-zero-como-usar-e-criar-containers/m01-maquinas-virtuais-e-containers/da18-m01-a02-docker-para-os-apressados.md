---
tipo: aula
curso: "Analista de Dados"
disciplina: "Docker do Zero: como usar e criar containers rodando Python"
modulo: "Máquinas Virtuais e Containers"
aula: 2
titulo: "Docker para os Apressados"
duracao: "06:20"
status: transcrita
conteudo_id: 66032
video_id: "9c01f853-89bc-4334-aa47-82fdfce23ed6"
temas: []
---

# Docker para os Apressados

[Analista de Dados](../../00-analista-de-dados.md) › [Docker do Zero: como usar e criar containers rodando Python](../da18-docker-do-zero-como-usar-e-criar-containers.md) › [Máquinas Virtuais e Containers](da18-m01-maquinas-virtuais-e-containers.md)

← [Apresentação](../m01-maquinas-virtuais-e-containers/da18-m01-a01-apresentacao.md) · [Ambiente de Execução Reproduzido e Isolado](../m01-maquinas-virtuais-e-containers/da18-m01-a03-ambiente-de-execucao-reproduzido-e-isolado.md) →

Material: <https://drive.google.com/file/d/1nhYUu4uW5O0axmXXjOQ6Rg3A0m42Ikt5/view>

## Transcrição

**[00:00]** Olá, muito bem-vindos novamente a nossa aula e agora vamos fazer a instalação do docker. Vamos fazer um processo chamado docker para quem está apressado. Então, para a instalação do docker, a gente vai fazer o seguinte, vamos fazer a busca docker engine. Acho que é assim que fala. Não vamos instalar o docker desktop, porque o docker desktop não é o tipo de instalação que a gente usa em produção. Então, vamos fazer a coisa da mesma maneira que a gente faria em produção. Então, está aqui docker engine e aparece aqui para instalar. Aí você está vendo o caminho do site, aqui é docs.docker.com.engine, install. E nós vamos usar a configuração de instalação da distribuição Linux Umbutu. Por que? Se a gente for aqui no terminal e digitar lsb__release-a, ele vai dar a informação sobre a nossa distribuição Linux Umbutu.

**[00:54]** Então, eu na verdade estou usando o Lumbutu, mas quando a gente bota esse comando, ele diz em que versão do Lumbutu com L ele é baseado. Então, ele é baseado na versão 24.04.2 LTS do Umbutu, a Nobu, acho que é Nobu que fala. Então, aqui está dizendo que as execuções do sistema operacional estão ok, estão batendo. E a primeira coisa que a gente tem que fazer é desinstalar qualquer versão do docker que já exista. Então, a gente vai copiar isso daqui, tem um botãozinho aqui, esse quadradinho, copia. E vamos no terminal. Para colar no terminal eu faço CTRL-SHIFT, seguro e aperto V. Aí entra, ele vai pedir minha senha de super usuário. Esse procedimento é só feito no Linux, pessoal. Aí depende da sua distribuição Linux. Tem outras distribuições, você pode tentar na sua.

**[01:40]** Eu aconselho alguma variante do Umbutu, porque é bem fácil de fazer. Ok, ele desinstalou, se tivesse alguma coisa. E agora vamos fazer a instalação usando um repositório do APT. Que é um repositório de pacotes do Umbutu para a própria Microsoft, para o site dela, do docker. Ele vai acrescentar isso, essa fonte, na nossa lista de repositórios. Então, novamente, você vai aqui no quadradinho, clica. Ele dá até um ok aqui, que você copiou. Vai no terminal, CTRL-SHIFT e V. Aí a distribuição te alerta que você está colando um monte de código. Aí sim, ok. Aperta ENTER. E como eu já coloquei a senha de superusuário, ele me pergunta novamente. Ele está instalando o que ele precisa, baixando os pacotes, tranquilo.

**[02:25]** Na verdade, ele está atualizando o repositório, não é bem baixando os pacotes. Porque ele está fazendo o APT update. Eu acho que ele está bem aqui nos comandos. Ele só está atualizando a base de dados. Quando ele terminar, a gente vai poder instalar os pacotes que a gente quer. Bom, aí ele terminou, a gente vai instalar o docker, esse daqui. Você pode escolher uma versão específica, mas eu sempre vou querer a última. Então está aqui o quadradinho de novo, copia. Essas informações a gente tem na postila também. Mas eu não acho tão interessante copiar da postila, porque é um PDF. E às vezes quando você copia o PDF, dá algum problema. Então é melhor copiar do site. ENTER de novo. Aí ele sim, aperta só ENTER, que é o padrão. E vai fazer a instalação. Aí a gente espera alguns momentos. Vamos fazer a mágica da edição, para pular essa parte.

**[03:10]** Pronto, ok. Parece que o docker instalou. Então a gente vai testar agora o docker rodando. Rodando uma imagem, criando um container a partir de uma imagem. Que seria o hello world dele. Então a gente vai fazer como está aqui no próprio site da Microsoft. sudo docker run hello world Então vamos fazer sudo docker run hello world Essa é uma imagem do docker. Que é basicamente só para imprimir uma mensagem na tela e dizer que o docker está instalado. É como você, por exemplo, baixou o Python e criou um programa para imprimir uma mensagem na tela. Para ver se o Python está funcionando. Pronto, está ok. Ele imprime uma mensagem. Hello from docker. Isso aqui tudo faz parte da mensagem que ele está imprimindo. Então está funcionando o docker. O docker está instalado. Só que você notou que para rodar o docker eu estou usando o comando sudo.

**[03:58]** Como super usuário. Isso não é legal. Não é a maneira correta. A maneira correta é você usar o docker diretamente. Só que se eu tentar usar o docker, não vai funcionar. Por que? O que você provavelmente fez no curso de Linux. Você viu que quando você tem grupos de usuários. Você pode colocar um usuário dentro de um determinado grupo. E quando você coloca aquele usuário dentro daquele determinado grupo. Você acaba elevando algumas permissões daquele usuário. Então a gente vai colocar o meu usuário. Que é o Daniel. Dentro do grupo docker. Para que ele possa executar o comando docker. Sem precisar do comando sudo. Sem precisar de elevação forçada de privilégios. Então eu vou fazer. sudo usermod-ag E é o grupo que é docker.

**[04:44]** E Daniel. Ok. Então se eu olhar. O arquivo etc.group Você vai ver que existe um grupo docker. E Daniel pertence a esse grupo docker. Só que se eu colocar groups aqui. Ele está dizendo aqui que não tem esse grupo. Por que? Porque esses grupos são carregados quando você faz o login. Então a gente vai ter que fazer o seguinte. Logoff e login novamente. Então eu vou fazer o logoff da máquina. Vou colocar aqui sair. Sim. Ok. Aí eu vou fazer o login novamente. Eu estou na máquina virtual Linux. Mesma máquina virtual. Mesmo estilo de máquina virtual do curso de Linux. Então se você não fez o curso de Linux.

**[05:29]** Eu aconselho que você faça. Ok. Então eu vou olhar aqui. Groups. E apareceu o grupo docker. Então eu devo poder fazer docker. Run. Hello world. E sem o sudo. Ok. Funcionou. Apareceu a mensagem. Hello from docker. Então a partir daqui. Você pode executar todos os comandos docker. Sem problema. Porque agora você está dentro do grupo docker. E tem todas as permissões necessárias. Então na próxima aula. A gente vai falar mais sobre o docker. Claro. Sobre containers. Como que esses containers foram criados. Essa tecnologia de containers. E como que o docker funciona por trás das cortinas. Isso é muito interessante. Porque muita gente confunde docker ou containers. Com máquinas virtuais. E a gente vai passar por esse processo de desmistificação.

**[06:15]** Antes de avançar na tecnologia docker. Tá bom. Então até a próxima aula.

---

← [Apresentação](../m01-maquinas-virtuais-e-containers/da18-m01-a01-apresentacao.md) · [Ambiente de Execução Reproduzido e Isolado](../m01-maquinas-virtuais-e-containers/da18-m01-a03-ambiente-de-execucao-reproduzido-e-isolado.md) →
