---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Linux"
modulo: "Introdução"
aula: 3
titulo: "Como é o sistema de arquivos no Linux"
duracao: "05:42"
status: transcrita
conteudo_id: 12
video_id: "caa5bea4-5025-4546-96d8-b0608ae0de34"
temas: []
---

# Como é o sistema de arquivos no Linux

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Linux](../dp03-linux.md) › [Introdução](dp03-m01-introducao.md)

← [O que é um sistema operacional e o Linux ?](../m01-introducao/dp03-m01-a02-o-que-e-um-sistema-operacional-e-o-linux.md) · [Comandos Básicos](../m02-comandos-no-linux/dp03-m02-a01-comandos-basicos.md) →

## Transcrição

**[00:00]** Bom, então agora que você já sabe o que é um sistema operacional, o que é o Linux, vamos entender também como funciona a distribuição de arquivos e diretórios do sistema de arquivos do Linux. Porque se você comparar o Windows e o Linux, cada um deles tem a sua estrutura de diretórios. No Windows eu tenho C2.0, D2.0, E2.0, tem a pasta Windows dentro do C2.0, dentro dela eu tenho C dois pontos de dois pontos é dois pontos tem a pasta Windows dentro dos seus pontos dentro dela tem um sistema 32 tem vários diretórios lá tem um arquivo de programas para fazer instalação dos meus softwares no Windows e no Linux é totalmente diferente não trabalho dessa mesma forma no Linux que no Linux eu tenho uma estrutura principal, que é o barra, e eu tenho os subdiretórios abaixo dele para formar a minha estrutura.

**[00:53]** E no Linux eu também tenho uma particularidade. Tudo no Linux é baseado em arquivos e pastas. Então todo comando que você vai executar no Linux, na verdade, ele é um arquivo. Os dispositivos que são utilizados no computador, HD, CD-ROM, pendrive, tudo isso também é um arquivo no Linux. E eu faço referência a esse arquivo para poder acessar esse dispositivo. Além disso, no Linux eu tenho o usu usuário root que é o super usuário usuário administrador fazendo uma referência aí com o Windows então esse cara aí pode fazer qualquer coisa no Linux e esse cidadão tem também os seus diretórios próprios então vamos entender aqui quais são os diretórios principais você tem que saber no Linux bom primeiro diretório como eu falei é o raiz ou o barra é a partir desse cara que eu tenho os outros diretórios e subdiretórios comparando com Windows é como se fosse o C dois pontos em seguida eu tenho barra home que é onde ficam os diretórios de trabalho dos usuários.

**[02:07]** Cada usuário vai ter a sua pasta. Então, se eu tenho lá o usuário Fabrício Veronese, ele vai ter lá barra home, barra Fabrício Veronese. O usuário XPTO vai ter lá também o barra XPTO. Ele é muito parecido com a estrutura de pasta de usuário do Windows. No barra root já é o diretório home do super usuário do Linux, é o usuário root. Ele tem o seu próprio diretório ali, tem o seu barra root, que é como se fosse o home dele, como se fosse não é o diretório home do super usuário depois eu tenho o barra bin, que é onde ficam os principais comandos do Linux o cat, o su, o rm, pwd, todos esses comandos que você vai ver mais na frente, estão aí no barra bin o barra lib são as bibliotecas essenciais compartilhadas pelos programas e módulos do kernel.

**[03:06]** Então, tudo que é base de biblioteca, todas as bibliotecas básicas que forem ser utilizadas no seu sistema operacional pelos programas, estão no barra lib. O barra usr é onde os programas vão ser realmente instalados. Normalmente você vai instalar os programas que você vai utilizar dentro do barra USR. E ele tem acesso normalmente somente a leitura pelos usuários. Você não vai ter escrita ali dentro. O barra boot é onde estão os arquivos estáticos de gerenciamento de inicialização do sistema operacional. Tudo referente à inicialização do sistema operacional está ali no barra boot. O barra etc são os arquivos de configuração do sistema e os scripts de inicialização.

**[03:57]** Então, se você está pensando em dados relacionados à configuração do seu sistema operacional, provavelmente ele está ali dentro do ETC. O Barra Pro é um diretório virtual de informações do sistema, você não vai utilizar muito esse cara. O SBIM é o diretório de programas utilizados pelo usuário root para administração e controle do sistema operacional. O TMP são arquivos temporários onde você vai colocar os arquivos que vão ficar ali só por um tempo e depois não vão ser mais utilizados o barra var são dados variáveis como log administração de sistema login e arquivos transitórios então se você for trabalhar com log for for trabalhar com dados de administração você vai trabalhar ali no barra var. O opt são aplicativos adicionais e pacotes de software no barra dev você tem os arquivos de dispositivos dos periféricos lembra que eu falei que tudo no Linux é arquivo então a referência dos meus dispositivos estão dentro do barra dev.

**[05:06]** A gente vai ver aí quando eu falar sobre montar dispositivo mais detalhes sobre isso. O barra MT são pontos de montagem para eu montar os sistemas de arquivo de forma temporária. Quando eu quero trabalhar com um HD que está plugado na minha máquina, um pendrive, eu vou referenciar um dispositivo que vai estar no barra dev e montar essa estrutura de arquivos dele no barra mnt a gente vai ver mais detalhes certo então essa estrutura aqui é o mínimo que você precisa saber você começar a trabalhar com o linux

---

← [O que é um sistema operacional e o Linux ?](../m01-introducao/dp03-m01-a02-o-que-e-um-sistema-operacional-e-o-linux.md) · [Comandos Básicos](../m02-comandos-no-linux/dp03-m02-a01-comandos-basicos.md) →
