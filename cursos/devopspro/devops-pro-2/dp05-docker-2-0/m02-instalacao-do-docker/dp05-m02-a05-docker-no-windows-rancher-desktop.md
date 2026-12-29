---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Instalação do Docker"
aula: 5
titulo: "Docker no Windows - Rancher Desktop"
duracao: "07:03"
status: transcrita
conteudo_id: 463
video_id: "c9895f91-896e-4725-ac59-cfa19fff322a"
temas: []
---

# Docker no Windows - Rancher Desktop

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Instalação do Docker](dp05-m02-instalacao-do-docker.md)

← [Docker no Windows - Docker Desktop](../m02-instalacao-do-docker/dp05-m02-a04-docker-no-windows-docker-desktop.md) · [Docker no Windows - Dentro do WSL](../m02-instalacao-do-docker/dp05-m02-a06-docker-no-windows-dentro-do-wsl.md) →

## Transcrição

**[00:00]** Show de bola! Então agora vamos entender a segunda opção de instalação no ambiente Windows, que é o Rancher Desktop. O Rancher Desktop é uma solução que concorre com o Docker Desktop, onde ele monta também todo o setup necessário para rodar o Docker no ambiente Windows. A vantagem do Rancher Desktop é que você tem mais opções. Você pode utilizar o próprio Docker para rodar o seu ambiente, você pode utilizar o ContainerD para rodar no seu ambiente, sim, você pode escolher se você quer o Docker ou o ContainerD. Ele tem também já direto uma opção de uso de uma distribuição Kubernetes, utilizando o kubernetes levíssimo que é o K3D e ele consome mais ele consome menos recurso do que o docker desktop além disso ele é 100% open source gratuito então mesmo que você vai colocar lá na sua empresa que fatura mais de 10 milhões de dólares por ano tem tem mais de 250 funcionários, não vai ser cobrado, não tem ali nenhuma licença para ser paga.

**[01:09]** Então, vamos ver como é que faz a instalação com essa ferramenta no ambiente Windows. Então, vamos lá. Eu tenho aqui, novamente, Windows zerado, só tenho o WSL, que também é um pré-requisito aqui para utilizar o Rancher Desktop, que segue o mesmo princípio do Docker Desktop, ele cria ali uma virtualização, uma distribuição Linux para ser utilizado e para utilizar ele, vamos lá, eu vou entrar aqui no meu browser e vou procurar aqui, Rancher Desktop. Ele vai abrir aqui para mim, a página do Rancher Desktop. E eu posso fazer aqui o download e a instalação. Eu posso rodar ele tanto no ambiente Mac, Windows e Linux.

**[01:57]** Não recomendo utilizar no Linux, porque é aquilo que eu falei na instalação do Linux. É um recurso ali de necessário. Não recomendo para mim, não faz muito sentido. Faz sentido no ambiente Windows ou Mac. Então, vou fazer aqui o download dele. Certo? Deixa ele terminar aqui a instalação. Eu vou fazer aquele corte para o momento em que termina. Bom, aqui ele terminou de fazer o download. Eu vou abrir aqui o arquivo. Vou dar dois cliques aqui e padrão o windows next next finish e ele vai terminar aqui a instalação deixa só ele abrir aqui ó começou a instalação novamente é um pré-requisito ter o wsl2 instalado então vamos ter tem que ter aí o WSL instalado deixa ele terminar aqui de carregar beleza vou aceitar aqui next install aí ele vai fazer todo o processo de instalação deixa ele terminar é eu vou cortar aqui também aqui ó ele terminou a instalação ele vai pedir para restartar também o Windows então eu reinicio aqui deixa ele terminar também esse processo de atualização aqui ó ele reiniciou beleza vou colocar aqui a minha senha novamente e aí ele vai carregar aqui o rancher-top é muito parecido com o docker-top ok e ele só vai lógico a interface é diferente aqui mas é muito parecido se eu abrir aqui ele vai começar a inicializar o windows está inicializando vou colocar aqui rancher-top

**[03:42]** tá aqui ó eu vou já abrir aqui de aqui ó, ele abriu a tela inicial do Rancher Desktop e aqui eu escolho o container engine que eu vou utilizar, se eu vou utilizar o DockerD ou se eu vou utilizar o Containerd, certo? Aqui o Containerd utiliza o NerdCTL, que é outra ferramenta de linha de comando. E eu posso habilitar aqui também um cluster Kubernetes para utilizar aqui no meu ambiente. No caso, você pode marcar aqui sim ou não. Eu vou deixar desmarcado e vou utilizar aqui o Docker, que é o que a gente vai utilizar aqui no decorrer do curso. Você pode escolher qualquer uma dessas instalações não tem problema nenhum e cheguei agora a carregar aqui aqui ó ele terminou de fazer a inicialização e mesma coisa que aconteceu lá com o docker desktop se eu abrir aqui o meu PowerShell e utilizar o comando WSL list-v para verificar as distribuições, ele também tem ali o Rancher Desktop e o Rancher Desktop Data.

**[04:57]** Então, é muito parecido ali com o Docker Desktop. E outro ponto importante também aqui é que você precisa vir aqui nas configurações também e habilitar o WSL, as integrações aí sim você vai conseguir utilizar o Docker também no WSL. Apliquei aqui e demora um pouquinho aqui para funcionar. Está bem lento aqui a máquina, certo? Ele vai reiniciar aqui o processo. Se eu vir aqui agora, ele está reiniciando, mas se eu executar aqui, eu tenho o Docker utilizando aqui o PowerShell, e se eu vir aqui também no Ubuntu, abrir aqui a minha distribuição Ubuntu, rodar aqui também, eu vou ter aqui o Docker funcionando.

**[06:07]** Deixa ele executar, não sei se vai funcionar aqui porque estava reiniciando. Vamos ver se vai... Agora ele terminou. Cadê? Vamos lá. Cadê, cadê, cadê? Tá lento aqui a máquina pra caramba. eu tô rodando aqui uma máquina virtual, mas não tem problema, deixa ele inicializar aqui, como eu disse, ele tá inicializando aqui ainda, então, pode ser que ainda não esteja habilitado, mas, se você habilitar lá e iniciar aqui, ele vai funcionar de boa. se você habilitar lá e iniciar aqui ele vai funcionar de boa você vê que assim você precisa ter recurso na sua máquina como eu disse antes ele vai criar e a distribuição ele vai ter um consumo maior que o comando foi lá e funcionou certo então feito aqui a instalação do rancher desktop no nosso ambiente windows

---

← [Docker no Windows - Docker Desktop](../m02-instalacao-do-docker/dp05-m02-a04-docker-no-windows-docker-desktop.md) · [Docker no Windows - Dentro do WSL](../m02-instalacao-do-docker/dp05-m02-a06-docker-no-windows-dentro-do-wsl.md) →
