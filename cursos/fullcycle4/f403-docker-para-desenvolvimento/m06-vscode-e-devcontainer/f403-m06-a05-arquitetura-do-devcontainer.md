---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "VSCode e Devcontainer"
aula: 5
titulo: "Arquitetura do DevContainer"
duracao: "07:31"
status: transcrita
conteudo_id: 14714
video_id: "696859e4-c60e-4e40-8fbb-fd9016ec2a5c"
temas: []
---

# Arquitetura do DevContainer

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [VSCode e Devcontainer](f403-m06-vscode-e-devcontainer.md)

← [Exemplo com Docker Compose proprio](../m06-vscode-e-devcontainer/f403-m06-a04-exemplo-com-docker-compose-proprio.md) · [Ajuste do nome do projeto](../m06-vscode-e-devcontainer/f403-m06-a06-ajuste-do-nome-do-projeto.md) →

## Transcrição revisada pela plataforma

Continuando essa saga aqui do nosso curso de Docker para desenvolvimento, antes de a gente continuar a fazer outras coisas aqui com o DevContainer, agora que a gente já viu ali e entendeu como funcionam algumas coisas, eu quero explicar a arquitetura que está por trás do DevContainer, que vai ficar ainda mais clara toda essa mágica que está acontecendo aí.

Então, vamos aqui para a gente poder fazer alguns desenhos. Primeira coisa que nós devemos entender é que o VS Code trabalha na arquitetura cliente-servidor. Você vai ter um servidor, isso independente do sistema operacional, independente se tem DevContainer ou não.

Você vai olhar aqui na pasta do seu usuário, do seu sistema operacional, vai ter lá uma pastinha .vscode-server, que é onde está rodando o servidor do VS Code. E aqui nós temos todo o aparato, o Language Server, que permite que ele tenha suporte a várias linguagens sem que eu tenha que fazer rebuild da IDE inteira. Eu posso adicionar suporte a Rust, Go e etc. via as extensões ali, que acabam criando um novo server daquela linguagem para ele poder trabalhar.

O que seria o client? O client é a própria interface gráfica que abre ali, que é feita com Electron. Essa interface gráfica, que é o client, a UI com Electron, vai conectar com o VS Code Server.

O que acontece quando tem o DevContainer? Primeiro, ele vai pegar aquele manifesto do DevContainer JSON, que tem tudo o que ele vai fazer. E aí ele vai levantar o container segundo essa especificação que está aqui. Por isso que, como é uma especificação, qualquer IDE pode fazer a execução disso.

Inclusive, a gente consegue rodar isso online usando várias ferramentas. O próprio GitHub proveu uma ferramenta chamada GitHub Codespaces. Você pode alugar uma máquina só para você poder desenvolver com o seu VS Code, sem você ter, inclusive, o Docker instalado na máquina. Isso é muito legal. Muitas empresas têm utilizado Codespaces ou concorrentes dele.

Então, quando o container vai subir, ele vai utilizar a especificação do DevContainer e tudo mais. Mas o VS Code vai gerar essa pasta, .vscode-server, lá na raiz do seu usuário. O usuário corrente, se você está com root, ele vai colocar lá na raiz. Se você está com usuário não root, vai ser lá em /home/node, por exemplo, que é o que a gente está utilizando.

Quando você instala uma extensão, faz alguma configuração específica desse container, ela não vai para os settings ou para o VS Code Server da sua máquina. Ela fica dentro do container. A gente pode ver isso aqui, é bem legal. Vou voltar no diretório e fazer um ls -la. Olha quem está aqui, o .vscode-server.

Posso fazer um ls .vscode-server. Tem a pasta binária, data, extensions, cache, e podem ser criadas outras coisas também.

Então, na verdade, o que está acontecendo é que a gente tem aqui o VS Code Client, que é a interface com Electron, a UI com Electron, e ela se conecta remotamente, porque o container está sendo um processo totalmente isolado.

