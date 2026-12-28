---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Otimização de imagens docker"
aula: 6
titulo: "Debugging com progress plain"
duracao: "05:45"
status: transcrita
conteudo_id: 16636
video_id: "465902b8-5597-421e-8cbc-710e1f29cba7"
temas: []
---

# Debugging com progress plain

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Otimização de imagens docker](f405-m05-otimizacao-de-imagens-docker.md)

← [docker image inspect](../m05-otimizacao-de-imagens-docker/f405-m05-a05-docker-image-inspect.md) · [Debugging de imagens com container](../m05-otimizacao-de-imagens-docker/f405-m05-a07-debugging-de-imagens-com-container.md) →

## Transcrição

**[00:01]** Nesta aula nós vamos falar sobre debugging do Build Runtime Está aqui uma técnica muito importante que vai salvar vidas e na verdade às vezes horas que a gente pode ficar preso para poder resolver alguma questão ou verificar alguma coisa que está acontecendo no Build Em determinados momentos você está construindo a sua imagem para produção, aonde quer que seja e tem alguma informação em alguma etapa, alguma instrução que você quer verificar essa informação ou aquela instrução é cheia às vezes de comandos, você pode ter run com comando e comando e comando aí ele pega e dá aquele erro cabuloso na hora que você roda em docker build e xbuild, né? Fica difícil de entender, você não sabe o porquê, ele só apontou que tá aqui Então, como que eu poderia organizar para poder fazer o debug disso? Infelizmente, a gente não tem um console.log ou um system.out.println lá do Java. Cada linguagem tem o seu print aí para que a gente possa fazer isso. Não tem um debug que a gente possa fazer a integração com IDE. Coloca aqui exatamente o...

**[01:19]** o cursor aqui, não, o build, pare aqui. Ainda nós não temos algo nativo do docker para poder fazer isso. Então para que nós possamos fazer debug será necessário que às vezes você se você tem uma instrução dessa com vários comandos aí você pode começar, na verdade aqui ele rodaria de forma paralela, seria assim Você poderia quebrar esses comandos. Porque as vezes o erro se torna mais fácil. Vai que o erro é no comando 2. Ele pode até mostrar uma mensagem diferente.

**[02:11]** Mas, entre os runs, ou qualquer instrução que está acontecendo, nós podemos fazer os nossos runs de print na tela. Então, podemos fazer comandos como o ls.run echo mais qualquer coisa, mais uma variável qualquer. E até mesmo para poder otimizar a execução, isso tanto faz se é na sua máquina ou na máquina que está gerando essa imagem. Você pode comentar as outras linhas para que você otimize o seu debug. Mas o problema... Vamos até fazer aqui um teste. Fazendo um build... Eu vou jogar esse ls aqui para cima.

**[03:06]** Vamos por que eu queira ver o que esse npmci está... a gente poderia até, se quisesse, colocar ele dessa forma aqui também. Mas vamos lá. O buildkit hoje, ele tenta só concentrar no build mesmo. Ele não vai mostrar o que esse ls vai acabar mostrando. Inclusive eu já tinha executado antes aqui, ele tá até como cached. Se eu quiser até colocar aqui como no cache. Que aí ele não vai fazer cache de nada. Ele vai executar, não vai mostrar.

**[03:55]** Ele ignora essa parte. Então, nós podemos colocar a opção "-progress", que por padrão ela é alto, que mostra aquele resultado ali. Nós podemos passar como plain. Então ele vai mostrar como se mostrava na verdade antes. O build antigo do Docker era semelhante a isso aqui. Então, olhando aqui o ls, ponto, como ele está mostrando como cached, então ele não mostrou o resultado então posso colocar como no cache para ele poder de fato fazer a execução aí tá vendo o resultado aqui embaixo logo em seguida ele mostra o resultado então aqui também foi mostrado o npm install foi feito através do npm ci e aliás ponto que mostra a nodemods então assim nós podemos fazer os nossos ls, ecos ou qualquer coisa que você queira que vai mostrar o resultado pode ser a execução de um script qualquer é com o progress plan você vai acabar vendo o resultado você pode espalhar isso aqui pela imagem para poder fazer essa avaliação aí tanto faz se você tá na sua máquina está na máquina de produção é assim que nós podemos fazer os nossos debugs desse build runtime tá E aí comentando as linhas necessárias, acaba fazendo esse processo ser mais eficiente. Porque não deixa as linhas seguintes, porque provavelmente vão ter muitas coisas que vão demorar, até que nesse caso aqui não. Poderia deixar. Mas às vezes tem runs que vai fazer instalação aqui, e aí isso pode tornar o seu processo ineficiente.

---

← [docker image inspect](../m05-otimizacao-de-imagens-docker/f405-m05-a05-docker-image-inspect.md) · [Debugging de imagens com container](../m05-otimizacao-de-imagens-docker/f405-m05-a07-debugging-de-imagens-com-container.md) →
