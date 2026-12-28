---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "VSCode e Devcontainer"
aula: 8
titulo: "Features"
duracao: "11:21"
status: transcrita
conteudo_id: 14717
video_id: "b9ea6942-55f2-4f42-a92d-999dfa46b0f4"
temas: []
---

# Features

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [VSCode e Devcontainer](f403-m06-vscode-e-devcontainer.md)

← [Extensões do VScode](../m06-vscode-e-devcontainer/f403-m06-a07-extensoes-do-vscode.md) · [Assinatura de commits](../m06-vscode-e-devcontainer/f403-m06-a09-assinatura-de-commits.md) →

## Transcrição revisada pela plataforma

Continuamos aqui no nosso curso de Docker para desenvolvimento. Nós vamos falar agora sobre features relacionadas com o DevContainer.

Features são como se fossem plugins. Não confundir com as extensões, que são algo integrado com a IDE. As features vão ser plugins que vão fazer alguma coisa dentro do container. Elas podem instalar alguma ferramenta, fazer alguma configuração, instalar um novo terminal. Posso instalar, por exemplo, o Zsh, Fish ou qualquer outra coisa assim.

Então, vamos aqui para o nosso DevContainer. Nós temos aqui essa parte de Features, que você ativa e coloca as features que você quiser. Nós temos aqui esse endereço, a parte de features, que você ativa e coloca as features que você quiser. Nós temos aqui esse endereço, vou jogar ele aqui, e aqui nós conseguimos ver todas as features que são oficiais.

Inclusive, essa parte de features é algo aberto. Você pode criar sua feature para poder fazer alguma coisa que você queira. Isso é muito legal. Então vamos pegar aqui o caso, por exemplo, de um Git. Toda vez que você vê esse barra devcontainers aqui, é algo da própria Microsoft, mas tem coisa de terceiros também.

Tem uma especificação de como eu vou fazer isso. Gera o arquivo que é o manifesto da minha feature, e está aqui o que vai acontecer, que vai ser a instalação do Git. Tem análise aqui de qual é o tipo da imagem, coisas do tipo, mas enfim.

A gente consegue fazer a instalação fácil dessas features? Uma. Quando você está fazendo a primeira configuração com seu DevContainer, você vai selecionar a pasta, etc., vai cair naquele momento lá que você seleciona as features. Mas você pode colocar aqui também features e você consegue configurar atualizando o que já existe.

Eu vou digitar, por exemplo, aqui Git, que seria muito importante. Tem que ser esse aqui, que é o Git oficial. Então, a partir disso aqui, nós vamos poder usar o Git. E não é somente instalar o Git. Vai compartilhar informações do seu Git local com o container para você poder fazer commits nos seus repositórios privados.

Vamos colocar também os shells. Eu coloco três features aqui. Esses shell plugins, esse common utilities aqui também, e esse shell history aqui. E é de terceiros. São essas três, acho que já está bom para a gente poder entender.

E você pode fazer configurações dessas features, porque a feature têm variáveis e opções que você adiciona ali para poder, “ah, eu quero fazer tal coisa de tal jeito, eu quero instalar o Git”, por exemplo, versão tal, enfim, você pode fazer isso. Vou continuar com os defaults.

E ele adiciona aqui as features. E aquela parte ali de configuração vem aqui. Então, como tem todo o autocomplete, você pode colocar aqui as opções de como você vai instalar. Por exemplo, a questão aqui do Zsh, a questão do Git também é a mesma coisa, tem a versão dele.

Esse carinha aqui instala o Zsh. Esse aqui instala o Git. Esse aqui vai fazer com que a gente consiga trabalhar com o histórico dos comandos ali, para você não perder isso sempre quando você sobe o seu container. E aqui a parte de plugins do Zsh, que é tunar ali o terminal.

