---
tipo: aula
curso: "Analista de Dados"
disciplina: "Linux na Prática: S.O. mais Utilizado no Mercado"
modulo: "Ambiente Python e Compartilhamento de Arquivos"
aula: 3
titulo: "Instalação de Adicionais de Convidado do VirtualBOX"
duracao: "05:55"
status: transcrita
conteudo_id: 64654
video_id: "d7416f98-302a-4c77-a568-c45ef19749ed"
temas: []
---

# Instalação de Adicionais de Convidado do VirtualBOX

[Analista de Dados](../../00-analista-de-dados.md) › [Linux na Prática: S.O. mais Utilizado no Mercado](../da16-linux-na-pratica-s-o-mais-utilizado-no.md) › [Ambiente Python e Compartilhamento de Arquivos](da16-m04-ambiente-python-e-compartilhamento-de.md)

← [Editor no Terminal – Micro](../m04-ambiente-python-e-compartilhamento-de/da16-m04-a02-editor-no-terminal-micro.md) · [Utilizando Adicionais de Convidado do VirtualBox](../m04-ambiente-python-e-compartilhamento-de/da16-m04-a04-utilizando-adicionais-de-convidado-do-virtualbox.md) →

Material: <https://drive.google.com/file/d/1j1cRAANKIgCWvW2KLccGKiALSt9AgAYG/view?usp=sharing>

## Transcrição

**[00:00]** Olá, muito bem-vindos novamente ao nosso curso de Linux e agora vamos instalar os adicionais de convidado para a máquina virtual do VirtualBox, que vai possibilitar, dentre outras coisas, o compartilhamento de arquivos com facilidade entre a máquina virtual e o host, no caso o nosso sistema Windows. E também vai possibilitar a gente colocar a máquina virtual em tela cheia, ocupando uma resolução correta a tela completa. Então vamos lá, para fazer isso a gente precisa primeiro garantir que a nossa base de dados está atualizada, então sudo apt-update base de dados para pegar a última versão dos pacotes, é um costume normalmente que você faz de sempre atualizar isso quando vai instalar alguma coisa nova.

**[00:52]** E além disso vamos garantir que os pacotes que estão na máquina virtual estejam na sua última versão, então vamos fazer um upgrade, sudo apt-upgrade aí ele diz aí que vai baixar uns 75 MB, vamos esperar um pouquinho. Pronto, aqui na minha máquina virtual terminou, demorou um bocadinho, tá? E vamos fazer outro comando agora para instalar as dependências necessárias, então vai ser primeiro build essential, que garante que nós vamos ter o compilador da linguagem C que a gente necessita para instalar o VirtualBox, DKMS e tem também Linux, headers, traço, aí o sinal do dólar e aqui dentro do parênteses uname-r aí ele vai baixar mais 50 e 4 MB, tá? Esse comando está especificado na portilha, ele é um tanto longo, mas está lá especificado na portilha.

**[01:49]** Pronto, fez a instalação, tudo ok, vou fechar aqui o terminal por enquanto, e aí o que eu vou fazer? Para instalar os adicionais convidados, a gente vai precisar inserir uma imagem de CD fornecida pelo pessoal do VirtualBox, então a gente vai aqui em dispositivos na máquina virtual e inserir imagem de CD dos adicionais para convidados aqui vai aparecer a imagem de um CD azul, e se você deixar o mouse por algum tempo em cima, vai aparecer o VirtualBox Guest Additions ISO o Lombuten encarou que você inserir um CD, como a imagem de CD está sendo usada para simular um CD, ele encarou que você inserir um CD, então vamos apertar aqui ok e ele abre no gerenciador de arquivos, se não tivesse acontecido isso, você iria aqui em gerenciador de arquivos e veria que tem o que? VBox, Guest, não sei das quantas, clica aqui a gente poderia ir pela linha de comando nesse diretório, barra média, Daniel, VBox, Guest, 716, mas eu vou fazer o seguinte, facilitar a minha vida, já que eu estou aqui no gerenciador de arquivos e aqui direto, botão direito e abrir o terminal, então já estou no diretório correto, e aí eu vou verificar com o LS, aparece uma série de coisas, e o que a gente quer é executar esse comando aqui mas a gente quer executar esse comando como administrador, então sudo, eu começo, ponto, barra, porque eu estou no diretório atual, esse comando, V, B, maiúsculo, aperto o tab para ver se ele completa um pouquinho, L maiúsculo, aperto o tab, ele completa mais um pouco, ponto run então aperta, bota a minha senha, e aí ele vai demorar um pouquinho porque ele vai usar aquelas dependências que a gente instalou para poder compilar os módulos do VirtualBox, que é uma espécie de plugin que é colocado no Linux para que você consiga ter compartilhamento de arquivos e também você colocar a tela em tela cheia

**[03:51]** além de outras coisas, por exemplo, você pode habilitar a aceleração 3D, se você for utilizar algum programa que precise disso, bom, terminou de compilar, parece que deu certo, eu vou reiniciar, o correto é que você reinicia aqui para garantir que os módulos vão ser todos carregados, então vou fechar tudo aqui, botar para a máquina virtual, reiniciar, bom, demorou um pouquinho, mas a máquina virtual iniciou, reiniciou, e eu já fiz o login aí vamos notar se tem alguma coisa diferente, vou maximizar aqui a janela, e você vai observar que agora o Linux está ocupando um espaço muito maior, e se eu apertar a tecla CTRL F, ele ocupa toda a tela, tá, aí fica muito mais confortável agora da gente utilizar então para garantir que o que eu quero foi feito, eu vou verificar se um módulo específico do kernel foi carregado, para listar todos os módulos do kernel, todos esses plugins, digamos assim, é equivalente ao driver do Windows, se os nossos drivers, digamos assim, foram carregados, eu boto o comando lsmod, só que tem um monte de drivers aqui, tá, então eu vou usar o pipe, que a gente aprendeu em outra aula, com o comando grep, e eu vou botar o módulo que eu quero que apareça, o vboxguest, e aí apareceu, tá, então ele filtrou a linha que tem o vboxguest, ele deve estar aqui no meio dessa bagunça aqui, se você quiser fazer o lsmod procurar, você vai achar, mas como eu usei o grep, fiz o filtro e facilitou a minha vida, então tá aí, eu garanti que os adicionais de convidados estão instalados, e na próxima aula nós vamos ver como utilizar esses adicionais de convidados para compartilhamento de arquivos, tá,

**[05:32]** e também do clipboard, tá, para você fazer o ctrl-c de texto no Windows e fazer o ctrl-v dentro do Linux, que vai facilitar para caramba quando você estiver fazendo essa migração para o Linux, porque você pode pegar coisas que você tem no Windows e jogar para dentro do Linux e utilizar, tá certo, então a gente vai fazer isso na próxima aula.

---

← [Editor no Terminal – Micro](../m04-ambiente-python-e-compartilhamento-de/da16-m04-a02-editor-no-terminal-micro.md) · [Utilizando Adicionais de Convidado do VirtualBox](../m04-ambiente-python-e-compartilhamento-de/da16-m04-a04-utilizando-adicionais-de-convidado-do-virtualbox.md) →
