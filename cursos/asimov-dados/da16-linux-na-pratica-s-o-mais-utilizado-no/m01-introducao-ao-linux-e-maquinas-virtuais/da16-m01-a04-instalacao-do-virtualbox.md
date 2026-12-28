---
tipo: aula
curso: "Analista de Dados"
disciplina: "Linux na Prática: S.O. mais Utilizado no Mercado"
modulo: "Introdução ao Linux e Máquinas Virtuais"
aula: 4
titulo: "Instalação do VirtualBox"
duracao: "07:32"
status: transcrita
conteudo_id: 64633
video_id: "afaec22e-0ab4-4262-80de-defa89211cc7"
temas: []
---

# Instalação do VirtualBox

[Analista de Dados](../../00-analista-de-dados.md) › [Linux na Prática: S.O. mais Utilizado no Mercado](../da16-linux-na-pratica-s-o-mais-utilizado-no.md) › [Introdução ao Linux e Máquinas Virtuais](da16-m01-introducao-ao-linux-e-maquinas-virtuais.md)

← [Máquina Virtual](../m01-introducao-ao-linux-e-maquinas-virtuais/da16-m01-a03-maquina-virtual.md) · [Configurando VM no VirtualBox](../m01-introducao-ao-linux-e-maquinas-virtuais/da16-m01-a05-configurando-vm-no-virtualbox.md) →

Material: <https://drive.google.com/file/d/1j1cRAANKIgCWvW2KLccGKiALSt9AgAYG/view?usp=sharing>

## Transcrição

**[00:00]** Olá, bem-vindos novamente a nossa aula de Linux. Então, como prometido, vamos fazer aqui a instalação do VirtualBox. Mas antes de fazer a instalação, nós temos que verificar os pré-requisitos. Então, o pré-requisito aqui é que você tenha um sistema operacional Windows 10 ou superior, pode ser o 10 ou o 11, e uma máquina de 64 bits. Você tem que ter uma quantidade suficiente de memória. É interessante que você tenha pelo menos 8 GB de memória. Dá para fazer com menos, dá, mas aí você vai notar que vai ficar tudo muito lento, porque você vai estar rodando seu sistema operacional Windows, mais um outro sistema operacional dentro de uma máquina virtual, então isso pesa. E você tem um espaço suficiente no HD. A máquina virtual vai consumir alguma coisa entre 20, 25 e 50 GB, então é bom que você tenha um espaço suficiente.

**[00:50]** Então vamos lá, vamos começar com o primeiro pré-requisito. O primeiro pré-requisito... Aliás, o pré-requisito de instalação, que os outros pré-requisitos eu acabei de falar, é o Microsoft Visual C++ Redistributable. O que é isso aqui? É um pacote da Microsoft que tem uma série de DLLs que são necessários para um monte de aplicativos que são feitos usando provavelmente o Visual C++. Então, provavelmente você tem isso já instalado na sua máquina, se você já tem o Windows instalado há algum tempo, porque muitos aplicativos dependem desse pacote. Então, assumindo que você fez uma instalação recente e talvez você não tenha esse pré-requisito, vamos fazer a instalação dele. Então você vai fazer a busca no Google, Microsoft Visual C++ Redistributable, e provavelmente vai ser o primeiro link, como está aparecendo aqui para mim.

**[01:35]** Eu tenho um link na postila, o link de download direto, mas links tendem a morrer, então vamos seguir assim como uma busca mesmo. Aqui no site da Microsoft está aqui, o download mais recente do pacote Redistribuível do Microsoft Visual C++. Aí você vai descendo, tem aqui o x64, que é o seu processador de 64 bits, então vamos baixar isso daqui. Foi esse link que eu coloquei na postila, está igualzinho por enquanto, mas links tendem a morrer. Então baixando, baixou, vamos fazer a instalação. Então vamos abrir aqui o Explorer e na parte Downloads está aqui o nosso executável. Então vamos executar, clique duplo. A primeira coisa que vai acontecer é o License Agreement, que aparece em todos os softwares que você vai instalar praticamente.

**[02:22]** A licença, você vai concordar com as condições e termos e apertar Instalar. Aí você tem que ser administrador da máquina. Normalmente os usuários do Windows em casa são os administradores da máquina, então você sendo administrador da máquina vai aparecer essa janela e você vai apertar Sim. Pronto, a instalação foi feita. Então o necessário para instalar o VirtualBox já está cumprido. Agora vamos baixar o próprio VirtualBox. Então vamos novamente no Google, botar aqui VirtualBox. Vai estar aqui VirtualBox, é da Oracle, virtualbox.org. Eu vou logo em Downloads aqui, acho que já deve pular para o link correto. Eu também botei link direto para o instalador do VirtualBox lá na postila, mas links morrem, então vamos aqui.