Eu vou adicionar aqui já. Eu já tenho aqui uma configuração dos plugins que eu utilizo. Deixa eu pegar aqui de uma outra aplicação que eu tenho. Então a gente vai colocar essas configurações dos plugins aqui.

Eu vou ativar com o Zsh, Git, GitFlow, e esses três aqui são para poder melhorar a experiência com digitar comandos. Vai ter as sugestões, syntax highlight. Se você estiver digitando um comando Git que está na ordem correta, ele vai ficando em vermelho, etc.

Então aqui é a lista de plugins que vai ser ativa e o endereço de onde que ele vai pegar cada um dos plugins. Eu tenho aqui, esses aqui vão ser ativos porque eles já vêm na instalação do Zsh. Esses outros três, que correspondem aos três endereços aqui de baixo, são os que vão ser instalados. Se eu não colocasse isso aqui, não adiantava colocar essas instruções, porque o plugin não existe ali dentro do container.

Lembrando aquela regra, se eu fiz modificações aqui, rebuild. Agora ele vai demorar um pouco, porque essa feature é executada, o container inicia ali e ele vai instalando as coisas, etc. Tem que baixar muitas coisas. O processo aqui da imagem vai acabar sendo feito novamente, mas até que foi rápido.

Agora aqui ele está terminando algumas verificações. Mas é até difícil de ver. Eu vou deixar todo o processo só para a gente poder ver o resultado final. Se acontecer algum erro também, a gente resolve aqui.

Ele está puxando várias coisas. Se a gente olhar isso tudo aqui, não é esse DevContainers, etc. É tudo dele. Tem dev container features que ele está copiando. Ele está instalando o Zsh. A gente vê ali que ele está baixando as coisas.

Quando ele mostra isso aqui, mostrou o DevContainer aqui embaixo, deu certo. Então, na hora que eu abrir aqui o meu terminal, a gente vai ver o terminalzinho que é o Zsh. Na hora que eu estou digitando o comando Git, eu estou vendo que ele fica vermelho. Se eu digitar um Git errado aqui, por exemplo, isso aqui não existe, ele coloca em vermelho. Mas o Git também está funcionando.

Mas o ponto é que, como eu tinha explicado, não é somente instalar o Git. Porque não adianta instalar o Git se você não tem as suas credenciais do seu usuário do Git aqui. Ele vai criar uma cópia das credenciais locais. Eu consigo ver aqui com git config -l. Então está o meu nome, o meu e-mail que eu utilizo, inclusive a assinatura local.

E aqui já vem um aviso. Não vou esquecer de colocar na próxima aula. A gente consegue, dentro do container, trabalhar com o Git assinado, que também é uma boa prática de segurança. Se você não trabalha, deveria pensar em trabalhar. É possível fazer isso também. Eu vou deixar um vídeo que eu fiz no YouTube já tem um tempo, que é a mesma coisa. Hoje em dia continua a mesma configuração.

Mas então aqui eu já tenho um ambiente mínimo. Um bom terminal, bons comandos e o Git para poder trabalhar. Qualquer momento que você precisar, você faz. Veja, isso aqui vai ser commitado, todo mundo vai ter essa mesma experiência. Se você abrir também o VS Code em uma outra máquina, abrir no browser, você vai ter acesso a essas mesmas features.

Esse ambiente vai sendo progressivo, melhorado ao longo do tempo. Você não vai perder o progresso que você já fez com esse ambiente.

Vamos até fazer aqui uma questão do Git. Vou inicializar. Ele conseguiu identificar. Vamos ver se ele pegou para mim aqui os diretórios. O problema de trabalhar com Git nesse ponto é porque o meu Git está na pasta ali Docker para desenvolvimento, que é a pasta do curso. Então ele está identificando aqui inclusive esses arquivos.

Vou fazer um git status. Ele está identificando isso aqui. Eu não tenho pasta. Será que ele criou uma pasta Git aqui? Não é possível. Mas olha lá, ele criou uma pasta .git aqui na raiz. Não tem essa pasta .git aqui.

