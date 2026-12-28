---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Statefulsets e volumes persistentes"
aula: 6
titulo: "Criando volumes dinamicamente com statefulset"
duracao: "10:29"
status: transcrita
conteudo_id: 6882
video_id: "30b54956-6e16-4bee-bab8-eced96732dfa"
temas: []
---

# Criando volumes dinamicamente com statefulset

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Statefulsets e volumes persistentes](f305-m08-statefulsets-e-volumes-persistentes.md)

← [Criando headless service](../m08-statefulsets-e-volumes-persistentes/f305-m08-a05-criando-headless-service.md) · [Devo usar meu banco de dados no kubernetes](../m08-statefulsets-e-volumes-persistentes/f305-m08-a07-devo-usar-meu-banco-de-dados-no-kubernetes.md) →

## Transcrição

**[00:00]** Fala pessoal, tudo bem? Agora a gente vai colocar a cereja no bolo. O que você viu até agora aqui, acredito que deixou muito claro a flexibilidade que a gente tem de conseguir trabalhar com dados persistentes, utilizando StatefulSet, utilizando o Kubernetes, ok? A gente consegue criar ordens, a gente consegue trabalhar com HeadlessServer, a gente consegue garantir um nome fixo para cada pod, para que a gente nunca fique na mão. O grande ponto é que, ao mesmo tempo, o nosso banco de dados vai precisar gravar dados no banco, a gente vai precisar de um volume persistente para esses dados ficarem guardados, afinal de contas, se um pode morrer, a gente não quer perder todos os dados. Então a gente aprendeu que a gente pode criar um PersistentVolumeClaim e esse PersistentVolumeClaim vai gerar um volume, e daí ele vai dar um bind com o nosso pod e vai ficar tudo feliz.

**[01:00]** O grande ponto é que, em alguns casos, você vai querer criar um banco de dados por réplica. Por exemplo, eu tenho 5 MySQL, eu vou querer também, além de gerar aplicação MySQL, eu vou querer criar 5 volumes persistentes para eu guardar os dados desse meu MySQL. E isso eu não quero fazer manualmente, porque toda vez que eu escalar, eu não quero sair criando na mão qual é um PersistentVolumeClaim que eu quero fazer. E se tivesse uma forma de, toda vez que eu trabalhar com StatefulSet e eu aumentar a minha quantidade de réplicas, automaticamente ele gera um novo volume persistente para mim automaticamente. Sim, isso é possível para a gente fazer. E ao invés, nesse caso, de a gente chegar aqui e trabalhar aqui com o PersistentVolumeClaim e sair criando, basicamente o que a gente vai fazer é botar um pedaço desse template aqui dentro do nosso próspero StatefulSet. E aí, todas as vezes que nós criarmos novas réplicas, novos volumes vão ser criados e atachados aí na nossa aplicação.

**[02:11]** Wesley, eu quero aprender a fazer isso! Então vamos fazer essa parada aqui. Basicamente, o que eu vou fazer aqui é, eu vou criar uma área chamada de volumes, volumeClaimTemplate, legal? Então aqui eu vou basicamente criar o template de volume que eu quero que seja utilizado todas as vezes que eu escalar uma nova réplica minha, legal? Então aqui eu vou colocar aqui, metadata, e dentro da minha metadata eu vou colocar name, eu vou colocar aqui, maisqlvolume, por exemplo, eu vou chamar esse cara aqui.

**[02:58]** Depois disso, eu vou ter que setar a especificação desse camarada, né? Basicamente é isso, a metadata vai pra cá, a especificação vai pra cá. Especificação, como é que funciona essa especificação? Primeira coisa, AccessModes, e aqui eu vou colocar o que é o mais comum, o ReadWriteOnce. É muito arriscado, nem todos os mecanismos permitem ReadWriteMany. Na maioria das vezes você vai querer que somente você grave, você não vai poder ter várias pods e nodes gravando ali no mesmo seu volume. Então, não são todos os mecanismos que permitem. E agora, o que eu vou colocar aqui também? Eu vou colocar Resources, e nesse meu Resources eu vou colocar Requests, e no meu Requests eu vou colocar Storage, por exemplo, eu vou colocar 5GB.

**[03:59]** Aqui pra mim. Isso é um ponto importante, ele está reclamando de alguma coisa aqui pra mim. Unexpected Volume Claim Template. Cara, é isso mesmo, não sei por que ele está me pentelhando aqui com Volume Claim Template. É isso aí, metadata, o spec vai dentro aqui do metadata, aparentemente está tudo certo. Não sei por que ele está reclamando com esse cara aqui. Bom, eu vou ignorar, espero que esse erro não nos atrapalhe, se atrapalhar a gente tenta descobrir o que está rolando. Agora que eu tenho esse template, será que não é uma linha pra frente? Deixa eu ver uma coisa.

