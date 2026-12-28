---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Pipelines, GitOps e ArgoCD"
modulo: "Build Automatizado"
aula: 1
titulo: "Conceitos"
duracao: "09:23"
status: transcrita
conteudo_id: 18943
video_id: "4540c793-91f1-497d-995f-a358e5eda41d"
temas: []
---

# Conceitos

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Pipelines, GitOps e ArgoCD](../f425-pipelines-gitops-e-argocd.md) › [Build Automatizado](f425-m03-build-automatizado.md)

← [Conceitos Workflow](../m02-github-actions-na-pratica/f425-m02-a02-conceitos-workflow.md) · [Dockerfile](../m03-build-automatizado/f425-m03-a02-dockerfile.md) →

## Transcrição

**[00:00]** Bom, galera, vamos lá, voltando aqui pro nosso módulo 3. A gente já fez no nosso módulo 2, né, a gente já fez a nossa primeira pipeline. A gente fez o nosso Hello World pra entender, né, como funciona lá no GitHub Actions, como executa o nosso workflow. Aí depois a gente começou a fazer o nosso build, fez os testes, né, da nossa app. Só que assim, depois do teste, a nossa aplicação ainda não tá pronta pra ser deployada no servidor. Então assim, ela ainda não tá pronta pra gente ir lá e executar o deploy. E como que a gente faz essa parte do deploy, né? A gente vai fazer o nosso deploy, a gente precisa empacotar a nossa aplicação. Então a gente precisa gerar um jar ou um executável da nossa aplicação pra rodar no servidor. E como a gente vai fazer isso? A gente vai automatizar o nosso processo de build com os containers.

**[00:49]** E como que a gente vai fazer isso? A gente vai fazer o nosso build com containers, utilizando o Docker e o Docker Build Cloud. Então a gente vai comparar como é rodar o build aqui local, como é rodar na cloud do Docker Hub. Então a gente vai passar por todas essas etapas nesse módulo 3. E qual que é o objetivo do nosso módulo? Bom, primeiro a gente vai empacotar a nossa app e gerar uma imagem a partir desse pacote, criando lá o nosso Dockerfile em multistage, ou seja... cada etapa vai ser responsável, cada estágio é responsável por uma parte da execução para gerar a nossa imagem, para gerar o nosso pacote deployável no servidor. Depois a gente vai pegar essa imagem e vai publicar no Docker Hub, através da nossa pipeline.

**[01:37]** E aí a gente vai usar o nosso Docker Build Cloud para garantir um build mais rápido, consistente e multi-arquitetura. Depois a gente vai comparar. O build no runner comum e no runner lá da nossa cloud do Docker. E aí, em linhas gerais, onde que a gente tá nessa nossa esteira, né? Dessa nossa pipeline. Bom, no módulo anterior, a gente fez o build e os testes. Ou seja, essa etapa já tá verde, já tá aprovada. A gente já passou dessa etapa. Agora a gente vai entrar na parte de empacotamento. Ou seja... a gente vai gerar aquele pacotinho responsável por fazer o deploy dentro do nosso servidor. É o pacotinho onde tem a nossa aplicação, onde é o executável da nossa aplicação.

**[02:22]** Então a gente vai empacotar dentro de um container para garantir um monte de benefícios que a gente vai ver agora nesse curso. Então a gente vai poder garantir que as dependências estejam lá, a gente vai poder garantir o funcionamento da nossa aplicação. Tudo isso a gente vai aprender nessa etapa, que é essa etapa, vai ser a base para a gente ir para os próximos passos, que é o deploy. Bom, e por que a gente vai utilizar os containers? Porque eles são tão benéficos hoje na etapa de construção de software que a gente tem, né? Bom, aqui a gente encerra aquele famoso problema na minha máquina funciona. E geralmente na nossa máquina a gente tem um Pouco mais de liberdade de instalar dependências, de instalar algumas necessidades que a gente precisa para rodar a nossa aplicação.

**[03:09]** No nosso ambiente local. Bom, e os containers também garantem a consistência entre os ambientes. Então a gente consegue garantir que a forma que a nossa aplicação roda aqui na nossa máquina local. Ela vai também rodar nos ambientes produtivos. Ou de testes como homologação e desenvolvimento na nuvem. A gente também garante uma construção mais rápida. Porque dentro do container a gente vai ter todas as nossas dependências. Tudo aquilo que a nossa app precisa para executar de uma forma saudável. A gente também consegue isolar e controlar a versão das nossas dependências. Então, às vezes, a gente pode ter um ambiente, um servidor, uma versão do Java defasada, mas através dos containers a gente consegue instalar a versão do Java que a gente precisa. Às vezes, a gente também pode ter algumas dependências que poderiam causar duplicidade de versões.