Então acho que se eu fizer um refresh aqui agora, ele vai dar... É porque eu coloquei o repositório, por isso também. O que eu estou fazendo, na verdade, ele está aqui nesse outro passo, docker-para-desenvolvimento. Ele está aqui. Meu Git está aqui.

Mas quando você for fazer o seu exemplo, não vai ser essa mistura ali de projetos que a gente estava fazendo. Você vai ter o seu Git aí na raiz, e vai acontecer tranquilamente. Mas também a gente poderia mudar aqui o ato do compartilhamento para ele compartilhar toda a pasta Docker para desenvolvimento e só abrir a pasta, que é com Docker Compose próprio também. Daria para poder fazer esses ajustes.

São refinamentos que a gente vai fazendo para poder organizar o nosso projeto. Mas essa parte de features cresceu bastante. Muitas coisas que você pesquisar, com certeza, já vão estar presentes. Olha só o tanto de features que a gente tem. Antes era muito menos.

Isso aqui torna o DevContainer muito poderoso. E quando a gente não tinha esse DevContainer, para a gente poder ter esse ambiente com terminal, etc., o que você tinha que fazer? Pegar a sua imagem e acrescentar tudo isso aqui. Instalar o Git, instalar o Zsh.

Esse DevContainer, nesse ponto, é legal porque você deixa a sua imagem mais básica, sem aquele monte de coisas, e vai ser essa ferramenta que está trabalhando em conjunto que vai fazer a instalação. Seu container está tunadaço, mas baseado naquela imagem ali que é mais simples.

Então a gente não fica tendo que ratear um monte de coisas para poder colocar no Dockerfile. Você pode criar sua feature específica e fazer alguma coisa para poder jogar aqui. Enfim.

Eu gosto dessa ideia de não ter que fazer a nossa imagem virar um trambolho enorme.

Vamos continuar nossa saga. É isso. E até a próxima.

## Transcrição

**[00:00]** Salve, Daz, beleza? Continuamos aqui no nosso curso de Docker para desenvolvimento. Nós vamos falar agora sobre features relacionado com o DevContainer. Então, features são como se fossem plugins, não confundir com as extensões ali, que é algo que é integrado com a IDE, mas as features vão ser plugins que vão fazer alguma coisa dentro do container. Eles podem instalar alguma ferramenta, fazer alguma configuração, instalar um novo terminal. Posso instalar, por exemplo, o Zshell, Fiche ou qualquer outra coisa assim. Então, bora aqui para o nosso DevContainer. Nós temos aqui essa parte de Features, que você ativa e coloca as Features que você quiser. Então, nós temos aqui esse endereço. parte de features, que você ativa e coloca as features que você quiser. Então nós temos aqui esse endereço, vou jogar ele aqui, e aqui nós conseguimos ver todas as features que são oficiais, tá? Inclusive essa parte de features é algo aberto, você pode criar sua feature para poder fazer alguma coisa que você queira, isso é muito legal.

**[01:07]** Então vamos pegar aqui o caso, por exemplo, de um Git. Toda vez que você vê esse barra devcontainers aqui é algo da própria Microsoft, mas tem coisa de terceiros também. Então tem uma especificação de como eu vou fazer isso, gera o arquivo que é o manifesto da minha feature, e está aqui o que vai acontecer, que vai ser a instalação do Git. Tem análise aqui de qual é o tipo da imagem, coisas do tipo, mas enfim. Então vamos lá. A gente consegue fazer a instalação fácil dessas features? Uma. Quando você está fazendo a primeira configuração com seu DevContainer, você vai selecionar pasta, etc, vai cair aquele momento lá que você seleciona as features, mas aí você pode colocar aqui também features e aí você consegue configurar atualizando o que já existe. Então, eu vou digitar, por exemplo, aqui Git, que seria muito importante.

