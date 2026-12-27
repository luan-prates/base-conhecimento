---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "CI/CD & Segurança"
aula: 4
titulo: "Pipeline de Deploy pt3"
duracao: "08:45"
status: transcrita
conteudo_id: 18526
video_id: "44df04d2-b9e3-41dc-83c1-4809db90d817"
temas: []
---

# Pipeline de Deploy pt3

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [CI/CD & Segurança](fc15-m03-ci-cd-seguranca.md)

← [Pipeline de Deploy pt2](../m03-ci-cd-seguranca/fc15-m03-a03-pipeline-de-deploy-pt2.md) · [Pipeline de Deploy pt4](../m03-ci-cd-seguranca/fc15-m03-a05-pipeline-de-deploy-pt4.md) →

## Transcrição

**[00:00]** GitHub deploy. Está aqui o nosso workflow direitinho. Deixa eu ver se ele já terminou. Terminou. Aqui ó, arquivo criado com três caminhos e assim por diante. Tudo descrito aqui conforme eu pedi lá no prompt. Então o workflow está aqui criado. Deixa eu tirar essa telinha de pesquisa. Vou tirar aqui também o prompt. O prompt vai estar disponível para vocês. Eu não sei se eu já falei, mas falando de novo, ele vai estar disponível aqui para vocês. Então a gente vai passar aqui pelo YAML. Vamos fazer um code review aqui basicamente do YAML. O nome, do nosso workflow, deploy app API, o on aqui no push para a branch main, ok? O workflow dispatch, que basicamente são as etapas manuais que a gente pode fazer.

**[00:45]** Então a gente tem aqui toda a descrição dela. E os jobs? O job de teste, o que ele vai fazer? Ele vai instalar as dependências do Python. que é basicamente um comando de fato, igual eu tinha dito lá, a gente vai dar um comando de pip install e assim por diante, vai fazer um run lint, vai usar o lint do próprio Python aqui para fazer um teste e vai rodar alguns testes aqui com o pytest na aba testes aqui, que é o nosso arquivinho aqui. Legal? O build, o que o build vai fazer? Como a gente está rodando localmente, Como funcionaria, assim, se a gente estivesse usando um servidor cloud? Você poderia, por exemplo, na AWS, você poderia fazer um build para mandar para o ECR, por exemplo, que é o repositório de imagens que você coloca essas imagens dos seus projetos lá.

**[01:40]** No nosso caso, como a gente está usando aqui localmente, a gente vai dar um Docker Build Image. Na verdade, esse é o nome do step lá dentro, né? Da parte lá dentro do nosso job. Esse step, ele vai rodar um docker build, menos -t, app, latest e assim por diante. Então, ele vai buildar a imagem para mim e deixar disponível através do Docker. Vai colocar uma tag na imagem nossa, tag image with number, então ele vai gerar lá uma tag com o número de execução, tanto que ele pega aqui github run number, então ele vai, para cada vez que ele rodar aquele job, ele gera uma imagem, daquela execução, legal? Então assim você consegue meio que versionar e ver aquelas imagens ali guardadas. Se tiver dentro de um ECR, por exemplo, você consegue ir vendo como aquela imagem foi evoluída, ok? O deploy, que vai usar o EFS host também, que é a parte que vai depender, esse needs aqui, a dependência, então ele depende do build da etapa anterior, e vai verificar se github .invitename for um push, ele vai fazer, vai iniciar aqui, ok?

**[02:48]** Então, em primeira parte, a gente vai fazer o load da imagem para dentro do K3D, porque a imagem está disponível dentro do Docker. Então, a gente precisa inserir, Fazer a inserção dessa imagem dentro do nosso Cluster Kubernetes. Depois, vai fazer o deploy de todos os arquivos que estão dentro do K3D. Legal? Desculpa, todos os arquivos que estão aqui na pasta. Então, a gente tem um K8s barra. todos os arquivos. Então, ele vai fazer o deploy de cada um desses caras aqui. Ele vai dar um wait rollout, que ele vai esperar todos os caras ficarem ativos. Ficaram ativos, ele vai terminar. Fica nesse wait for rollout aqui do app API. Ele vai ficar também esperando o Postgres ficar pronto e o Heads ficar pronto, que são esses dois caras aqui. Esse é o Postgres, esse é o Heads e aqui é o deploy de fato do nosso serviço. Ok?

