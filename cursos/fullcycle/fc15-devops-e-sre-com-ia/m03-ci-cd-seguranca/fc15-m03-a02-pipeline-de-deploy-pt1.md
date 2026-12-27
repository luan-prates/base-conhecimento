---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "CI/CD & Segurança"
aula: 2
titulo: "Pipeline de Deploy pt1"
duracao: "10:23"
status: transcrita
conteudo_id: 18521
video_id: "12be096c-b38e-4817-b760-83da92f7b717"
temas: []
---

# Pipeline de Deploy pt1

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [CI/CD & Segurança](fc15-m03-ci-cd-seguranca.md)

← [Introdução](../m03-ci-cd-seguranca/fc15-m03-a01-introducao.md) · [Pipeline de Deploy pt2](../m03-ci-cd-seguranca/fc15-m03-a03-pipeline-de-deploy-pt2.md) →

## Transcrição

**[00:00]** Então vamos lá, pessoal. Começando aqui, a gente vai falar um pouco da pipeline de deploy. Vamos passar aqui para as partes teóricas, para a gente saber o que é uma pipeline. E depois vamos colocar a mão na massa para fazer a geração dessa pipeline e fazer a validação, se ela está ok, se está tudo certo, para a gente depois subir para o nosso ambiente. Então, a primeira parte aqui, a gente vai falar só da anatomia de um workflow. que é a nossa pipeline. Basicamente, entenda que o workflow e a pipeline são a mesma coisa, só nomes diferentes. Então, o workflow, a pipeline, roda lá dentro do GitHub usando o GitHub Actions, que é basicamente um YAML, que é a declaração de um YAML com o que ele deve fazer e o que ele deve chamar, lá dentro do seu runner. O runner é onde, de fato, vai se fazer a execução das atividades. Então, basicamente, o GitHub Actions vai orquestrar, fazer as chamadas, validar a chamada anterior, mandar para a próxima, e o runner é que vai fazer a execução. Então, na primeira parte ali, a gente tem a ação, desculpa, a trigger.

**[01:21]** A trigger vai disparar o workflow, o que você vai iniciar aquele action, aquele workflow, ok? Então, seja um push para uma branch, seja um pull request que foi iniciado, ele vai disparar o workflow. Um workflow dispatch, que basicamente é você iniciar ele de maneira manual. Ou tem a possibilidade também de fazer um scheduler, que basicamente é você agendar aquela tarefa ali para fazer o início, ok? No nosso projeto, a gente está usando uma trigger aqui, que é quando a gente faz o merge para a main, para a branch main. Iniciou o merge, fez o merge para a branch main, ele vai iniciar o nosso workflow. Vai começar aqui. Combinado?

**[02:07]** Os jobs, que são as unidades de execução. Então, a gente tem um workflow, que é basicamente todo o fluxo de processo ali. E lá dentro... a gente tem os jobs. Então, eles podem rodar em paralelo, podem rodar sequencial, podem rodar dependendo um do outro, dependendo da saída do outro, o próximo pode iniciar. Então, na nossa pipeline aqui, a gente vai contar com três etapas, que são o test, o build e o deploy, que vão ser sequenciais, e cada um vai depender do anterior. Se um falhar, o próximo não continua. Mas você pode fazer e montar seu workflow da maneira que desejar. Ok? A gente aqui no ponto 3, a gente vai ter os runners. No nosso caso aqui, nosso runner é self-hosted, que basicamente eu estou rodando isso dentro da minha máquina, ela está rodando localmente aqui, o workflow está rodando, o workflow não, o runner está rodando localmente dentro da minha máquina, o workflow sempre lá no Git, no GitHub, orquestrando o que os runners vão fazer.

**[03:08]** Então, o runner está rodando local na minha máquina. Então tudo que eu fizer lá, ele vai mandar o comando aqui para ser feito dentro do meu computador. Os steps, que são as ações dentro do job. Então, cada job pode ter vários steps ali. Então, Você pode rodar um PyTest, o exemplo aqui que está na tela tem um PyTest. A gente pode rodar algum comando de shell, a gente pode rodar ele de alguma forma. A gente pode fazer um arquivo Python e pedir para ele rodar. A gente tem várias possibilidades aqui dentro dos steps, dentro dos jobs. Ok? Só um adendo, aqui é o nome do seu job, tá? Depois de jobs, aqui a gente tem o nomezinho dele.

**[03:55]** Então, no caso aqui, é só um job de teste. E aqui são as etapas dele, o que ele vai seguir de etapa aqui. E por fim, a gente tem as envs, que são as variáveis de ambiente que a gente vai usar. Essas variáveis a gente pode armazenar dentro do GitHub. Lá dentro tem uma parte que a gente consegue colocar as variáveis de ambiente. E durante a execução do workflow, ele consegue recuperar essas variáveis. Então, seja um token de um serviço, seja uma URL de algum serviço, seja qualquer tipo de variável de ambiente, você pode colocar lá dentro, que o workflow vai herdar isso e vai conseguir usar dentro do runner, beleza? No nosso caso, a gente tem lá um DBURL.

