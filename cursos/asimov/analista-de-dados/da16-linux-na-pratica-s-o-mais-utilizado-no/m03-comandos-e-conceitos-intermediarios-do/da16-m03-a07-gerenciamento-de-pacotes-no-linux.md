---
tipo: aula
curso: "Analista de Dados"
disciplina: "Linux na Prática: S.O. mais Utilizado no Mercado"
modulo: "Comandos e Conceitos Intermediários do Linux"
aula: 7
titulo: "Gerenciamento de Pacotes no Linux"
duracao: "07:32"
status: transcrita
conteudo_id: 64649
video_id: "68f9c4c9-f8ac-40ff-9f48-eed79c6926c0"
temas: []
---

# Gerenciamento de Pacotes no Linux

[Analista de Dados](../../00-analista-de-dados.md) › [Linux na Prática: S.O. mais Utilizado no Mercado](../da16-linux-na-pratica-s-o-mais-utilizado-no.md) › [Comandos e Conceitos Intermediários do Linux](da16-m03-comandos-e-conceitos-intermediarios-do.md)

← [Gerenciamento de Usuários e Grupos no Linux](../m03-comandos-e-conceitos-intermediarios-do/da16-m03-a06-gerenciamento-de-usuarios-e-grupos-no-linux.md) · [Usando Documentação de Comandos](../m03-comandos-e-conceitos-intermediarios-do/da16-m03-a08-usando-documentacao-de-comandos.md) →

Material: <https://drive.google.com/file/d/1j1cRAANKIgCWvW2KLccGKiALSt9AgAYG/view?usp=sharing>

## Transcrição

**[00:00]** Olá, muito bem-vindos ao nosso curso de Linux e agora vamos fazer gerenciamento de pacotes. Pacotes são parecido com arquivo compactado, um arquivo zip, onde você tem um programa, arquivos de configuração e arquivos de documentação. Então, esses pacotes, quando você instala, você instala os programas do Linux. Então, como é que você instala pacotes no Linux? Primeiro, antes de tudo, você tem que atualizar um banco de dados que fica na sua máquina, na sua máquina virtual, que tem referência para onde estão na internet todos esses pacotes. Esses pacotes são todos pacotes verificados pelo pessoal da distribuição, usando o comando apt, você só pega pacotes que são verificados, não tem problema de malware ou vírus, esse tipo de coisa.

**[00:47]** Então, você atualiza com o comando apt update, com a opção update e você precisa do sudo, porque você precisa de privilégio de administrador. Então, vamos lá, eu já tinha feito o sudo há pouco tempo, então eu não pedi o password. Aí, você vai verificar que ele vai começar a visitar uma série de links e atualizar essa base de dados. Ele colocou só alguns links, porque a base de dados já está atualizada, senão ele fica baixando um monte de coisa. Então, você pode agora instalar um programa se você quiser, vamos fazer primeiro a busca desse programa. Como é que eu faço a busca? Para verificar qual pacote, qual nome de pacote eu preciso. Por exemplo, tem um programa bem legal de edição de imagens chamado DIMP, então eu faço apt com a opção search e boto aqui DIMP, então tudo que tem essa palavra DIMP vai aparecer na busca.

**[01:42]** Então, eu vou subindo tudo que tem a ver com o DIMP ou com a palavra DIMP, às vezes não é a palavra propriamente dita. Então, eu vou olhando aqui na lista, eu espero que o DIMP comece com DIMP mesmo a palavra. Aí tem algumas coisas como DIMP plugin, DIMP lens, DIMP help, mas o que eu quero é alguma coisa que comece com DIMP e seja mais simples, como simplesmente DIMP, programa de manipulação de imagens. Esses aqui estão dizendo que é plugin, que é outras coisas, então é só mesmo DIMP realmente. Alguns pacotes tem um nome diferente, tem um nome DIMP traço alguma coisa, mas esse pacote é bem simples, então é somente DIMP. Então, eu vou trocar agora o subcomando, a opção search por install, e aí ele vai fazer o que? Ele vai lá no repositório, que é esse site da distribuição Linux, vai pegar o software para a gente e vai fazer todo o processo de instalação.

**[02:36]** Então, isso vai ser bem automático, bem mais fácil do que fazer instalação no Windows. Só que você veja que quando eu faço isso, ele vai pedir permissão, sim ou não, se eu vou instalar. Diz que ele precisa baixar uma certa quantidade de arquivos, eu já tinha instalado ele em outro momento, então ele está baixando menos arquivos, do que vai acontecer provavelmente na sua máquina. Na sua máquina provavelmente vai baixar mais, porque esses arquivos eu já tenho na minha máquina. Ele vai instalar esses aqui, ele sugere instalar esses outros se você quiser, e está dizendo que esses novos pacotes serão instalados. Então, dá prosseguimento, e diz que vai ocupar 183 megabytes a mais. Então, ele está fazendo todo o processo de instalação para a gente, está baixando mais alguma coisa, e agora com essa barrinha de progresso, ele está fazendo realmente a instalação.