**[04:09]** Tá na nossa aplicação, a gente consegue isolar independente do ambiente que a gente vai instalar. Isso também traz pra gente outro benefício, que é a portabilidade. Então, independente da máquina que eu possa executar, independente da cloud que eu vou executar, desde que ela esteja isolada dentro do container, a gente consegue executar ela em múltiplas clouds. Isso também nos dá o poder de escalabilidade, ou seja, como a gente pode instanciar vários containers, se a gente tem um acesso ou um... um tráfego muito alto dentro da nossa aplicação, a gente pode escalar, criar novas instâncias daquela versão da aplicação para atender mais clientes. Bom, e uma das coisas básicas que a gente precisa entender também são os conceitos de imagem e container. O que é imagem? A imagem é um molde imutável.

**[04:57]** Dentro dessa imagem a gente vai ter o nosso código, vai ter as dependências, vai ter o runtime, ou seja, ela é a base, ela é uma estrutura que permite a gente criar containers a partir dessa imagem. A gente consegue versionar por tag, ou seja, a gente consegue criar uma imagem com algumas funcionalidades e depois versionar e adicionar novas funcionalidades que a gente ainda pode colocar em um outro momento em produção. E uma informação importante é que a imagem não executa ações diretamente, ou seja, ela só é a base para a criação de containers. E os containers, são as instâncias em execução dessas imagens. É como na orientação a objetos. A gente tem uma classe e essa classe pode ter inúmeras instâncias.

**[05:45]** Assim é aqui. Então a imagem é a nossa classe lá. A classe dentro da orientação a objetos. E o container são as instâncias que a gente cria a partir dessas imagens. Então, uma mesma imagem pode servir em vários containers. Outro ponto que a gente já falou é que ele sempre vai rodar igual em todo lugar. O container tem a imagem que garante tudo aquilo que ele precisa ter. Ou seja, ele vai ter as dependências, a versão do Java, vai ter cada passo de como ele deve ser executado e como esse container deve ser criado através dessa imagem. E como que a gente cria essa imagem, né? A gente cria essa imagem através do Dockerfile. O Dockerfile é um arquivo onde ele vai ser a receita da nossa imagem.

**[06:31]** Ou seja, ele vai ter cada etapa do que a gente quer que é aquela... imagem contém então, por exemplo, para nossa app Java, a gente vai declarar qual é a versão do Java, a gente vai declarar cada step que a gente quer que ele execute, ou seja, ele vai copiar o arquivo, ele vai rodar o build, tudo isso dentro da nossa imagem. Dentro do nosso Dockerfile, e cada instrução que a gente faz, cada instrução que a gente cria dentro do nosso Dockerfile, ela entra como uma camada, ou seja, uma layer. Então, cada layer é como se fosse um bolo. Então, a gente cria uma camada, depois cria o recheio, cria mais uma camada de bolo, até chegar na cobertura. E é assim que a gente faz aqui no nosso Dockerfile.

**[07:18]** Então, aqui as camadas são reaproveitadas. Ou seja, se não mudou, reaproveita a camada pronta, em vez de refazer aquela camada. Outro ponto importante, assim, é que as camadas que não são alteradas, elas são reaproveitadas. Se aquela camada ou aquela instrução não sofreu alteração, ela não é refeita, mas ela é reutilizada. E assim, a gente garante um tempo menor de build e da execução da nossa pipeline, tornando o processo assim mais rápido. Então, a partir disso, quando uma camada é alterada, afeta todas as demais, a ordem das instruções que a gente coloca... Afeta diretamente o nosso build. Ou seja, se a gente coloca uma instrução que vai ser constantemente alterada, ela sempre vai alterar o nosso build.

**[08:10]** Fazendo com que outras camadas, que não têm tanta alteração, sempre sejam refeitas. E aqui entra uma regra importante que garante a velocidade do nosso build. Então, o que muda pouco vem primeiro. O que muda sempre vem depois. Ou seja, se a gente tem alguma etapa que sempre está sofrendo modificação, a gente coloca depois de etapas que não sofrem tanta modificação. Por exemplo, a criação do arquivo .xml. Geralmente, a gente não inclui tantas dependências regularmente no nosso código. Ou seja, essa é uma camada, uma etapa dentro do nosso Dockerfile que pode vir antes. Então, aqui a gente tem um exemplo de um Dockerfile bom e de um Dockerfile ruim. Bom, no Dockerfile bom, o que a gente faz? A gente copia primeiro o nosso .xml, carrega as dependências e só depois a gente faz a execução do pacote. Ou seja, quando a gente faz isso, a gente garante que as dependências vão estar em cache.

**[09:12]** A gente garante que as dependências ali não precisam ser sempre modificadas e garante uma velocidade maior na execução do nosso Dockerfile.

---

← [Conceitos Workflow](../m02-github-actions-na-pratica/f425-m02-a02-conceitos-workflow.md) · [Dockerfile](../m03-build-automatizado/f425-m03-a02-dockerfile.md) →