Essa arquitetura do VS Code permite que ele não só se conecte a containers, como você pode se conectar a um servidor via SSH, por exemplo, e desenvolver direto lá. Nós estamos desenvolvendo direto dentro do container, mas usando a UI que está rodando na máquina. Tudo isso com arquitetura cliente-servidor. É assim que acontece.

Por isso que, quando a gente abre agora os settings, profiles, ou melhor, Preferences Settings, você vai ver que existe o User, que são as configurações globais do VS Code. Às vezes você tem uma configuração global, mas não tem uma configuração local, então a configuração global prevalece sobre a local.

E você tem a configuração do seu container, que é aqui, ó, a configuração do seu container, e a do seu workspace. Qual é a diferença? Se você fizer alguma configuração no seu remote, ela vai lá para aquele VS Code Server. Para o workspace, ela vai acabar indo para cá. É como se eu criasse aqui um .vscode/settings.json.

Quer ver? Vamos pegar alguma coisa aqui de… Será que eu tenho alguma coisa de Python aqui? Não tem Python. De Jest aqui, acho que eu também não vou ter. É difícil pegar alguma coisa, mas a gente pode mudar, sei lá, vou ativar isso aqui. E ele colocou aqui. Deixa eu tirar isso aqui antes que eu tenha mudado qualquer coisa, já voltou para off.

Então, saber disso aqui também é importante para determinar suas configurações. O VS Code está rodando em ambientes diferentes: dentro do container, dentro da sua máquina. Tem essa história também com o Linux e o WSL, tem as configurações específicas do Linux e do WSL, mas é assim que acontece.

Então, o VS Code se conecta em qualquer lugar. Inclusive, você pode rodar o VS Code dentro do próprio browser. O VS Code funciona em qualquer lugar que você quiser. Inclusive dá para usar o Codespaces rodando o DevContainer, desenvolvendo no browser.

Não que você vá ter uma experiência muito bacana, porque muitas extensões não funcionam quando você está no browser, mas às vezes nem o VS Code instalado na sua máquina você tem. É uma ideia fantástica.

Por isso que ela chegou a ser a IDE mais popular entre os desenvolvedores hoje, justamente por toda essa flexibilidade e por ser pioneira na hora de criar algo como o DevContainer.

Então, vamos seguir a nossa saga. É isso. E até a próxima.

## Transcrição

**[00:00]** Salve Deus, beleza? Continuando essa saga aqui do nosso curso de Docker para desenvolvimento, antes da gente continuar a fazer outras coisas aqui com o DevContainer, agora que a gente já viu ali, entendeu como que funcionam algumas coisas, eu quero explicar a arquitetura que está por trás do DevContainer que vai ficar mais claro ainda toda essa mágica que está acontecendo aí. Então bora aqui para a gente poder fazer alguns desenhos. Primeira coisa que nós devemos entender é que o VS Code trabalha na arquitetura client-servidor. Você vai ter um servidor, isso dependente do sistema operacional, independente se tem DevContainer ou não.

**[00:54]** Você vai olhar aqui na pasta do seu usuário, do seu sistema operacional, vai ter lá uma pastinha .vscode-server, que é onde está rodando o servidor do VS Code. E aqui nós temos todo o aparato, o Language Server, que permite que ele tenha suporte a várias linguagens sem que eu tenha que fazer rebuild da IDE inteira posso adicionar suporte a Rust, Go e etc via as extensões ali que acabam criando um novo server ali daquela linguagem para ele poder trabalhar então, o que seria o client? o client é a própria interface gráfica que abre ali, que é feita com o Electron. Então, essa interface gráfica que é o client, UI com Electron, vai conectar com o VS Code Server.

**[01:46]** Então o que acontece quando tem o DevContainer? Primeiro, ele vai pegar aquele manifesto do DevContainer JSON, que tem tudo o que ele vai fazer. E aí ele vai levantar o container segundo essa especificação que está aqui. Por isso que como é uma especificação, qualquer IDE pode fazer a execução disso. Inclusive, a gente consegue rodar isso online usando várias ferramentas e o próprio GitHub proveu uma ferramenta chamada de GitHub Codespace você pode alugar uma máquina só pra você poder desenvolver local com o seu VS Code sem você ter inclusive o documento instalado na máquina, isso é muito legal, muitas empresas tem utilizado Codespaces ou concorrentes dele.