**[03:24]** Já baixou tudo o que precisava. Não interrompa a instalação, sempre deixe instalar para você não ficar em um estado em que tem um software que não está instalado corretamente, e é bem chato de recuperar isso. É possível, mas é chato. Vamos verificar se esse tal de GIMP foi instalado. Ele deve estar na parte de gráficos. Está aqui, o GIMP não estava antes, agora está. Posso executar. Beleza, está aqui o programa. Funcionando, ótimo. Agora, eu me arrependi, eu não quero mais o GIMP. O que é que eu vou fazer? Eu vou removê-lo. Como é que eu faço? sudo apt remove GIMP Aí ele diz que ele vai remover esses pacotes somente, né? E ele diz que somente 20 MB de espaço serão liberados. Mas ele tinha dito que era 130 e alguma coisa, né? Que era consumido. É que é o seguinte, que às vezes um pacote que é utilizado na instalação do GIMP, ele pode ser utilizado ou como um pacote obrigatório, ou como um pacote opcional.

**[04:21]** Como por exemplo um manual, alguma coisa assim. De outros programas, tá? Então, às vezes quando você vai desinstalar, ele não desinstala tudo o que você instalou. Ele desinstala só o programa principal. E aí você começa com o tempo a ficar com essa distribuição com muita coisa que você não precisa. Ele removeu o programa tranquilamente, o GIMP desapareceu. Mas ele deixou esses vestígios. Então, de vez em quando na sua distribuição, você pode fazer o sudo apt auto remove. Auto remove. O que é que esse auto remove faz? Ele começa a pegar pacotes que são meio que offals. Eles não são necessários para que os programas que estão instalados rodem. Então, você faz esse auto remove. E apareceu aí um bocado de coisa para tirar. 113 MB que não são necessários.

**[05:08]** Então, aí dão uma limpada mais no sistema. Na instalação ficou mais leve agora. Tá certo? Então, você aprendeu até agora. Atualizar o banco de dados, de pacotes. Procurar por um pacote com o comando apt search. Instalar um pacote com apt install. E remover o pacote com apt remove. E remover algum resíduo com apt auto remove. O último comando que eu queria comentar aqui com vocês. Existem vários outros comandos do apt. Outras opções para o apt. Mas o último que eu queria comentar aqui é um que é muito importante. Você sempre tem que deixar a sua distribuição Linux atualizada. Por questão de segurança. A mesma coisa com o Windows. Você não deixa o Windows Update habilitado para ele atualizar.

**[05:53]** Só que no Linux essa coisa não é automática. Ele não atualiza automaticamente. Ele pode até te avisar que tem pacotes que precisam ser atualizados. Por exemplo, nesse Lumbuta. Ele coloca no lado direito aqui. No menu que tem para ser atualizado esses pacotes todos. E pela linha de comando como é que você faz essa atualização? Primeiro garanta que a sua base de dados está realmente atualizada. Faz um apt update. Para ver todos os pacotes que estão para serem atualizados. Bota apt-list ---upgradeable Ele dá até a pista aqui para você. É esse monte de coisa que ele vai baixar. E aí vamos fazer a atualização mesmo.

**[06:39]** É sudo apt upgrade E aí ele vai demorar um bocadinho para fazer essa atualização. Ele disse que é preciso baixar 79,7 MB. E aí vai passar um tempinho. E com a mágica da edição ele vai pular essa parte. E vamos ver o resultado final. Ele terminou de atualizar. Isso significa que a sua distribuição está totalmente atualizada. E possivelmente livre de riscos. Porque você sempre tem que manter o seu sistema atualizado. Finalizando aqui nossa aula. Você aprendeu instalar, desinstalar programas. Procurar por programas. E atualizar o seu sistema. Então na próxima aula a gente vai ver Como é que é a parte de documentação do Linux. Porque a gente tem tantos programas, tantas opções para explorar.

**[07:25]** Mas para a gente não se perder nisso. É bom ter uma documentação. Então na próxima aula a gente vai ver isso. Até a próxima aula.

---

← [Gerenciamento de Usuários e Grupos no Linux](../m03-comandos-e-conceitos-intermediarios-do/da16-m03-a06-gerenciamento-de-usuarios-e-grupos-no-linux.md) · [Usando Documentação de Comandos](../m03-comandos-e-conceitos-intermediarios-do/da16-m03-a08-usando-documentacao-de-comandos.md) →
