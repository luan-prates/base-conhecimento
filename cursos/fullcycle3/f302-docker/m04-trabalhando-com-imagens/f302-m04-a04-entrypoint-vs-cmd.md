---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Docker"
modulo: "Trabalhando com imagens"
aula: 4
titulo: "ENTRYPOINT vs CMD"
duracao: "09:07"
status: transcrita
conteudo_id: 6708
video_id: "8add28f6-a77f-4fc0-97bd-296c6ac1ff13"
temas: []
---

# ENTRYPOINT vs CMD

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Docker](../f302-docker.md) › [Trabalhando com imagens](f302-m04-trabalhando-com-imagens.md)

← [Avançando com Dockerfile](../m04-trabalhando-com-imagens/f302-m04-a03-avancando-com-dockerfile.md) · [Docker entrypoint exec](../m04-trabalhando-com-imagens/f302-m04-a05-docker-entrypoint-exec.md) →

## Transcrição

**[00:00]** Bom pessoal, agora a gente vai falar de um conceito, de dois comandos aqui basicamente que você pode trabalhar no seu docker file, que eu posso dizer com toda certeza pra você. Eu já vi muitas pessoas que trabalham com docker há anos e não sabem essa diferença e não sabem quando utiliza um, quando utiliza outro, pra que que serve e etc. Então vamos lá pessoal, queria seguir algo bem claro aqui com você. Seguinte pessoal, todas as vezes que a gente rodar aqui um comando docker, criar o nosso docker file, criar a nossa imagem, a gente precisa fazer com que depois que tudo isso foi rodado, a gente execute algo para o processo funcionar. Então por exemplo, eu posso simplesmente colocar, vou colocar aqui o Ubuntu que fica melhor, eu posso colocar aqui e chegar e fazer o seguinte, olha, quando simplesmente ele pegar a imagem Ubuntu, eu quero que ele coloque echo hello world, legal? Simples assim, então o que vai acontecer, eu vou gerar uma nova imagem agora aqui pra gente, então vamos lá, docker build-t Wesley Williams barra hello, vou chamar, legal? Ponto.

**[01:45]** Ele vai executar esse cara aqui pra mim e olha só o que vai acontecer agora aqui, eu vou dar um docker run, vou até vou colocar menos menos rm pra ele não ficar enchendo de imagem aqui pra mim, ele vai imprimir hello world, então perceba que quando eu fiz isso, automaticamente ele executou esse comando e se você olhar agora aqui, esse meu processo saiu, tá rodando aqui o meu Zendinex da vida, eu vou derrubar esses caras aqui, inclusive se você quiser uma dica maneira, você pode fazer o seguinte, só pra, isso aqui é uma dica, se eu dar um docker ps, ele vai trazer os meus containers, legal? Se eu dar um docker ps menos a, ele vai listar todos os meus containers ativos e não ativos, se eu dar um docker ps menos a menos que, ele vai trazer só os ids dos meus containers ativos e inativos, legal?

**[02:48]** Agora já pensou se eu pudesse pegar todos esses ids desses containers e remover, eu poderia simplesmente dar um docker rm e copiar cada container, legal? Mas olha só que interessante, eu posso dar um docker rm e aí aqui, olha só que maneiro, eu posso dar um docker ps menos a, menos que, e aqui menos f, né? Ele vai pegar todos os containers ativos e não ativos que estão nessa lista e vai dar um rm, pum, matou todo mundo, legal? Então vou dar um docker ps menos a, tô limpo aqui pra mim, assim nada me atrapalha, legal? Então eu acredito que você percebeu o que esse camarada comando, esse command, ele fez aqui pra gente, legal?