**[02:47]** Então, quando o container aqui vai subir, ele vai utilizar aqui a especificação do devcontainer e tudo mais, mas aí o VS Code vai gerar essa pastinha, VS Code Server, lá na raiz do seu usuário. O usuário corrente, se você está com root, ele vai colocar lá na raiz. Se você está com usuário não root, vai ser lá no barra home, barra node, por exemplo, que é o que a gente está utilizando. Então, quando você instala uma extensão, faz alguma configuração específica desse container ela não vai para os settings ou para o VS Code Server da sua máquina ele fica dentro do container a gente pode ver isso aqui é bem legal vou voltar no diretório fazer um ls-la. Olha quem está aqui, o VS Code Server.

**[03:47]** Então, posso fazer um ls-vscodeserver, tem a pasta binária, data, extensions, extensions, cache, e pode ser criado outras coisas também. Então, na verdade, o que está acontecendo é que a gente tem aqui o VS Code Client, que é a interface com o Electron, UI com o Electron, ela se conecta remoto, porque o container está sendo um processo totalmente isolado. Essa arquitetura do VSCode permite que ele não só se conecte a containers, como você pode conectar num servidor via SSH, por exemplo, e desenvolver direto lá. Então nós estamos desenvolvendo direto dentro do container mas usando a UI que está rodando na máquina.

**[04:47]** Então, tudo isso com arquitetura cliente-servidor. É assim que acontece. Por isso que quando a gente abre aqui agora os settings, profiles, ou melhor, preference settings, você vai ver que existe o user, ou melhor, Preferences Settings, você vai ver que existe o User, que é as configurações globais do VS Code. Às vezes, se você tiver uma configuração global, mas não tem uma configuração local, então a configuração global prevalece sobre a local. Aí você tem a configuração do seu container, tá? Que é aqui, ó. Configuração do seu container e do seu workspace.

**[05:33]** Qual a diferença? Se você fizer alguma configuração no seu remote, ela vai lá para aquele VS Code Server. Para o workspace, ela vai acabar indo para cá. É como se eu criasse aqui um ponto VSCode mais o settings.json. Quer ver? Vamos pegar alguma coisa aqui de... Será que eu tenho alguma coisa de Python aqui? Não tem Python. De Jest aqui, acho que eu também não vou ter. É difícil pegar alguma coisa, mas a gente pode mudar, sei lá, vou ativar isso aqui. Aí, ó. Ele colocou aqui. Deixa eu tirar isso aqui antes que eu tenha mudado qualquer coisa, já voltou para off. Então, saber disso aqui também é importante para determinar suas configurações.

**[06:30]** O VS Code está rodando em ambientes diferentes, dentro do container, dentro da sua máquina, tem essa história também com o Linux e o WSL, tem as configurações específicas do Linux e do WSL, mas é assim que acontece. tem as configurações específicas do Linux, do WSL, mas é assim que acontece. Então, o VS Code se conecta em qualquer lugar, inclusive você pode rodar o VS Code dentro do próprio browser. O VS Code funciona em qualquer lugar que você quiser. Inclusive dá para usar o Code Spaces rodando o Dev Container, desenvolvendo no browser. Não que você vai ter uma experiência muito bacana, muitas extensões não funcionam quando você está no browser, mas às vezes nem o VS Code instalado na sua máquina você tem. Então, é uma ideia fantástica, por isso que ela chegou a ser a ideia mais popular entre os desenvolvedores hoje, justamente por toda essa flexibilidade de ser pioneiro na hora de criar algo como o DevContainer. Maravilha, pessoal. Então, vamos seguir a nossa saga. É isso aí. E até a próxima.

---

← [Exemplo com Docker Compose proprio](../m06-vscode-e-devcontainer/f403-m06-a04-exemplo-com-docker-compose-proprio.md) · [Ajuste do nome do projeto](../m06-vscode-e-devcontainer/f403-m06-a06-ajuste-do-nome-do-projeto.md) →
