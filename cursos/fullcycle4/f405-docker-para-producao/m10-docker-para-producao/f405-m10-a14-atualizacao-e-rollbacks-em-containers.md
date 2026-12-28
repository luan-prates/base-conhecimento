---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Docker para produção"
aula: 14
titulo: "Atualização e rollbacks em containers"
duracao: "07:47"
status: transcrita
conteudo_id: 16902
video_id: "d6733992-8d7b-49b1-b44d-cefe9fdeedd1"
temas: []
---

# Atualização e rollbacks em containers

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Docker para produção](f405-m10-docker-para-producao.md)

← [Entendendo o compose.yaml do Swarm](../m10-docker-para-producao/f405-m10-a13-entendendo-o-compose-yaml-do-swarm.md) · [Continuous Deployment](../m10-docker-para-producao/f405-m10-a15-continuous-deployment.md) →

## Transcrição

**[00:00]** Nesta aula eu quero mostrar como fazer atualizações e rollbacks com o Docker Swarm. Como nós já vimos que ele não trabalha com builds, então nós vamos ter que brincar fazendo um push antes. Eu não vou rodar o processo de CI, nós vamos fazer de forma manual. Nós podemos colocar aqui no server tem essa parte aqui de docker para produção então vou colocar um monte de uns na frente fazendo um docker bake e aqui eu tenho a nova imagem com letras poderia subi-la para substituir mudando a tag Ou subindo uma nova versão. Na verdade, tanto faz. A questão é como você está identificando essa mudança. Vamos fazer aqui o push. Diz que vai ser bem rápido. Foi uma mudança muito simples.

**[01:09]** Ok. Então, eu já tenho os meus serviços de pé, mas agora que nós vamos fazer esse redeploy, nós temos que ter consciência que vão subir mais containers além dos que estão rodando. As máquinas precisam ter recursos. A configuração que nós tínhamos feita, inclusive o que você já vai encontrar no código-fonte, vai ser uma configuração mais modesta. Eu fiz uma redução dos recursos utilizados em relação a CPU e memória, eu mudei de todos os três para deixar algo bem mais modesto. Se você quiser fazer uma configuração melhor, crie uma máquina com mais CPU, com mais memória, a questão é que você tem que somar para ver se tudo isso aqui está condizente com o que pode rodar na máquina multiplicado pelo número de réplicas.

**[02:03]** Então, depois de fazer essa modificação, basta rodar o dockerstack apontando para o docker-compose myapp. Então, ele já sobe em todos os serviços. Pronto. Ele está com 4 barra 3, mas daqui a pouco ele vai colocar 3 de novo. Nós podemos pegar Qual que foi o endpoint que nós mudamos? Foi o raiz, não foi? Então, olha só. Ele não mudou aquela modificação que foi feita. Por quê? Nós estamos ainda no latest. Ele não viu nenhuma diferença. Ele vê que ele já tem a imagem local, ele não puxa ela novamente do registro.

**[03:04]** Então, se eu quiser usar um latest, eu tenho que forçar, falar com ele, você vai puxar a imagem de novo, você vai fazer o deploy dele novamente. Se eu mudasse a tag, seria simples. Só rodando aquele comando ali, ele identificou, pera aí, eu não tenho essa tag aqui. Então, ele vai puxar a imagem e vai publicar a nova versão. Então, para fazer o deploy, ou eu chego aqui e coloco o digest da imagem, Ou se eu não quiser alterar esse arquivo, nós vamos fazer o comando docker service-update, passando "-image", eu vou voltar lá para o build, vamos pegar aqui o endereço da imagem, dois pontos latest, arroba, o chá mais o daigast que é na verdade poderia ter copiado chá256 mais o daigast então coloco tudo isso aqui barra pra que você consiga entender melhor e o myapp app e ainda poderia passar aqui um menos menos force pra forçar ele fazer o redeploy das réplicas. Então eu estou pedindo a atualização somente desse serviço passando a nova imagem. Ele vai atualizar dentro das suas informações. Então vou dar um Enter. E o que eu fiz aqui de incorreto? Eu coloquei

**[04:59]** A imagem later está roubada... Ah, aqui está... Na verdade o meu comando multilinha não funcionou muito bem. Então, ele vai subir réplica a réplica verificando health check e depois vai disponibilizar o acesso. Uma outra forma mais agressiva, e essa seria totalmente ineficiente, é chegar em cada nó, excluir a imagem, pedir pra ele fazer o pull, ou na verdade poderia só excluir a imagem e pedir pra ele fazer o deploy de novo, porque ele vai forçar o pull. Então, é necessário entender como funciona esse sistema. Sempre que ele verifica que é a mesma tag de antes, então ele não tem nada a fazer.

**[05:57]** Vamos agora acessar. A aplicação está aqui. Então, todo mundo tem que ter... Esse aqui está com mais um. Todo mundo tem que ter esse mesmo resultado. Se quisermos fazer o rollback, temos que executar docker service rollback myapp app. Então ele vai fazer o mesmo processo, porém colocando a versão anterior. Aí ele vai iniciar, verificar se está rodando, subir todas as réplicas, esperar alguns segundos, elas estarão disponíveis e nós voltaremos a ver o mesmo resultado de antes. Já está na segunda.

**[06:55]** Nós podemos continuar acessando a aplicação normalmente. Ela já até voltou. Na verdade não era aqui. Viu que ele não tinha terminado ainda, mas ele já estava redirecionando o tráfego, porque à medida que as novas aplicações vão chegando, ele redireciona esse tráfego. Então agora nós teremos no 1, 2 sem o 1, e 3 sem o 1 também. Então, essa aqui é um pouco da dinâmica de como seria a manutenção. Nós temos esses comandos, essas várias formas de fazer update, update somente para um serviço, ou passo o arquivo todo novamente, ele verifica as diferenças, até mesmo se tiver uma tag, ele já vai fazer o novo deploy, e assim nós vamos criando a nossa manutenção e gerenciamento do cluster também.

---

← [Entendendo o compose.yaml do Swarm](../m10-docker-para-producao/f405-m10-a13-entendendo-o-compose-yaml-do-swarm.md) · [Continuous Deployment](../m10-docker-para-producao/f405-m10-a15-continuous-deployment.md) →