**[03:36]** Porém, o que acontece pessoal? Todas as vezes que você rodar uma imagem docker, você vai querer provavelmente executar algo, no caso do nginx, ele roda provavelmente o comando para manter o nginx no ar, ou seja, onde o comando que executa o nginx. Agora, o grande ponto é que esse comando aqui, ele pode ser substituível pelo parâmetro quando você for rodar ele. Como assim Wesley? Olha só que interessante, vou dar um docker run, menos menos rm, Wesley Williams, barra, hello, e eu vou colocar assim, eco, oi. E olha o que aconteceu aqui pra mim, ele substituiu aquele meu comando pelo que eu coloquei aqui depois.

**[04:32]** Deu pra sacar o que a gente acabou de fazer? Então, aqui estava esse comando, mas tudo que eu colocar aqui depois da minha imagem, vai substituir o que está nessa minha linha comand. Então eu substituí o eco hello world por eco oi, legal? Por isso que quando a gente dá um hello e aqui eu coloco o bash, ele vai substituir, não importa o que estiver na nossa imagem, aqui no docker image, no nosso docker file, quer dizer, pelo comando que a gente está colocando aqui, legal? Então isso aí é um conceito bem importante você entender. Agora Wesley, como que eu consigo muitas vezes garantir que eu vou ter um comando fixo e um comando variável, um comando que possa ser substituído? E aí é nesse caso que a gente tem um outro conceito aqui que a gente chama de entry point, preste muita atenção de como que isso funciona. Olha só que interessante, eu vou colocar aqui um cara aqui chamado de entry point, eu vou colocar eco hello, legal?

**[05:47]** E aqui eu vou colocar world, eco world aqui pra mim. Então eu tenho um entry point hello e um cmd world. Vamos ver o que que acontece? Eu vou dar um build aqui na minha imagem e agora eu vou dar um docker run, vou tirar eco aqui qualquer coisa e vamos ver o que ele vai imprimir. Ah, obviamente, ele pediu um hello, eco, world, não precisava ter esse camarada. Vamos lá, vamos dar o build novamente Wesley, build, docker run, hello, world, que ele trouxe aqui pra mim.

**[06:43]** Beleza? Agora olha só que interessante, se eu der um hello Wesley e escrever Wesley aqui, olha o que vai acontecer aqui pra mim, vai ficar hello Wesley, hello x, então se você perceber, o entry point ele é sempre fixo, ele é um comando fixo, e o cmd é um comando variável, que ele entra como parâmetro do meu entry point. Então nesse meu caso aqui, eu tenho Wesley e aqui eu posso passar os parâmetros que vão pro Wesley e esses parâmetros, simplesmente, eles são configuráveis, então poderia rodar hello alguma coisa e esse parâmetro eu poderia ir alterando ele conforme eu quisesse.

**[07:34]** Então essa que é a ideia básica do entry point, se eu colocar o entry point e depois colocar o comando, tudo que tiver aqui no meu comando vai como parâmetro, vai depois do meu entry point, e aqui é o valor padrão, se eu passar algo depois, ele vai alterar pra mim automaticamente, legal? Então isso aí é um ponto assim extremamente importante você entender, porque a gente usa muito isso galera, a gente usa muito, existem casos que a gente precisa de entry point e às vezes casos que a gente precisa de entry point comando, e existem casos que você não precisa do entry point e você coloca apenas um comando ali pra você e você pode mudar esse comando a hora que você quiser, legal? Então essa que é a ideia básica aqui pra mim, você entendendo essa diferença entre entry point, entre comandos, a gente vai poder avançar, por exemplo, em relação ao próprio indirect, tá? Olha só que interessante, se eu quiser saber como uma imagem ela foi criada, eu posso, basta eu ir no docker file dela, tá? É isso que a gente quer no próximo vídeo, porque a gente vai falar do Nginx, como que ele está rodando, com entry point, como comando e como tudo isso está funcionando, beleza?

**[09:02]** Vamos lá então!

---

← [Avançando com Dockerfile](../m04-trabalhando-com-imagens/f302-m04-a03-avancando-com-dockerfile.md) · [Docker entrypoint exec](../m04-trabalhando-com-imagens/f302-m04-a05-docker-entrypoint-exec.md) →
