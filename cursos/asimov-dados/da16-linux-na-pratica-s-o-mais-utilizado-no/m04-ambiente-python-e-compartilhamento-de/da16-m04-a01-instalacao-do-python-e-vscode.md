---
tipo: aula
curso: "Analista de Dados"
disciplina: "Linux na Prática: S.O. mais Utilizado no Mercado"
modulo: "Ambiente Python e Compartilhamento de Arquivos"
aula: 1
titulo: "Instalação do Python e VScode"
duracao: "05:01"
status: transcrita
conteudo_id: 64652
video_id: "b658b0ea-7dfb-4025-8b63-d385990e9838"
temas: []
---

# Instalação do Python e VScode

[Analista de Dados](../../00-analista-de-dados.md) › [Linux na Prática: S.O. mais Utilizado no Mercado](../da16-linux-na-pratica-s-o-mais-utilizado-no.md) › [Ambiente Python e Compartilhamento de Arquivos](da16-m04-ambiente-python-e-compartilhamento-de.md)

← [Quiz 3 – Comandos e Conceitos Intermediários do Linux](../m03-comandos-e-conceitos-intermediarios-do/da16-m03-a10-quiz-3-comandos-e-conceitos-intermediarios-do.md) · [Editor no Terminal – Micro](../m04-ambiente-python-e-compartilhamento-de/da16-m04-a02-editor-no-terminal-micro.md) →

Material: <https://drive.google.com/file/d/1j1cRAANKIgCWvW2KLccGKiALSt9AgAYG/view?usp=sharing>

## Transcrição

**[00:00]** Olá novamente, bem-vindos ao nosso curso de Linux e agora vamos ver como instalar um ambiente básico para o desenvolvimento do Python e o nosso querido VS Code. Então a primeira coisa que a gente vai fazer é instalar o ambiente básico de Python. Para isso eu vou usar o comando sudo junto com apt para atualizar nossa base de dados dos repositórios de aplicativo. Então sudo apt update Aí ele pergunta o password, ok. Demora um pouquinho para puxar a atualização para que a gente possa atualizar e ter a última versão do Python, a última versão disponível para o Lumbuto. Aí agora sim eu vou instalar usando o apt, install o Python. Versão 3, ele vai pegar a última da versão 3, se não me engano a 3.12.

**[00:51]** A última disponível no Lumbuto, mas pode ter outras versões mais atualizadas. E também o pacote para ambientes virtualizados isolados do Python, que é o venv. Então Python 3 e Python 3-venv. Ele vai, instala, ele acaba puxando mais alguns pacotes que são dependências. Aí agora eu vou verificar se o Python 3 foi instalado. Ok, tá certo, Python 3.12, aperta ctrl D para sair e vou verificar se o venv foi instalado corretamente. Para isso eu vou botar Python 3, carregar o módulo venv e pedir para ele criar um ambiente virtualizado em venv, um diretório venv. Demoram alguns segundos e eu tenho um diretório agora venv. Vamos ativar esse ambiente virtualizado com o comando do bash src venv, que é o diretório que a gente está vendo. Dentro desse diretório tem uma pasta bin e dentro dele o script de ativação, activate.

**[01:52]** E aí eu aperto aqui enter e vou verificar que ele apareceu aqui no bash src venv, que significa que o ambiente virtualizado foi carregado. Beleza, essa parte está completa. Agora vamos para o navegador, no caso aqui o Firefox, e procurar por vs code. Então o vs code, a bota aqui em downloads. Então aqui nessa parte de downloads do Visual Studio Code, o vs code, você vai exatamente em deb, que ele vai baixar o pacote certo, que é um pacote de Linux 64 bits. Então espera um pouquinho, ele vai começar a baixar. Está baixando e o interessante é que tem no finalzinho amd64.deb, que é um pacote debian, porque o Lumbuto, assim como o Lumbuto e outras distribuições, não todas, claro, algumas são baseadas na distribuição debian, por isso esse nome deb. Vamos aqui no gerenciador de arquivos, na parte de downloads, está aqui o teu download. A maneira fácil de instalar é apertar o botão direito, abrir o terminal aqui, já vai estar na parte downloads, já pulou para a pasta certa. Vamos botar o ls, está ok. Então para instalar o vs code vamos fazer sudo apt install, só que em vez de passar o nome do pacote, eu vou passar o nome do arquivo, porque eu não tenho o vs code nos repositórios do Lumbuto, então preciso baixar manualmente, como acabei fazendo, e aí instalando usando o arquivo, o caminho do arquivo, que é ponto, que é diretório atual, barra, code. Só que eu aperto o tab para completar o nome.

**[03:30]** Aperto o enter, senha e vamos lá. Demora alguns segundos para fazer a instalação, porque é um arquivo grande. Aí aparece essa tela que te pede a seguinte confirmação, para você adicionar repositórios e chave de assinatura da Microsoft, que veja bem, o vs code não está presente nos repositórios do Lumbuto, então eu tenho o vs code que eu baixei da Microsoft, aí estou instalando, só que eu vou precisar depois de atualizações, quando eu fizer aquele sudo apt update, depois sudo apt upgrade, para ele atualizar a distribuição, eu quero que ele atualize o vs code também, então para não ficar fazendo esse papel de ir lá buscar o vs code na unha, com o navegador, eu vou adicionar o repositório da Microsoft aqui no meu sistema, junto com a chave de assinatura, para garantir que é seguro, para que depois, quando fizer a atualização, o meu sistema vai buscar no repositório da Microsoft sozinho. Então apertar aqui sim. Pronto, ele terminou de instalar, pode fechar o terminal e vamos verificar se ele instalou o vs code corretamente.

**[04:35]** Menu, desenvolvimento, Visual Studio Code, ele apareceu aqui, vamos ver se ele executa. Então como você pôde observar, a gente conseguiu instalar o vs code tranquilamente, e conseguimos instalar o Python 3 e o pacote de virtualização do Python 3. Então a gente já tem agora um ambiente mínimo para o desenvolvimento do Python. Então a gente fica aqui nessa aula e até a próxima.

---

← [Quiz 3 – Comandos e Conceitos Intermediários do Linux](../m03-comandos-e-conceitos-intermediarios-do/da16-m03-a10-quiz-3-comandos-e-conceitos-intermediarios-do.md) · [Editor no Terminal – Micro](../m04-ambiente-python-e-compartilhamento-de/da16-m04-a02-editor-no-terminal-micro.md) →
