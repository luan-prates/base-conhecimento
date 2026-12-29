---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Linux"
modulo: "Pontos de Montagem"
aula: 1
titulo: "Como funciona os pontos de montagem no Linux"
duracao: "04:40"
status: transcrita
conteudo_id: 16
video_id: "29d9c8ef-739f-401c-b242-efd8d4eb357a"
temas: []
---

# Como funciona os pontos de montagem no Linux

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Linux](../dp03-linux.md) › [Pontos de Montagem](dp03-m03-pontos-de-montagem.md)

← [Execução de comandos, Redirecionamentos e Pipes](../m02-comandos-no-linux/dp03-m02-a03-execucao-de-comandos-redirecionamentos-e-pipes.md) · [Como gerenciar pacotes no Linux](../m04-gerenciamento-de-pacotes/dp03-m04-a01-como-gerenciar-pacotes-no-linux.md) →

## Transcrição

**[00:00]** Lá atrás, quando eu falei sobre estrutura de diretórios do Linux, eu falei sobre o diretório barra dev. E que nele eu tenho os arquivos que fazem referência aos meus dispositivos. E eu também falei sobre o barra mnt, que é utilizado para montar esses dispositivos e ter acesso ao sistema de arquivo. A gente vai ver exatamente isso agora. Se eu vir aqui e executar o ls menos a barra dev ele vai listar os meus dispositivos. Então aqui eu tenho o tty, eu tenho o sda, que é o meu hd eu tenho o meu std-r o stdin, st STD out que são as minhas saídas e entradas aqui padrão tenho aqui também ó minha placa de vídeo todos os dispositivos que fazem parte aqui do meu do meu notebook do meu desktop da sua máquina vão estar aqui como arquivos e no caso aqui ó esse stda que é um hd que eu tenho a mais aqui no meu notebook eu não tenho acesso direto a ele porque porque ele não está acessível sistema de arquivos ele não está quê? porque eu não montei esse meu device eu não montei esse meu dispositivo e para fazer isso eu tenho o comando mount, o mount serve justamente para você montar um dispositivo, e onde você monta esse dispositivo? lá no

**[01:40]** diretório mnt então vamos fazer isso agora eu vou ver aqui ó deixa eu ver aqui o papo mount topa monte barra deve barra sda1 que no caso é o meu hd e eu vou colocar ele em barra mnt barra hd a olha que interessante esse comando aqui é um comando que pede o super usuário então aqui ó eu tenho que utilizar o sudo vem aqui ó bota o sudo ele vai pedir minha senha foi agora vamos dar uma olhada aqui ó clear cd barra mnt olha lá tem o meu diretório hd olha que legal tem aqui o meu segundo HD que eu tenho aqui no meu notebook.

**[02:45]** Aqui tem a pastinha teste, arquivo foi, se eu vir aqui eu posso remover. Vou botar aqui o "-RF". Aqui então eu tenho acesso a esse HD que eu montei. então eu tenho acesso a esse HD que eu montei. Para desmontar esse meu sistema de arquivos do meu dispositivo eu tenho o comando mount. Eu consigo aqui o mount mnt hd, ele vai desmontar esse meu dispositivo executo sudo aqui no caso ele está ocupado porque que está ocupado a porque eu estou nele né se faz certo dá certo vamos lá novamente agora sim como é que ele vai desmontar se eu estou no diretório? Não vai fazer né?

**[03:46]** então aqui eu posso verificar novamente mnt hd olha lá, não tem mais aqui o meu sistema de arquivo se eu executar novamente o mount cadê meu comando aqui mount opa mount dom ls opa agora tá aqui de novo então eu utilizo o mount para montar um dispositivo, montar o sistema de arquivo de um dispositivo. E o mount para desmontar esse meu sistema de arquivo do meu device.

**[04:35]** E coloque sempre aqui no barra MNT.

---

← [Execução de comandos, Redirecionamentos e Pipes](../m02-comandos-no-linux/dp03-m02-a03-execucao-de-comandos-redirecionamentos-e-pipes.md) · [Como gerenciar pacotes no Linux](../m04-gerenciamento-de-pacotes/dp03-m04-a01-como-gerenciar-pacotes-no-linux.md) →
