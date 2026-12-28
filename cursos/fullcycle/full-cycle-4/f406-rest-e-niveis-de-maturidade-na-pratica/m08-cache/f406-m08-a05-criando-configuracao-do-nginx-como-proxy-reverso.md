---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Cache"
aula: 5
titulo: "Criando configuração do Nginx como proxy reverso e proxy cache"
duracao: "06:59"
status: transcrita
conteudo_id: 14865
video_id: "810face5-9163-4a44-9ecc-86cd4f8d85d6"
temas: []
---

# Criando configuração do Nginx como proxy reverso e proxy cache

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Cache](f406-m08-cache.md)

← [Primeiro exemplo com Cache-Control](../m08-cache/f406-m08-a04-primeiro-exemplo-com-cache-control.md) · [Cache público e privado](../m08-cache/f406-m08-a06-cache-publico-e-privado.md) →

## Transcrição

**[00:00]** Salve, beleza? Conte na nossa saga aqui no nosso curso de REST. A partir de agora nós vamos configurar um servidor intermediário para que a gente possa brincar de uma forma mais legal ainda com a questão do cache ali. Então nós vamos adicionar um proxy reverso usando a ferramenta Nginx e também ele vai se comportar como proxy cache. Nós já vimos isso lá nos tipos de cache, tá? Então eu já trouxe essas configurações aqui, obviamente não é um curso para a gente poder aprender Nginx e configurar proxies com ele, mas eu já tomei o cuidado de colocar comentários em cada uma das linhas, nós vamos repassar ao longo das aulas algumas coisas, então nessa aula aqui eu não vou ficar falando cada coisa que acontece.

**[00:47]** O ponto é que esse aqui é um arquivo de configuração do Nginx, que vai configurar como ele vai acabar rodando. Então, aqui nós temos a configuração do servidor. O upstream significa qual vai ser o alvo da comunicação dele quando ele for acessado ali pelo browser, que a gente vai fazer as nossas chamadas. Então ele pode ser usado aqui como balanceador de carga, tem várias configurações que podem ser adicionadas aqui. Então por exemplo eu poderia ter a minha API em várias réplicas, e ele vai balanceando a carga entre elas, então ele vai ser o proxy reverso. A configuração que faz o proxy reverso é exatamente, eu só precisaria na verdade só dessa aqui, se eu quisesse testar local, esse proxy pass para http myapi, que já tem aqui um alias para ele, ele vai repassar ali para o app na porta 3000 configurado aqui com a rede do dock.

**[01:49]** Só isso. Então, toda vez que eu acessar um barra, ou seja, qualquer coisa que eu acessar, vai acabar batendo e ser redirecionado lá para o Node.js, e o Node.js retorna para mim. Vai ter também uma configuração aqui de arquivo estático, porque vai ter um tipo de cache que eu vou mostrar para vocês, mas não agora. Aqui é uma configuração que a gente vai acessar ali um arquivo de CSS e nós vamos ver também, entendendo como que acontece o cache ali em relação aos browsers, porque isso é importante porque esse cache também pode ser usado ali na nossa API. Aí daqui para baixo são configurações do que ele vai repassar lá para o Node, que são headers aqui do host, qual é o real IP do client, quando você tem esses múltiplos servidores aí, você tem que configurar isso certinho, porque senão o Node.js chega nele e ele não sabe qual é o IP real, às vezes passa o IP do servidor intermediário, enfim, essas coisas acontecem. Aí daqui para baixo são configurações do próprio cache, tá?

**[02:48]** E aqui embaixo é a linha que define onde que o cache vai ser armazenado no Nginx, que é exatamente no caminho barra var cache Nginx. Para tudo isso aqui ser fácil de rodar, eu configurei um dock. Então eu estou utilizando aqui uma imagem do Nginx e copiando esse arquivo no momento que ele montar ali o container lá pra dentro do container. E aqui tem o nosso Nginx que vai rodar na porta 4000 local, apontando pra 80 que tá rodando dentro do container. Isso aqui é um volume porque eu vou ter uma pasta estética aqui, que inclusive eu vou até criar essa pasta. E colocar aqui um style.css, né, vamos colocar aqui um h1, color blue, sei lá, qualquer coisa, não importa, tá?

**[03:40]** E aqui o build apontando lá pra pasta. Então aqui eu nem fiz o rebuild ainda, o que eu vou fazer aqui no caso com o meu dev container é fazer o rebuild, que você pode fazer na sua máquina ou é só parar os seus containers que você tá rodando aí sem esse dev container aqui e rodar novamente pra ele subir o Nginx. Eu acredito que não vai demorar porque como eu não mudei nada ali do Node e tal, ele só vai puxar a imagem ali do Nginx, quando começa a correr bastante aqui, que deu certo. Um detalhe importante do Nginx é que ele depende do Node estar rodando, para ele estar rodando bonitinho. Mas prevendo que a gente pode estar fazendo outras coisas aqui na aplicação, eu deixei uma instrução de restart always então ele fica dando erro aqui até que você rode o NPM Rundev, inclusive tem aqui questão de debug, deixa eu fazer uma coisa aqui, Alt Attach, fazer um Disable, isso aqui é questão do VS Code, quando tem um bugzinho que acontece as vezes, eu faço aqui o rebuild e ele vai dar certo agora.

**[05:10]** Enquanto não rodar o npm run dev, ele não vai parar ali no ar porque ele precisa... A configuração do servidor está dependendo do Node, né? Então, pronto. Ele está aqui rodando. Só para você poder ver aí na sua máquina se está tudo ok, eu vou até parar essa partezinha aqui, ó. Roda um docker- logs, e aí ele tem que mostrar que o Nginx está com a configuração funcionando, tá? O que importa é isso. Beleza, então uma vez que eu tenho o node funcionando, vamos Vamos fazer aqui um curr http, usar o próprio terminal, porta 4000 barra categories. Está aqui a minha API funcionando na porta 3000 e agora 4000. Pronto, então o Nginx já consegue fazer qualquer coisa apontando lá para o Node.js.

**[06:01]** Vou tentar fazer aqui um admin barra product sem passar o token, ele vai mostrar lá aquela mensagem que a gente poderia melhorar também, segundo o que a gente já viu lá no capítulo 2, mas enfim, é isso, tá? Então, o que a gente vai fazer a partir de agora é brincar com esse Nginx utilizando cache, então nós temos aquele, voltamos aquele cenário lá dos tipos de cache, nós não vamos ter esse cenário complexo mas aqui nós não vamos ter esse cache nós não vamos trabalhar com cache lá, usando o Regis e nada do tipo, a gente vai trabalhar com o cache aqui e o cache aqui que nós já usamos na aula passada, a gente vai ver como que funciona, né, esses dois lugares fazendo cache vai ter questão de invalidação como que eu consigo fazer a comunicação correta e eficiente através disso, show de bola pessoal, então vamos seguir na nossa saga, é isso aí e até a próxima

---

← [Primeiro exemplo com Cache-Control](../m08-cache/f406-m08-a04-primeiro-exemplo-com-cache-control.md) · [Cache público e privado](../m08-cache/f406-m08-a06-cache-publico-e-privado.md) →
