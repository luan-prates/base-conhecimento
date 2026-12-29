---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker Volume"
aula: 3
titulo: "Particularidades do Bind Mount"
duracao: "05:35"
status: transcrita
conteudo_id: 525
video_id: "ec7bdafe-1769-41ed-853b-bdea94b4b474"
temas: []
---

# Particularidades do Bind Mount

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker Volume](dp05-m17-docker-volume.md)

← [Bind Mount](../m17-docker-volume/dp05-m17-a02-bind-mount.md) · [Bind Mount no Windows](../m17-docker-volume/dp05-m17-a04-bind-mount-no-windows.md) →

## Transcrição

**[00:00]** Agora, tem um detalhe muito importante que eu quero te mostrar. Eu tenho aqui os dois diretórios, né? Se eu executar aqui um ls aqui, ó. Eu tenho os dois diretórios criados aqui. Um pelo container e um pelo meu terminal aqui fora do container. Então, se eu executar aqui um ls-l, aqui, ó. Ele me mostra. Eu tenho a aula.txt criada pelo usuário root e eu tenho aqui o Fabrício que criou o novo arquivo .txt. E isso é uma desvantagem quando a gente fala em trabalhar com volumes do tipo bind. Por quê? Porque como eu estou vinculando um diretório da minha máquina local com o diretório do container, Da minha máquina local com o diretório do container, qualquer pessoa pode vir aqui, criar arquivo, deletar arquivo e acabar comprometendo o desempenho, comprometendo a performance, o funcionamento aqui do meu container.

**[00:59]** Porque, digamos que, sei lá, o meu container está utilizando aqui o novo arquivo .txt. Eu posso vir aqui de fora ou outra pessoa vir aqui fazer aqui um rm certo novo arquivo e já era meu container não vai ter acesso fora essa bagunça que fica aqui de permissões aqui ó o usuário root está criando aqui um arquivo direto no meu diretório, certo? Inclusive, quando você trabalha com volumes do tipo bind, dessa forma aqui, é uma boa prática você criar aí o container com o mesmo user ID aqui do seu diretório, para que você não tenha problemas em relação ao usuário. Quer ver? Por exemplo, eu vou botar aqui um eco pra mostrar aqui pra mim o meu user id no caso aqui é 1000 eu vou fazer aqui o seguinte eu vou criar agora é novamente um novo container certo mas eu vou fazer o seguinte eu vou abrir aqui o meu VS Code tá aqui o meu diretório, beleza tá aqui, ó, consigo usar de boa e eu vou criar aqui opa, eu vou criar aqui fora um um docker file simplesmente aqui, cara docker file bem simples, vou botar aqui ó, from ubuntu eu não vou nem colocar a tag aqui tá opa já botei aqui errado mas eu não vou colocar nem a tag aqui tá vou colocar dessa forma aqui mesmo trabalhar com latest e eu vou executar aqui o user add certo vou adicionar aqui um usuário eu

**[02:42]** não vou botar nem aqui o mesmo nome Fabrício Veronese, eu vou colocar aqui Fabrício, mas eu vou adicionar aqui com o mesmo user ID do meu sistema operacional. E aí, eu vou agora especificar aqui que eu vou utilizar o user Fabrício, certo? Então, vou deixar aqui dessa forma, ok? E aí eu vou criar essa imagem rapidinho. Docker build-t. Vou até botar aqui o Ubuntu exemplo, para que eu não vou subir esse cara, e vou construir aqui. Opa! Docker build-t. Beleza, fez aqui Vamos agora rodar esse cara de novo Docker container run Menos IT Ubuntu Exemplo Barra bin Barra bash Vou rodar aqui Agora eu estou com o usuário Fabrício Se eu der aqui Ah, putz, eu não botei aqui o mount, deixa eu botar aqui o mesmo comando, está aqui, deixa eu pegar aqui o comando com o mount e botar aqui Ubuntu exemplo, dessa forma aqui. Aí eu executo, olha lá, ele vai autentificar aqui com Fabrício eu der um ls tá aqui ó o diretório né Fabrício ou melhor diretório aqui app certo se eu entrar aqui em app tá lá cadê a lá meu arquivo aula txt certo se eu der um ls menos l, olha lá, ele bota como

**[04:26]** usuário root, que foi ali o aula.txt que realmente criou esse arquivo. Mas, se eu vir aqui agora e botar echo novo arquivo teste e botar aqui, sei lá, novo arquivo.txt executar, ó, ls-l, tá lá, ó, Fabrício. Mas se eu vir aqui no meu terminal agora, ls-l, tá lá, ó, ele bota como se fosse o Fabrício Veronese. Por quê? Porque o user ID é igual. Então é importante você se atentar nessa parte de leitura e escrita do usuário e tomar cuidado com o fato de você estar utilizando o bind, colocando ali um diretório que não é protegido, não tem proteção nenhuma, qualquer usuário pode remover e acabar comprometendo o funcionamento do seu container por estar utilizando um arquivo que foi deletado ou acabou sendo removido ou movido de forma errada ou equivocada.

---

← [Bind Mount](../m17-docker-volume/dp05-m17-a02-bind-mount.md) · [Bind Mount no Windows](../m17-docker-volume/dp05-m17-a04-bind-mount-no-windows.md) →