**[02:09]** Tem que ser esse aqui, que é o Git oficial. Então, a partir disso aqui, nós vamos poder usar o Git, e não é somente instalar o Git. Vai compartilhar informações do seu Git local com um container para você poder fazer commits nos seus repositórios privados. Vamos colocar também os shell. Eu coloco três extensões aqui. Esses shplugins, esse common utilities aqui também, e esse shell history aqui aí é de terceiros, tá? são essas três acho que já tá bom pra gente poder entender e aí você pode fazer configurações dessas features porque a feature tem variáveis opções que você adiciona ali pra poder ah, eu quero fazer tal coisa de tal jeito eu quero instalar o git, por exemplo, versão tal, enfim, você pode fazer isso.

**[03:08]** Vou continuar com os defaults, aí ele adiciona aqui as features, ó, e aquela parte ali de configuração vem aqui. Então, como tem todo o autocomplete, você pode colocar aqui as opções de como que você vai instalar, por exemplo, a questão aqui do ZShell, a questão do Git também é a mesma coisa, tem a versão dele. Então esse carinha aqui instala o ZShell, esse aqui instala o Git, esse aqui vai fazer com que a gente consiga trabalhar com o histórico dos comandos ali, para você não perder isso sempre quando você sobe o seu container. E aqui a parte de plugins do ZShell, que é tunar ali o terminal. Então eu vou adicionar aqui já, eu já tenho aqui uma configuração dos plugins que eu utilizo, deixa eu pegar aqui de uma outra aplicação que eu tenho, então a gente vai colocar essas configurações dos plugins aqui.

**[04:08]** Então eu vou ativar com o ZShell, Git, GitFlow e esses três aqui são para poder melhorar a experiência com digitar comandos. Então vai ter as sugestões, syntax highlight, se você estiver digitando um comando Git que está na ordem correta, ele vai ficando em vermelho e etc, então aqui é a lista de plugins que vai ser ativa e o endereço de onde que ele vai pegar cada um dos plugins, eu tenho aqui esses aqui vão ser ativos porque eles já vêm na instalação dos ishell, esses outros três que correspondem aos três endereços aqui de baixo é o que vão ser instalados se eu não colocasse isso aqui não adiantava colocar essas instruções porque aí o plugin não existe ali dentro do container. Beleza, então lembrando aquela regra, se eu fiz modificações aqui, rebuild aí agora ele vai demorar um pouquinho porque essa feature ela é executada, o container inicia ali e ele vai instalando as coisas e etc.

**[05:09]** Tem que baixar muitas coisas. O processo aqui da imagem vai acabar sendo feito novamente, mas até que foi rápido. Agora aqui ele está terminando algumas verificações. Mas é até difícil de ver. Eu vou deixar todo o processo só para a gente poder ver o resultado final. Se acontecer algum erro também, a gente resolve. Aqui. Ele está puxando várias coisas. Se a gente olhar isso tudo aqui, não é esse dev containers e etc. É tudo dele. Tem dev container features que ele está copiando.

**[05:57]** Ele está instalando o Zshell. A gente vê ali que ele está baixando as coisas show de bola deu certo, né? quando ele mostra isso aqui, mostrou o dev container aqui embaixo, deu certo então, na hora que eu abrir aqui o meu terminal a gente vai ver o terminalzinho que é o zshell na hora que eu estou digitando o comando git, eu estou vendo que ele fica vermelho, né? Se eu digitar um git errado aqui, por exemplo, isso aqui não existe, ele coloca em vermelho, mas o git também está funcionando. Mas o ponto é que, como eu tinha explicado, não é somente instalar o git, porque não adianta instalar o git se você não tem as suas credenciais do seu usuário do Git aqui.

