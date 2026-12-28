---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Pontapé inicial"
aula: 6
titulo: "Objetivos de uma imagem-container de desenvolvimento"
duracao: "02:55"
status: transcrita
conteudo_id: 14683
video_id: "3c8ea5b3-fc1c-4058-9e66-95fee09f3121"
temas: []
---

# Objetivos de uma imagem-container de desenvolvimento

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Pontapé inicial](f403-m02-pontape-inicial.md)

← [Docker Desktop - Otimizações para Linux, Mac e Windows](../m02-pontape-inicial/f403-m02-a05-docker-desktop-otimizacoes-para-linux-mac-e.md) · [Explicação do projeto do curso](../m02-pontape-inicial/f403-m02-a07-explicacao-do-projeto-do-curso.md) →

## Transcrição revisada pela plataforma

Na aula introdutória, falamos sobre os dois ambientes iniciais que nós temos quando estamos desenvolvendo a aplicação, desenvolvimento e produção. Vimos que, em desenvolvimento, temos necessidades específicas de certas configurações para satisfazer o que precisamos para desenvolvimento. Quando estamos desenvolvendo aplicações, vamos necessitar de ferramentas como Curl ou WGET para fazer chamadas HTTP para poder testar alguma coisa, libs ou ferramentas de SEO que serão dependências de alguma coisa que a aplicação precisa para rodar em desenvolvimento, além de outras coisas, como o Shell bacana, pois vamos precisar acessar o container e digitar muitos comandos.

Podemos usar ferramentas como o ZShell, Phish e afins. O objetivo é prover containers que deem apoio ao dev para que tenha um ambiente unificado e não ter um ambiente que vai atrapalhá-lo. Portanto, em desenvolvimento, não nos preocupamos muito com o tamanho da imagem ou container, porque uma certeza é que ele vai ser maior que a imagem de produção, mas mesmo assim, ele deve ser seguro e rápido.

Além disso, apesar desse ambiente ter ferramentas e configurações diferentes, ele deve ser o mais idêntico possível à imagem de produção, porque assim estamos desenvolvendo mais próximo de como o software será executado em produção. Quanto mais próximo, como o software será executado em produção. Quanto mais próximo, menos riscos de problemas e surpresas, e mais cedo, encontraremos possíveis problemas no ambiente do software.

Às vezes, não necessariamente precisamos de ter uma imagem Docker específica que configure o curl, wget, shell e etc. Abordagens como o dev container do VS Code, na verdade, não modificam a imagem, somente o container. Assim, quando o container é criado, ele sai instalando tudo isso, preservando a imagem original, que pode ser até a de produção. É uma abordagem interessante.

Enfim, o que importa é que tenhamos um ambiente de desenvolvimento configurado com Docker que permita-se desplugar da máquina para desenvolver, permitindo que todos colham os mesmos frutos e que seja progressivo, ou seja, que vá evoluindo e melhorando cada vez mais, ele nunca progrida. Essa é a ideia, pessoal. Esse é o objetivo para criar imagens e containers para desenvolvimento que a gente vai aprender aqui no curso.

Eu queria falar e deixar essas ênfases aqui porque agora você já tem a ideia de como que vai ser atuada aqui. Nós vamos justamente criar um ambiente para poder satisfazer instalando essas ferramentas, mas também vendo vários desafios na hora de criar esse ambiente unificado. Então, vamos continuar nossa saga. E até a próxima.

## Transcrição

**[00:00]** Salve, Deus, beleza? Na aula introdutória, falamos sobre os dois ambientes iniciais que nós temos quando estamos desenvolvendo a aplicação, desenvolvimento e produção. Vimos que em desenvolvimento temos necessidades específicas de certas configurações para satisfazer o que precisamos para desenvolvimento. Quando estamos desenvolvendo aplicações, vamos necessitar de ferramentas como CurURL ou WGET para fazer chamadas HTTP para poder testar alguma coisa. Libs ou ferramentas de SEO que serão dependências de alguma coisa que a aplicação precisa para rodar em desenvolvimento. Além de outras coisas, como o Shell bacana, pois vamos precisar acessar o container e digitar muitos comandos. Podemos usar ferramentas como o ZShell, Phish e afins. O objetivo é prover containers que deem apoio ao dev para que tenha um ambiente unificado e não ter um ambiente que vai atrapalhá-lo. Portanto, em desenvolvimento, não nos preocupamos muito com o tamanho da imagem ou container, porque uma certeza é que ele vai ser maior que a imagem de produção. Mas mesmo assim, ele deve ser seguro e rápido.

**[01:09]** Além disso, apesar desse ambiente ter ferramentas e configurações diferentes, ele deve ser o mais idêntico possível à imagem de produção, porque assim estamos envolvendo mais próximo de como o software será executado em produção. Quanto mais próximo, como o software será executado em produção. Quanto mais próximo, menos riscos de problemas e surpresas. E mais cedo, encontraremos possíveis problemas no ambiente do software. Às vezes, não necessariamente precisamos de ter uma imagem Docker específica que configure o curl, wget, shell e etc. Abordagens como o dev container do VS Code, na verdade, não modificam a imagem, somente o container. Assim, quando o container é criado, ele sai instalando tudo isso, preservando a imagem original, que pode ser até a de produção.

**[02:02]** É uma abordagem interessante. Enfim, o que importa é que tenhamos um ambiente de desenvolvimento configurado com Docker que permita-se desplugar da máquina para desenvolver, permitindo que todos colham os mesmos frutos e que seja progressivo, ou seja, que vá evoluindo e melhorando cada vez mais, ele nunca progrida. Essa é a ideia, pessoal. Esse é o objetivo para criar imagens e containers para desenvolvimento que a gente vai aprender aqui no curso. Eu queria falar e deixar essas ênfases aqui porque agora você já tem a ideia de como que vai ser atuada aqui. Nós vamos justamente criar um ambiente para poder satisfazer instalando essas ferramentas, mas também vendo vários desafios na hora de criar esse ambiente unificado.

**[02:51]** Então, vamos continuar nossa saga. É isso aí. E até a próxima.

---

← [Docker Desktop - Otimizações para Linux, Mac e Windows](../m02-pontape-inicial/f403-m02-a05-docker-desktop-otimizacoes-para-linux-mac-e.md) · [Explicação do projeto do curso](../m02-pontape-inicial/f403-m02-a07-explicacao-do-projeto-do-curso.md) →