**[03:10]** Apareceu aqui o Windows Hosts, então é o que a gente quer. Olha, veja que o VirtualBox também tem para Mac, também tem para Linux e outros sistemas operacionais. Mas eu estou cobrindo aqui a instalação no Windows, que é tipo 90% ou mais das pessoas usam esse sistema. Quem usa Linux meio que talvez não precise, porque já está com o Linux, para que eu vou querer uma máquina virtual Linux? Eu faço isso de vez em quando, eu rodo no Linux e tenho uma máquina virtual Linux também, mas é mais para experimentação. E aí também tem o do macOS, mas eu vou cobrir aqui a instalação do Windows. Vamos lá, baixando, clica, ele vai baixar, demora só um pouquinho. Bom, ele terminou de baixar, então nós vamos lá de novo na parte de Downloads e está aparecendo aqui o VirtualBox 7.1.6, a versão mais atual.

**[03:55]** Então clique duplo também, fácil de instalar, você tem que ser administrador do sistema. Se essa janela não aparecer, dê algum erro, provavelmente é porque você não é administrador do sistema, então tem que pedir para quem é. Então aperta aqui sim, aí vai aparecer essa janela, aperta Next. Você tem que concordar com tudo da licença também, outro License Agreement está aqui, aí eu aperto I Accept, Next, e aperta Next novamente. Ele vai aparecer essa mensagem aqui de alerta, que é o seguinte, na hora que você vai fazer a instalação, o VirtualBox vai criar uma espécie de rede virtual, algo assim, e nessa hora ele vai derrubar a internet dessa máquina que você está instalando, não é de todas as máquinas da sua casa, não.

**[04:41]** Dessa máquina que você está instalando ele vai derrubar a internet por alguns segundos. Então aí se você tiver que fazer download de alguma coisa paralela, fique sabendo disso. Sei lá, está fazendo um download de um programa bem grande, um software bem grande, então não é a hora de você fazer isso, porque ele vai parar a internet. Então vamos lá, aperta Yes, OK. E aí ele fala que está faltando algumas dependências de Python, o Intel 2 API, isso aqui é mais provavelmente para quem vai controlar o VirtualBox usando uma API própria deles. Não é o nosso caso, a gente só vai utilizar, então vai programar o VirtualBox. Então aperta aqui Yes, deixa tudo selecionado, porque ele vai criar associação de arquivos, menu iniciar, menu no desktop e por aí vai. Fica bem legal de acessar o VirtualBox assim.

**[05:27]** Next, e agora Install. Vamos lá, instalando. A instalação é rápida na maioria das máquinas. Aí fica aparecendo umas janelinhas no canto assim, isso é normal, tranquilo. Aí aparece aqui a opção de você inicializar o VirtualBox logo com a finalização da instalação. Então aperta aqui Finish e ele vai inicializar o VirtualBox. Ele apareceu aqui no canto, ele não apareceu a janela maximizada para mim, apareceu aqui no cantinho. Beleza, então aqui está a instalação do VirtualBox completa. Então a gente fez a verificação de dependências, você verificou que você tem um Windows 10, você tem em torno de 8 GB de memória RAM, pode ser mais, menos, dá para fazer, mas você vai começar a sentir que sua máquina vai ficar muito lenta, porque o Windows já consome muita memória, então 8 GB para cima.

**[06:15]** Eu sugiro o ideal que você tenha 16 GB de RAM, aí você vai ter uma paz de espírito, tranquilidade de ter os dois sistemas operacionais funcionando ao mesmo tempo. O Windows no core, no núcleo do seu processador, funcionando bem direitinho no processador, e o Linux funcionando na máquina virtual, então vai ser bem tranquilo 16 GB. 8 GB dá para levar tranquilo, agora menos que isso você vai ter muita dor de cabeça, você também tem que ter quantidade suficiente de HD, então deixa aí uns 50 GB para você ter bem tranquilidade. Tem aqueles arquivos velhos que você não precisa mais, um joguinho que você não joga muito tempo, instala isso para você ganhar espaço, se for o caso, e a máquina ser 64 bits, de 32 bits não vai dar certo para a gente, tem que ser 64 bits a máquina.

**[07:02]** Praticamente todas as máquinas atuais são 64 bits, acho que 99,9%, é muito difícil encontrar máquina hoje de 32 bits, coisa já considerada arcaica. E aí a gente instalou o Visual C++, a dependência do Visual C++, melhor dizendo, não é o Visual C++ completo, porque ele é bem grande, é só as DLLs e o VirtualBox. Então a partir daqui a gente vai configurar, que vai ser na próxima aula, a máquina virtual Linux, com bastante detalhes e algumas dicas que nem na apostila tem. Então até a próxima aula.

---

← [Máquina Virtual](../m01-introducao-ao-linux-e-maquinas-virtuais/da16-m01-a03-maquina-virtual.md) · [Configurando VM no VirtualBox](../m01-introducao-ao-linux-e-maquinas-virtuais/da16-m01-a05-configurando-vm-no-virtualbox.md) →
