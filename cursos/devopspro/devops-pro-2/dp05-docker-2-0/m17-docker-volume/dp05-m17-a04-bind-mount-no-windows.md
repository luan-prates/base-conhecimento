---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker Volume"
aula: 4
titulo: "Bind Mount no Windows"
duracao: "02:56"
status: transcrita
conteudo_id: 526
video_id: "12236607-2775-4520-962f-1cdfbbd3abb3"
temas: []
---

# Bind Mount no Windows

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker Volume](dp05-m17-docker-volume.md)

← [Particularidades do Bind Mount](../m17-docker-volume/dp05-m17-a03-particularidades-do-bind-mount.md) · [Exemplo com Bind Mount](../m17-docker-volume/dp05-m17-a05-exemplo-com-bind-mount.md) →

## Transcrição

**[00:00]** Um outro detalhe muito importante quando você está utilizando o bind mount é quando você está utilizando o Docker Desktop e quer fazer o bind de um diretório do Windows. O tempo de resposta do seu container pode ser muito, mas muito comprometido. Tão comprometido que em alguns casos, alguns containers chegam até a nem funcionar. Por quê? Porque quando a gente utiliza um diretório do Windows no Docker Desktop, a velocidade vai ser muito mais baixa e vai ser muito mais lento. Por quê? Quando a gente fala em utilizar o WSL no modelo aqui com o Windows e utilizando o Docker Desktop, quando eu utilizo esse cara, o WSL, ele tem aqui uma virtualização, né?

**[00:51]** Ele tem ali uma máquina virtual mais simples, né? Do que o Hyper-V aqui rodando, com o meu kernel do Linux, né? Aqui com o meu kernel e com as minhas distribuições Linux, com as minhas distros. E quando eu utilizo o Docker Desktop, uma das coisas que ele vai fazer aqui no processo é justamente criar a distribuição aqui, criar a distribuição aqui docker desktop tem o docker data também né são duas distribuições que ele cria aqui para rodar aqui o docker no ambiente Windows e aí o que que acontece quando eu pego um diretório aqui né do meu Windows e coloco para mapear aqui no meu container na verdade o acesso a esse diretório no Windows aqui no caso no Windows é via rede porque eu tô trabalhando com uma máquina virtual rodando alguma distribuição Linux na com o doc e eu tenho aqui o meu Windows então a comunicação, o barramento é via rede. Então, tende a ser muito mais lento. Então, é por isso que, nesse caso aqui, não é recomendado você utilizar o bind, certo? Aí você vai utilizar o volume que eu vou mostrar logo em seguida. Mas não utilize esse cara aqui quando você está trabalhando em ambiente Windows.

**[02:25]** para marcar aqui quando você tá trabalhando em ambiente Windows dessa forma aqui que eu tô trabalhando em que eu tenho aqui instalado no WSL o meu container aqui o meu docker aqui não tem problema eu tô utilizando o sistema de arquivo do WSL da minha distribuição aqui Ubuntu com o docker instalado e aí tá de boa como se eu tivesse realmente rodando num ambiente Linux. Na verdade eu estou rodando aqui com o WSL. Então essa perda de performance eu não tenho, só acontece realmente quando eu trabalho aqui com o Docker Desktop.

---

← [Particularidades do Bind Mount](../m17-docker-volume/dp05-m17-a03-particularidades-do-bind-mount.md) · [Exemplo com Bind Mount](../m17-docker-volume/dp05-m17-a05-exemplo-com-bind-mount.md) →
