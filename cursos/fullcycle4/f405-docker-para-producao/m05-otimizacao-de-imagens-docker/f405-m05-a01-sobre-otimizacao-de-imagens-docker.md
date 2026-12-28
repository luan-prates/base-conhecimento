---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Otimização de imagens docker"
aula: 1
titulo: "Sobre otimização de imagens Docker"
duracao: "06:16"
status: transcrita
conteudo_id: 16631
video_id: "e3c07aba-627e-4dda-b27d-7914a776f431"
temas: []
---

# Sobre otimização de imagens Docker

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Otimização de imagens docker](f405-m05-otimizacao-de-imagens-docker.md)

← [Docker Bake](../m04-recursos-do-buildkit/f405-m04-a08-docker-bake.md) · [docker init](../m05-otimizacao-de-imagens-docker/f405-m05-a02-docker-init.md) →

## Transcrição

**[00:00]** Nesta aula que nós estamos iniciando este novo capítulo, o objetivo vai ser criar imagens Docker de qualidade. Para isso, nós precisamos criar imagens otimizadas. E, obviamente, existem uma série de boas práticas para fazer essas otimizações. Mas existem muitos tipos de otimização que, às vezes, não seja necessário usar para o nosso contexto. Por isso que é importante definir objetivos de uma boa imagem docker de qualidade para um ambiente de produção. Nós vamos focar exatamente nisso. Então, eu elenquei aqui seis objetivos que nós vamos trabalhar durante esse capítulo, mas já fica esse documento aqui. Inclusive, mais embaixo tem algumas coisas que nós vamos trabalhar aqui durante as aulas, e eu quero que você tenha claro esses objetivos do que a gente vai fazer. Então, primeira coisa, uma imagem boa de produção, uma imagem de qualidade, precisa ser pequena.

**[01:08]** Às vezes eu posso querer que a imagem seja grande porque ela vai ser boa para desenvolvimento, vai ter mais ferramentas, ou até para produção. Eu já quero que ela tenha muitas ferramentas por qualquer motivo, então ela tem que ser grande, tá? A gente não vai discutir isso aqui. O ponto é que não é necessariamente uma regra. Mas quando estamos falando que eu quero ter o meu software empacotado, rodando em container, a ideia mais comum é sempre ter a menor imagem possível. Por quê? menos pacotes, menos dependências, menos ferramentas, menos problemas de segurança. vai facilitar com que os deploys se executem mais rapidamente, porque se a imagem é menor, é mais fácil baixar do meu registry, diminuindo até o custo de transferência, porque também tudo é custo. Fora a questão de armazenamento, porque se ela é menor, diminui o custo também. Fora que o container vai iniciar muito mais rapidamente, porque tem menos coisas para poder carregar.

**[02:10]** Então, ser pequeno é um balizador. E às vezes você pode construir a sua imagem que ela não saia totalmente ideal. Você poderia reduzir ela mais. E esse é um processo também, tá? Não se cobre, de certa forma, de ter a... Isso vale pra software, porque às vezes a gente quer criar uma funcionalidade ou algo já perfeito. Isso é um engano. Pra imagens, também isso é um engano. Se você está aprendendo isso agora, com o decorrer do tempo você vai pegando a malícia, a experiência, e vai sabendo cada vez mais como criá-las de primeira cada vez menores. Outro objetivo é que a imagem seja rápida para poder construir. Não adianta nada ela ser pequena se ela demora 20, 30 minutos para construir. Eu já vi isso acontecer, tá?

**[02:59]** porque isso está atrasando a entrega do software e a experiência de desenvolvimento. A ideia é que essa pipeline toda para poder entregar o software tenha uma experiência satisfatória. A gente precisa entregar o software rapidamente. Esse processo todo precisa ser eficiente. Então, nós temos que entender boas práticas de como utilizar as instruções do Dockerfile. Saber utilizá-las não é suficiente. Nós precisamos saber a organização onde agrupar determinadas coisas. Então, nós vamos ver isso aqui também neste capítulo. E, obviamente, ela precisa ser segura. Exatamente esse princípio, nós não vamos nos focar nele agora. Vai ter um capítulo voltado para isso. Mas, obviamente, eu preciso ter imagens base mínimas, como alpine, distrollers e outras também. Trabalhar com o princípio do mínimo privilégio, com o usuário não root, evitar ferramentas necessárias, evitar trabalhar com credenciais embutidas. Nós vimos isso no capítulo anterior. Então, algumas coisas nós já aprendemos.

**[04:13]** Ela precisa ser cacheável. Isso aqui nós falamos também no capítulo anterior. É claro que nós queremos aproveitar cache entre os builds que vão acontecendo. Se a sua imagem, por qualquer questão, não está fazendo o cache de forma adequada e mudou alguma coisa, ela está executando uma série de etapas e está demorando mais. Então ela não está sendo cacheável de forma correta. Então nós precisamos usar muito bem o MaldiBind, MaldiCache, o cache tradicional, trabalhar com comandos não determinísticos, isso aqui é muito importante também, porque nós podemos ter problemas sérios dentro da imagem, dependendo de como você coloca as suas instruções.

**[04:59]** E óbvio, nisso tudo, dela ser rápida, pequena, cacheável, segura, ela tem que ser legível e de fácil manutenção. Não adianta nada a gente construir tudo isso aqui, ela ser difícil de mudar alguma coisa, de entender o que está acontecendo. Então, é importante fazer comentários quando necessário, usar o multistage, isso aqui é muito bom também para... a questão de performance dela ser rápida, mas o multistaging acaba livrando que você tenha tudo só numa etapa, organizações lógicas do Dockerfile, enfim. E ela tem que ser portável, porque essa imagem que você está fazendo, ela tem que rodar em qualquer lugar, ela tem que rodar na sua máquina, ela tem que rodar na nuvem, ela tem que rodar em qualquer outro ambiente.

**[05:48]** Ela tem que ser portável. Nós temos que fazer esse Docker Build em qualquer contexto e essa imagem tem que ser criada. Aqui mais abaixo tem algumas mais focadas para práticas, dicas mais concretas do que é necessário fazer. E é o resumo do que nós vamos ver aqui neste capítulo. Então, preparados? Simbora lá para a gente poder otimizar as nossas imagens.

---

← [Docker Bake](../m04-recursos-do-buildkit/f405-m04-a08-docker-bake.md) · [docker init](../m05-otimizacao-de-imagens-docker/f405-m05-a02-docker-init.md) →
