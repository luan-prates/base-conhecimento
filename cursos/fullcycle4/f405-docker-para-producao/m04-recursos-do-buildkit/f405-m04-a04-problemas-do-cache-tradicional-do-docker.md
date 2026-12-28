---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Recursos do Buildkit"
aula: 4
titulo: "Problemas do cache tradicional do Docker"
duracao: "08:34"
status: transcrita
conteudo_id: 16473
video_id: "e44ed58a-4e0c-4562-b327-b16886c34e77"
temas: []
---

# Problemas do cache tradicional do Docker

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Recursos do Buildkit](f405-m04-recursos-do-buildkit.md)

← [Mount SSH](../m04-recursos-do-buildkit/f405-m04-a03-mount-ssh.md) · [Mount bind e mount cache](../m04-recursos-do-buildkit/f405-m04-a05-mount-bind-e-mount-cache.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos falar sobre o recurso habitual de cache que nós usamos dentro dos Dockerfiles. E na verdade ele não está presente ali no buildkit, ele não é um recurso, ele não tem a ver exatamente com o capítulo, mas ele entra em conflito, ele disputa lugar com o recurso que nós vamos ver na próxima aula, que é o mount cache. Porque essa forma habitual de fazer cache, ela permite que você reaproveite camadas, o que faz com que a construção da sua imagem seja mais rápida, Mas não é tão funcional assim. Em um caso que não é funcional, quando nós temos os nossos projetos com o manifesto de bibliotecas, como eu tenho essa aplicação Node aqui que tem o package.json e o package.loc Pode servir a mesma ideia para o PHP lá que tem um composer, para o Maven e Gradle com Java, com Golang também tem o seu arquivo de manifesto, Python lá tem o requirements.txt, tem aquele pyproject.toml lá, enfim. Para essa situação, esse cache aqui, ele não é legal. Ele vai até fazer um cache, mas em vários momentos, Ele vai reinstalar tudo do zero, fazendo com que o build não seja rápido. Porque se a gente está fazendo cache aqui, é justamente para poder reduzir o tempo de montagem dessa imagem. Então, vamos entender esse exemplo. Eu tenho uma imagem em Node. Poderia ser qualquer tipo de imagem de qualquer stack. Ela é uma versão 23 Slink derivada de um Debian.

**[01:43]** Tem uma variável de ambiente para poder determinar ali o famoso Node.env como production, porque isso influi na aplicação, acaba influindo também na instalação. E o diretório de trabalho, porque como essa imagem vem com o usuário Node, eu posso usar um rom barra Node colocando a aplicação na pasta app. Seria o mínimo aqui. Bem grosseiro, na verdade, essa imagem de produção. E aqui está a nossa duplinha copy e run. Quando eu faço um copy e run, um seguido do outro, nós vamos ter as duas camadas para cada um sendo geradas, porque todos os dois vão acabar produzindo resultados ali no filesystem da imagem, mas acontece que quando eu faço builds sucessivos em que no copy os arquivos ou a pasta que eu estiver copiando para o diretório não mudam, então ele reaproveita O resultado, a layer seguinte do run. Então, quando eu faço aqui o copy dos dois packages.json Se eles não mudaram, esse npmci, que é um pouco parecido com o npm install, apenas é uma opção para poder otimizar a execução de geração da nossa famosa NodeModules, ele não vai ter que construir aquela NodeModules novamente, dependendo até da sua versão do Node, o que pode demorar muito, inviabilizando o build. Vamos fazer aqui um teste para esse cenário eu vou fazer aqui um build normal para que a gente veja isso acontecendo então ele vai rodar aqui o CI fez aqui o copy, eu já tinha rodado uma parte dessa imagem antes e fez aqui o NPM CI, bem rápido né então toda vez que eu fizer aqui um build e não fizer nenhuma modificação nessa imagem

**[03:46]** A construção vai ser rápida, porque ele vai fazer o cache, ele vai reaproveitar o copy, porque não mudou nada, e depois o run também. Então nós vemos aqui esses dois trechos que foram reaproveitados. Beleza, né? Então, ótimo, não mudou nada no meu package.json Ele vai reaproveitando o cache. Aqui eu tenho apenas um express, que é um framework do Node. Mas, por exemplo, se eu quiser acrescentar aqui nessa imagem um Axios, ele vai acabar gerando a NodeModules aqui, né? Vamos cortar essa pasta, para que depois não aconteça nenhuma tragédia. Ele vai acrescentar esse Axios. Agora, quando eu executar de novo o build, Ele vai ver que o copy justamente teve mudanças, e aí ele executa. Então, ele não fez cache de nenhuma dessas duas camadas. Ele invalida as camadas existentes. Mas por que isso é um problema? Vamos imaginar que a alteração que eu fiz não foi exatamente a instalação de uma dependência.

**[04:59]** Foi apenas, sei lá, mudei o nome aqui do projeto, mudei a versão, mudei qualquer outra coisa O que vai acontecer? Ele vai reconstruir de novo E como ele não tem acesso a NodeMods antiga Aqui está muito rápido, demorando 2 segundos Mas numa imagem de produção isso aqui vai demorar muito tempo Então o problema exatamente desse cache é que ele considera apenas se os arquivos que eu estou copiando mudaram para poder invalidar a próxima camada, mas tudo que eu fiz anteriormente é desconsiderado. Eu não tenho nada que, sei lá, faz o cache aí da NodeModules, coloca pra mim num XPTOF folder qualquer. A gente não tem essa opção pra que na próxima execução eu poderia aproveitar essa NodeModules aqui. Então, é um cache simples e direto.

**[06:06]** considero a mudança dos arquivos que foi copiado e reaproveito tudo que foi feito caso contrário vou fazer do zero então você tem que considerar O que que precisa ser executado? E pensando por esse lado também, quando nós temos esses packages.json aqui, você vai querer que ele esteja ali junto com o projeto, mas às vezes você quer fazer só um copy de um script qualquer para na linha seguinte fazer a execução desse script. pois você não quer que esse script esteja dentro da imagem. Então, olha nesse caso, se eu tivesse exatamente esse cenário aqui, eu teria que depois fazer um run, ou pelo menos nesse aqui, para poder ficar fazendo um rm nesse script. Nós vamos ver na próxima aula como resolver essa questão, mas é como se o arquivo estivesse gritando que é algo que não está legal. Fora que isso vai acabar gerando uma layer desnecessária também.

**[07:25]** que mesmo que você exclua aqui, ele gerou a layer anteriormente. Então nós temos processamento desnecessário, uma imagem que está carecendo de recursos para poder atender às suas necessidades. Então esse copy e run deve ser utilizado justamente para não preciso copiar alguma coisa que às vezes seja um script que eu já tenho ou algo assim que ele vai ficar em algum lugar mesmo e aí você faz o run apontando para o seu script em si ali Ah, se esse script mudar então eu tenho que executar tudo aqui novamente caso contrário ele reaproveita tudo Agora, para esses casos, o multi-cache, na verdade, não só o multi-cache, mas o multi-bind, vão nos ajudar, e é a opção mais moderna que nós temos para poder fazer esses builds com grande performance.

---

← [Mount SSH](../m04-recursos-do-buildkit/f405-m04-a03-mount-ssh.md) · [Mount bind e mount cache](../m04-recursos-do-buildkit/f405-m04-a05-mount-bind-e-mount-cache.md) →