**[06:48]** Ele vai criar uma cópia das credenciais locais. Eu consigo ver aqui com git config-l. Então está o meu nome, o meu e-mail que eu utilizo, inclusive a assinatura local. E aqui já vem um aviso, não vou esquecer de colocar na próxima aula. A gente consegue, dentro do container, trabalhar com o Git assinado, que também é uma boa prática de segurança. Se você não trabalha, deveria pensar em trabalhar. É possível fazer isso também. Eu vou deixar um vídeo que eu fiz no YouTube já tem um tempo, que é a mesma coisa, em dia, continua a mesma configuração, mas então aqui eu já tenho um ambiente mínimo, um bom terminal bons comandos e o Git para poder trabalhar, qualquer momento que você precisar, você faz, veja isso aqui vai ser comitado todo mundo vai ter essa mesma experiência se você abrir também o VS Code numa outra máquina abrir no browser, você vai ter acesso a essas mesmas features.

**[07:49]** Então, esse ambiente vai sendo progressivo, melhorado ao longo do tempo. Você não vai perder o progresso que você já fez com esse ambiente. Então, vamos até fazer aqui uma... Então, vamos até fazer aqui uma questão do Git aqui. Vou inicializar, ele conseguiu identificar. Vamos ver se ele pegou para mim aqui os diretórios. O problema de trabalhar com Git nesse ponto é porque o meu Git está na pasta ali docker para desenvolvimento, que é a pasta do curso. Então, ele está identificando aqui inclusive esses arquivos vou fazer um git status ele está identificando isso aqui eu não tenho pasta, será que ele criou uma pasta git aqui? não é possível menos la ele criou uma pasta .git aqui na raiz, né? Não tem essa pasta .git aqui. Então acho que se eu fizer um refresh aqui agora ele vai dar... É porque eu coloquei o repositório, por isso também. O que eu estou fazendo, na verdade, ele está aqui nesse outro...

**[09:12]** passo. docker-para-desvolvimento. Ele está aqui, né? Meu git está aqui. Mas quando você for fazer o seu exemplo, Meu Git está aqui. Mas quando você for fazer o seu exemplo, não vai ser essa mistura ali de projetos que a gente estava fazendo. Você tenha o seu Git aí na raiz, vai acontecer tranquilamente. Mas também a gente poderia mudar aqui o ato do compartilhamento para ele compartilhar toda a pasta Docker para desenvolvimento e só abrir a pasta. Que é o com Docker Compose próprio também, daria para poder fazer esses ajustes. São refinamentos que a gente vai fazendo para poder organizar o nosso projeto.

**[10:03]** Mas essa parte de features cresceu bastante. Muitas coisas que você pesquisar, com certeza, já vão estar presentes. Olha só o tanto de features que a gente tem. Antes era muito menos. Então, isso aqui torna o DevContainer muito poderoso. E quando a gente não tinha esse dev container, para a gente poder ter esse ambiente com terminal e etc., o que você tinha que fazer? Pegar a sua imagem e acrescentar tudo isso aqui. Instalar o Git, instalar o ZShell. Então, esse dev container nesse ponto é legal porque você deixa a sua imagem mais básica, sem aquele monte de coisas, e vai ser essa ferramenta que está trabalhando em conjunto que vai fazer a instalação.

**[10:53]** Seu container está tunadaço, mas baseado naquela imagem ali que é mais simples. Então, a gente não fica fazendo, tem que ratear um monte de coisas para poder colocar no Dockerfile. Você pode criar sua feature específica. E fazer alguma coisa para poder jogar aqui. Enfim. Eu gosto dessa ideia de não ter que. Fazer a nossa imagem. Virar um trambolho enorme. Show de bola pessoal. Então vamos continuar nossa saga. É isso aí. E até a próxima.

---

← [Extensões do VScode](../m06-vscode-e-devcontainer/f403-m06-a07-extensoes-do-vscode.md) · [Assinatura de commits](../m06-vscode-e-devcontainer/f403-m06-a09-assinatura-de-commits.md) →