**[04:45]** Ah, é nessa linha aqui. Eu acho que é nessa linha aqui dentro do spec, será que é? Vamos ver. Agora, o que acontece aqui, galera? Eu vou, nesse nosso caso, dentro do meu container aqui do meu MySQL, eu vou fazer o seguinte, eu tenho a parte de variáveis de ambiente, e agora aqui eu vou colocar o meu famoso Volume Mount, onde eu vou colocar o mount path, que é barra var, barra lib, barra mysql, que é onde os arquivos do MySQL ficam gravados. E o name, eu vou colocar o nome do meu volume que eu criei aqui ó, mysql volume. Então, o que eu estou querendo dizer aqui nesse momento, é que a todo momento que eu criar uma nova réplica, o que vai acontecer, ele vai gerar automaticamente uma claim, e vai separar um volume, e vai atachar esse volume pra esse meu determinado pod. Legal? Vamos ver se essa parada funciona? Vamos.

**[05:51]** Primeira coisa, pra garantir, eu vou dar um delete, não é nem o service que eu quero deletar. Delete deploy mysql, não é nem o deploy né, é state full set. State, state full set. Prontinho, deletei esse cara, e agora eu vou criar outro, kubectl apply-f k8s state full set, e criou o nosso camarada. Vou dar um kubectl get pods, tá criando aqui os meus pods, mysql 0, 1, daqui a pouco vai criar o 2, ele vai criando por ordem, mas até então tudo bem. Mas como que eu quero saber se os meus volumes funcionaram? Então nesse caso, o que eu vou fazer, eu vou dar um kubectl get pvc, persistent volume claim, e olha só o que a gente tem aqui meu povo. Nós temos aqui os volumes que a gente criou baseado no nosso mysql. Então olha só, mysql 0, 1, 2 e 3 aqui pra gente. Então a gente já tem esses volumes prontinhos aqui pra gente rolando. Vamos dar um get pods, então todos esses meus pvcs estão aqui, ou seja, ele criou um volume bonitinho pra cada cara. Mas o mais legal de tudo isso não é isso, sabe o que é o mais legal? O mais

**[07:36]** legal é o seguinte, vamos imaginar que o Wesley, ele vem aqui por algum motivo e delete esse pod aqui, mysql 1, por algum motivo. Se eu deletar o mysql 1, o que vai acontecer? O scheduler do kubernetes vai perceber que eu matei um pod, que um pod morreu, ele vai criar um outro, e esse volume 1 vai ser reatachado nesse cara, ou seja, mesmo esse pod tendo morrido, o volume não foi apagado, e muito pelo contrário, quando esse mysql novo subiu aqui, esse volume foi atachado com ele. Então realmente galera, essa é uma pegada muito mas muito forte, porque você consegue trabalhar de uma forma extremamente eficiente, trabalhando com statefulset. Basicamente, você consegue criar réplicas de forma ordenada, matar as réplicas de ordem ordenada, você consegue criar um headless server, serve-se pra fazer a sua requisição cair no serviço que você quer, e você consegue criar templates de volumes, que a cada pod que é criado, ele gera um volume e atacha nesse template. E o mais legal é que se você mata um determinado pod, o volume não vai ser removido, muito pelo contrário, assim que esse pod for recriado, ele reatacha naquele volume. Então a gente acaba tendo uma solução mais do que completa, para que você consiga trabalhar com aplicações

**[09:18]** que necessitam guardar dados, trabalhar com volumes persistentes, que precisam ter ordem de criação, ordem de remoção, que você consiga contar com o índice do nome do seu pódio. Por exemplo, eu sei que sempre o mysql-0 é o meu master. Acabou, eu quero fazer leitura, é pro meu master. Acabou, não tem problema nenhum aqui nesses casos, beleza? Pessoal, de coração, eu espero que você tenha entendido. Eu recomendo, obviamente, que você refaça esses exercícios aqui, porque vai ajudar a você brincar, a entender, a bater um pouco a cabeça, para você conseguir simular isso que a gente fez, e entender realmente esses benefícios de quando a gente está trabalhando com o Stateful Set. No próximo vídeo, todavia, eu vou dar a minha opinião sobre o que eu acho de aplicações Stateful Set no Kubernetes.

**[10:20]** Então, bora para o nosso próximo vídeo.

---

← [Criando headless service](../m08-statefulsets-e-volumes-persistentes/f305-m08-a05-criando-headless-service.md) · [Devo usar meu banco de dados no kubernetes](../m08-statefulsets-e-volumes-persistentes/f305-m08-a07-devo-usar-meu-banco-de-dados-no-kubernetes.md) →
