---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Docker para produção"
aula: 12
titulo: "Deploy do projeto com Swarm"
duracao: "09:03"
status: transcrita
conteudo_id: 16900
video_id: "19018025-1c38-4e0c-83f3-62bc337a24d4"
temas: []
---

# Deploy do projeto com Swarm

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Docker para produção](f405-m10-docker-para-producao.md)

← [Config e secret do Swarm](../m10-docker-para-producao/f405-m10-a11-config-e-secret-do-swarm.md) · [Entendendo o compose.yaml do Swarm](../m10-docker-para-producao/f405-m10-a13-entendendo-o-compose-yaml-do-swarm.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos publicar o projeto com o Docker Swarm. Antes que rodemos o comando para publicar de fato, é necessário rodar este comando que está aqui. Que é o node-update menos menos label-add database igual a true mais o id do node. O que significa isso? Exatamente porque o Postgres vai ter uma réplica E ele tem uma configuração de volume, da mesma forma como nós tínhamos feito para o Docker Compose. Tem aqui o PostgresData, que aponta para a pasta do Postgres e lá em cima a mesma configuração, não mudou nada. Mas se eu faço isso aqui, acontece que o Postgres pode rodar em qualquer nó E aí ele acaba criando esse volume nos três nós de forma desnecessária. E é importante que o banco de dados rode em um nó e o volume esteja nesse mesmo nó por questão de performance, de conveniência. Então, isso aqui está adicionando um label em um nó para que na configuração do container do Postgres está sendo passado um placement constraints, que é uma regra, que está dizendo para o docsform assim, olha, o postgres só vai rodar no nó em que o labels database é igual a true. Então, nós temos essa possibilidade de criar regras e delimitar onde que os containers vão rodar.

**[02:01]** e nesse caso ele vai acabar criando somente o volume nesse lugar porque ele não vai rodar em outro nó então, a primeira coisa que nós devemos fazer é identificar qual o id do nó que nós vamos utilizar eu vou pegar o próprio manager e colocar nele então eu pego esse id aqui vou copiar o comando antes E depois o id. Pronto. Então agora nós temos esse label adicionado e já podemos subir a aplicação. Agora nós vamos rodar o docker stack deploy menos C, esse comando que vai fazer o deploy, apontando para o nosso arquivo, que vai chamar compose-project-swarm.yml, mais um namespace para todo esse projeto. Nós podemos rodar o comando docker service ls, e aqui ele mostra todos os serviços que estão funcionando no cluster. Não temos nada. Então, vamos rodar.

**[03:19]** Comando. Pronto. Tem algo que eu não fiz que é o config, ou melhor, o secret do JWT que eu tinha criado. Então vamos rodar novamente. Aí ele está criando o serviço, está vendo? Sempre com namespace antes, nginx, app e postgres, que são os três serviços. Aí eu posso fazer novamente o docker service ls e ele vai mostrar o serviço, suas réplicas e todas as informações. Apenas o nginx está exposto na porta 80, da mesma forma, mas obviamente já vimos que tem um ingress. E aqui é esperar conforme as regras para que todas as réplicas sejam criadas. O endnex depende do app, então o app vai ter que estar totalmente saudável para que nós vejamos as três instâncias do endnex, mas o banco de dados já está ok. Então vamos rodar aqui novamente. E aí, pronto. Está totalmente funcional. Agora, nós podemos pegar aqui o IP Vamos acessar um barra users que tem dentro da API do Node para ver se ele vai mostrar aqui usuários. Então, está funcionando. Tem também o barra health, que é usado pelo health check. E tem o ready também que acaba, se você quiser ver o banco de dados mais diretamente, é só colocar o barra ready. Podemos pegar Qualquer outro nó. Vai dar de IP público. Colocar com barra ready. Aí está ok. E... Eu tinha acessado o final 204.

**[05:29]** 95, então é esse aqui de cima. Barra, ready. Pronto. Está funcional, tão bem. Ao acessar diretamente o no, podemos fazer o docker ps, pra ver exatamente quais os containers que estão rodando. Então, eu estou no manager, eu tenho um nginx, com o Node mais o banco de dados. Pegando o Node 2, ao fazer um dockerfs temos apenas outro nginx com o Node. E claro que no nó 3 um nginx com a aplicação Node. Então ele diluiu as três réplicas nos três nós. Nesse caso Nós poderíamos colocar o tráfego nesse droplet que ele redireciona para os outros. O ingress faz o load balance entre os nós. Voltando para o nosso exemplo.

**[06:55]** porque como nós estamos com o indinex diluído nos três nós, quando o ingress recebe, ele vai redirecionando. Ainda aqui na frente, por outras questões, daria para poder fazer a criação de um load balancer, por exemplo, eu poderia criar um load balancer para poder organizar melhor o acesso dessas máquinas ou privá-las de serem acessíveis diretamente na internet, aí seriam outras questões de cloud que eu não vou entrar aqui no momento. Mas é que nós já vemos como que é bem mais robusta uma configuração de deploy dessas aplicações.

**[07:42]** Eu já tinha falado antes sobre isso, mas agora é o momento certo para que nós possamos sempre lembrar que o docker swarm não faz build. Ele apenas vai trabalhar com a tag image. Na verdade, se você tiver um build aqui, ele não vai dar nenhum erro. Ele só vai mostrar um warning na hora que você tentar fazer um deploy. Ele vai ignorar essa instrução. Então, é necessário que você faça o build anteriormente. Eu vou abrir a pasta do código-fonte do curso. Eu tinha criado aquele docker bake. Então antes, vá em source production, execute docker build x bake, ou docker bake, e faça a compilação. Depois, puxe. E aí sim você testa o deploy.

**[08:42]** Porque na hora que você testasse sem fazer o build, obviamente ele ia mostrar um erro. Porque ele ia falar que a imagem não existe e não consegue fazer o deploy. Pronto, então, conseguimos finalizar esse deploy. Vamos entender esse arquivo do swarm na próxima aula.

---

← [Config e secret do Swarm](../m10-docker-para-producao/f405-m10-a11-config-e-secret-do-swarm.md) · [Entendendo o compose.yaml do Swarm](../m10-docker-para-producao/f405-m10-a13-entendendo-o-compose-yaml-do-swarm.md) →