**[03:44]** Ficou todo mundo pronto, ele vai fazer um smoke test, que é basicamente só um teste de se nosso serviço está funcionando, se ele está de pé. Ele vai simplesmente fazer um curl lá dentro. Fez o curl, a gente vai terminar ali, deploy está feito. Manual deploy vai fazer exatamente todas aquelas etapas lá. E o destroy, ele vai deletar os recursos do K8s. Então ele vai matar tudo do Kubernetes. Claro que no nosso caso aqui a gente só tem um projeto. Se a gente fosse fazer isso em um ambiente maior, a gente teria que colocar aqui uma definição certinha do que você quer fazer no strike. Ok? Então, feito isso, próxima etapa. Vamos fazer lá o nosso Action Lint, que é simplesmente a gente vai testar se esse YAML está válido, se ele está todo certinho. Então, a gente vai aqui no próprio Visual Studio Code.

**[04:41]** Podemos abrir aqui um terminal e a gente pode fazer um teste. Então, basicamente, vai digitar Action Lint, já está até o comando ali que eu tinha feito antes, .github barra workflows barra security security.yml. Isso aqui é yml. Feito isso, ele vai validar. Não, é que ele não achou o nosso arquivinho. Então, onde que a gente está? App API. Não, eu coloquei security, não é security. Security é a outra pipeline. Está vendo? Eu fiz o teste na outra e troquei as bolas aqui. Deploy.yml. Validou. Vamos de novo. Validou. Não achou nenhum erro na nossa pipeline. Então, basicamente, nossa pipeline está apta e está funcionando. Se eu, por exemplo, viesse aqui e vamos colocar aqui um GitHub Event Name.

**[05:37]** Vamos tentar tirar esse cara aqui e vamos salvar. Já até marcou aqui como erro. E vamos rodar essa pipeline de novo. Vou dar um CLI aqui no terminal. E vamos rodar de novo esse Action Lint. Aqui ele já achou que esse GitHub Name aqui não existe. E aqui me dá todas as propriedades que a gente pode usar lá dentro. Então, são esses erros que a gente tem que pegar. Self-hosted, por exemplo. Esse erro de formatação mesmo. Esse V4 aqui. Provavelmente ele vai aceitar. Vamos ver. Ele aceitou porque ele não entende esse B4, mas algum erro de formatação, algum if que não está legal, etc. Ele vai criticar para você e vai te falar exatamente. Onde está o erro e você pode corrigir. Então, É sempre bom você fazer esse action link depois Que você gerar uma pipeline com o uso de AI. Legal?

**[06:30]** Só para ver se está tudo ok. Além de passar por cada um dos steps aqui para ver se ele ressurgiu de fato. O que você queria ali. Ok? Próxima etapa agora, o que a gente vai fazer? Vamos fazer aqui um push para Uma branch lá dentro do nosso repositório. Então, vamos lá. Git checkout -b. O -b é para criar novas branches, Então, a gente vai fazer aqui subindo, o nome da branch, né? Vamos colocar aqui. Subir, workflow, Deploy. Vamos colocar esse nome de branch aqui. Fiz o checkout para a branch. Lembrando que, quando você estiver na branch main, Para você não ter nenhum problema de branches desalinhadas, Sempre faz um git pull dentro da branch main para ele baixar Tudo que já foi colocado nesse repositório antes de você.

**[07:28]** Então, vamos lá. git add ponto, para a gente adicionar tudo. Você poderia, o ponto aqui, Ele pega tudo que você fez de alteração e adiciona. Você poderia colocar o caminho completo do arquivo, Que ele iria adicionar só aquele arquivo, tá? Como a gente alterou só o deploy aqui que ele criou, A gente vai colocar um git add ponto, ok? Git commit -m, a gente vai colocar aqui uma mensagem de commit, tá? O -m é para a gente colocar uma mensagem de commit. Então, vamos lá, subir. Workflow de deploy para Kubernetes. Ok? Então, fazendo um commit, ok? Adicionei.

**[08:13]** Vocês podem notar aqui que ele saiu do verdinho e agora já está aqui no cinza, Na mesma cor dos outros, porque a gente adicionou ele. Fazer um git push origin, Que é a branch atual, para o nome, o mesmo nome de branch que você criou. Porque ele vai fazer o push lá para o GitHub. Então, Feito isso, push feito para o GitHub, O código já está sincronizado com a nossa branch remota, Que no caso aqui é o nosso GitHub. Ok?

---

← [Pipeline de Deploy pt2](../m03-ci-cd-seguranca/fc15-m03-a03-pipeline-de-deploy-pt2.md) · [Pipeline de Deploy pt4](../m03-ci-cd-seguranca/fc15-m03-a05-pipeline-de-deploy-pt4.md) →