**[04:44]** A gente tem um LLM base URL e tem um Sonar token, que é o SonarQube que vai fazer a parte ali da segurança, que a gente vai fazer na etapa seguinte aí, ok? Então, próxima pasta aqui, a gente vai gerar essa pipeline. Não vamos escrever ela... de ponta a ponta, a gente vai entregar um prompt para o LLM, ele vai se basear no nosso projeto, então a gente vai ter o projeto, a gente tem o projeto, o API app, e ele vai se basear nesse projeto, tem todas as descrições lá dentro do prompt, e vamos gerar um pipeline com a IA, ok? Então, ele vai gerar um YAML a partir do contexto do REPL, e vai... Conseguir pegar tudo que tem no Apple, mais o que a gente mandar no prompt e vai gerar o YAML para a gente, que é aquele YAML que eu mostrei aqui na tela anterior.

**[05:41]** Ele vai gerar exatamente esse YAML aqui com o nome deploy.yaml. Seguindo, ele pode ter suporte para multi-ends aqui. Tem essa parte aqui de matrix build, caching, circuit management, a gente vai tudo lá dentro. E o GitHub Actions. que a gente vai usar, mas ele pode gerar também GitLab CI, CircleCI, Azure Pipelines, a gente pode gerar em qualquer lugar. Depende do que você está usando, tá bom? Validações obrigatórias aqui que a gente precisa fazer nesse cara que a gente está gerando. Primeiro ponto, nunca usar o pipeline direto em produção, que é o que a gente falou na aula anterior, né? que é sempre a gente validar o que a IA gerar.

**[06:30]** Segundo ponto, no nosso caso aqui, nós não vamos passar por uma branch de teste, a gente vai direto para quando fizer o merge para a main, ela vai executar, porque eu não criei nenhuma branch de teste, a gente vai mandar para o GitHub fazer o merge e a pipeline vai iniciar. O terceiro passo, vamos validar o YAML que foi gerado com essa action link. Basicamente, ele vai validar a estrutura do seu pipeline que você gerou ali. Então, ele vai validar se está ok, se está formatado. Se não tem nada de errado ali no seu Yable que você declarou. No caso nosso, que a AI declarou. Ok? E sempre fazer um code review humano ali. Bate o olho, vê se ele gerou tudo, se está tudo ok ali, como você espera, de acordo com o que você mandou descrito no prompt para a AI gerar. Então, Eu já falei um pouquinho do que a gente vai gerar aqui, mas vamos repassar aqui. Deploy Pipeline, que é basicamente o fluxo de deploy automatizado de tudo que a gente construiu na aula passada.

**[07:39]** Então, a gente tem três caminhos workflow aqui. Um push para main, que vai disparar o deploy automático, e depois tem dois jobs manuais que a gente pode refazer o deploy, se for necessário. Por exemplo... O servidor caiu aqui, morreu as coisas, algo do tipo. Você pode refazer o deploy a partir da pipeline. Ou você pode destruir o ambiente. Você pode remover tudo. Nosso caso aqui, a gente vai fazer o deploy automático e depois destruir o ambiente. Porque quando a gente fizer a parte de segurança, eu vou construir tudo do zero de novo para mostrar para vocês como vai funcionar. Legal? Então, feito o push para a main. Feito o merge aqui para mim, a gente vai iniciar nossa pipeline, que vai contar com o test, com o build e depois o deploy no K3D, que é o deploy no caso do Kubernetes.

**[08:32]** Os dois de baixo aqui são os jobs manuais que a gente pode iniciar, que é o job de deploy, que é refazer o deploy, e o job aqui de dispatch, que é basicamente a gente... o DispatchDestroy, que a gente pode fazer a chamada para destruir todo o ambiente. Então, ele vai destruir todo o StatefulSet, todo o Deploy, todo o ConfigMap que nós geramos lá. Legal? Então, vamos gerar esse YAML aqui agora com vocês e vocês acompanham o passo a passo. Mas antes de gerar o YAML, vou mostrar para vocês um pouco da configuração lá dentro do GitHub e como vocês vão fazer essa configuração. Vai ter um manual, tá? Dentro aí dos seus materiais, que é o manual de passo a passo, como você pode configurar isso, porém eu vou mostrar aqui também onde que a gente vai configurar, ok?

**[09:26]** Então, bora lá. Vamos fazer aqui nossa pipeline de deploy. Na demo 1, a gente vai gerar um deploy .yaml, vamos validar, vamos fazer o push para main, teste, esse aqui já é a pipeline, né? Teste, build, deploy no K3D, ok? Primeira parte, vamos gerar o deploy -emo com o open -code -go, validar com o action -lint, corrigir eventuais problemas, se quando a AI gerar tiver algum problema, vamos fazer o push para a branch e fazer o merge para a main, e vamos rodar a pipeline, e vamos fazer um smoke -test aqui, e depois o manual deploy, ok? Aqui é só o fluxo de como isso vai acontecer, depois fazer o destroy do ambiente.

**[10:19]** Falei deploy, mas é destroy, depois a gente vai destruir o ambiente.

---

← [Introdução](../m03-ci-cd-seguranca/fc15-m03-a01-introducao.md) · [Pipeline de Deploy pt2](../m03-ci-cd-seguranca/fc15-m03-a03-pipeline-de-deploy-pt2.md) →
