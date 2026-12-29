---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Instalação do Docker"
aula: 6
titulo: "Docker no Windows - Dentro do WSL"
duracao: "05:38"
status: transcrita
conteudo_id: 464
video_id: "26b7132f-3218-45e1-a329-28929a81ea9e"
temas: []
---

# Docker no Windows - Dentro do WSL

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Instalação do Docker](dp05-m02-instalacao-do-docker.md)

← [Docker no Windows - Rancher Desktop](../m02-instalacao-do-docker/dp05-m02-a05-docker-no-windows-rancher-desktop.md) · [E no Mac, como faço ?](../m02-instalacao-do-docker/dp05-m02-a07-e-no-mac-como-faco.md) →

## Transcrição

**[00:00]** Agora vamos para a última forma de instalação do Docker no ambiente Windows. E essa forma não é bem no ambiente Windows, porque na verdade a gente vai rodar o Docker no ambiente Linux utilizando o WSL. Você vai pegar a sua distribuição Linux que você utiliza no WSL e vai fazer a instalação normalmente como se estivesse fazendo a instalação do Linux, como a gente fez na gravação de instalação do Linux. Na verdade, você vai estar utilizando o Linux que você vai estar utilizando o WSL. Essa forma é vantajosa em relação ao consumo de recurso. Você vai conseguir economizar alguns gigas de memória quando você utiliza dessa forma.

**[00:51]** Mas dessa forma você está utilizando o Docker direto na distribuição Linux. Então você não vai conseguir criar containers Windows, você não vai conseguir integrar com o seu Visual Studio, você não vai conseguir integrar ali com o seu Visual Studio, você não vai conseguir rodar em todas as distribuições você vai ter que fazer instalação individualmente se você tiver mais de uma distribuição então você tem economia de recurso, mas você perde um pouco dessa flexibilidade mas é a opção aí que eu recomendo caso você não trabalhe com .NET Visual Studio Visual Studio que eu recomendo caso você não trabalha com .NET, Visual Studio. Visual Studio que eu digo aqui é o Visual Studio do .NET, não é o VS Code. Então, você pode utilizar essa forma aqui, que eu recomendo para você economizar recurso computacional.

**[01:37]** Então, vamos fazer essa instalação. Como eu disse, você vai utilizar a sua distribuição Linux, que você instalou com o WSL. Então, a instalação é basicamente igual a que a gente fez no ambiente Linux. Eu só vou abrir aqui o meu terminal, certo? E vou abrir a minha distribuição Linux. Vou aumentar aqui um pouquinho. Na verdade, eu vou abrir aqui a minha distribuição Ubuntu. Posso até fechar aqui o PowerShell. Enquanto ele inicializa aqui, eu vou abrir o navegador. E vou entrar aqui no Google. Na verdade, vou fazer a busca procurando por Docker Engine Install. Novamente, você vai colocar aqui a distribuição que você utiliza.

**[02:23]** Eu aqui estou utilizando o Ubuntuuntu se você utiliza o Fedora você vai no Fedora se você utiliza o Red Hat vai no Red Hat e por aí vai então todo o passo a passo vai ser o mesmo aqui que a gente fez na parte de Linux então eu vou pegar aqui todos esses comandos, posso pegar aqui até todos esses comandos aqui de uma vez só. Já posso vir aqui, olha lá, dou um clear, executo aqui, ele vai fazer todo o processo de instalação. Ah, botei a senha errada, beleza. Ele vai fazer ali a atualização, vai criar o diretório, vai adicionar a chave, igualzinho a gente fez lá no ambiente Linux.

**[03:09]** E depois vai funcionar de boa. Deixa ele terminar aqui todo esse processo dos comandos que eu coloquei. Beleza, aí aqui ele terminou. Agora eu vou pegar aqui o outro comando, copiar, colo aqui, ele vai fazer aqui a atualização, beleza, e agora eu faço a instalação, copio aqui o comando, instalação, executo, e ele vai fazer aqui a instalação para mim. Legal aqui, ele terminou. Se eu vir aqui então agora, docker está lá, docker está instalado, docker container ls, eu tenho lá o mesmo problema aqui, eu tenho que utilizar o sudo para poder executar aqui os comandos, certo? Eu tenho que estar como sudo ou eu venho aqui e adiciono o meu usuário no grupo docker coloco aqui executo, certo?

**[04:13]** E aqui no caso eu vou ter que autenticar novamente né? Beleza? E aí sim se eu listar aqui vamos lá, docker container hrser-ls, está lá funcionando de boa aqui o docker no WSL. Lembrando, dessa forma, se eu tiver uma outra distribuição, eull e executar aqui no docker eu não tenho o docker instalado ali no Windows, ele não reconhece então eu só vou utilizar o docker dentro da minha distribuição Linux aqui que eu instalei, se isso não for um problema pra você novamente se você não trabalha com o desenvolvimento direto no Windows, se você não utiliza visual studioimento direto no Windows, se você não utiliza Visual Studio, .NET, está tudo certo, vai funcionar de boa. Se você desenvolve em .NET e utiliza o VS Code com as extensões para C Sharp, também vai funcionar de boa, você só não vai desenvolver ali no ambiente Windows, certo? Então, essa é a opção que eu recomendo para você para ter aí uma economia de recursos.

**[05:27]** Agora, se você quer ter aí a flexibilidade de utilizar em todo o seu ambiente e tiver recurso computacional para isso, manda ver que vai dar certo também.

---

← [Docker no Windows - Rancher Desktop](../m02-instalacao-do-docker/dp05-m02-a05-docker-no-windows-rancher-desktop.md) · [E no Mac, como faço ?](../m02-instalacao-do-docker/dp05-m02-a07-e-no-mac-como-faco.md) →
