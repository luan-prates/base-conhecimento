---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Pipelines, GitOps e ArgoCD"
modulo: "Build Automatizado"
aula: 7
titulo: "Demo Cloud Build"
duracao: "07:19"
status: transcrita
conteudo_id: 18949
video_id: "0fd9daf0-bbd1-4dc8-90b9-f7565c96ce3b"
temas: []
---

# Demo Cloud Build

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Pipelines, GitOps e ArgoCD](../f425-pipelines-gitops-e-argocd.md) › [Build Automatizado](f425-m03-build-automatizado.md)

← [Build Cloud](../m03-build-automatizado/f425-m03-a06-build-cloud.md) · [Encerramento](../m03-build-automatizado/f425-m03-a08-encerramento.md) →

## Transcrição

**[00:00]** Bom, e agora para fechar esse nosso módulo, a gente vai configurar o nosso Docker Build Cloud. Como que a gente vai fazer isso? A gente vai vir aqui no nosso step de configurar o Docker Build. Uma coisa que eu fiz foi trocar a ordem dos steps, porque a configuração do Docker Build estava antes do login no Docker Hub. Porém, como a gente vai precisar agora... utilizar na nuvem, na cloud normalmente da Docker, eu já preciso estar autenticado. Então eu troquei aqui, eu trouxe o login para o step anterior ao step de configuração do Docker Build. E aqui a gente vai usar alguns parâmetros. Os parâmetros que a gente vai usar vão ser, a gente vai informar qual driver que a gente vai utilizar dentro desse Docker Build.

**[00:52]** E aqui... A gente vai passar cloud, ou seja, a gente já está falando para ele onde a gente vai executar esse nosso build. E o endpoint é o local lá dentro do cloud que ele vai buscar. Então, aqui a gente vai utilizar, vai passar por parâmetro, né? Primeiro, o nome do nosso usuário lá, do nosso username, porque ele cria lá o ambiente onde ele vai estar. Aí a gente vai colocar uma barra e aqui ele vai criar o dashboard, ou seja, o espaço onde ele está criando lá dentro desse nosso usuário. Ele cria uma espécie de ambiente virtual lá para a gente. Então a gente precisa colocar o nome desse ambiente virtual. Então aqui a gente também vai colocar vars e o nome da nossa variável que a gente criou lá dentro do nosso GitHub Actions é esse aqui, Cloud Builder Name. Então, agora que a gente adicionou esses dois parâmetros aqui, a gente está configurando o nosso Docker Build, só que a gente está informando aqui que a gente quer utilizar o ambiente da nuvem.

**[01:55]** Ou seja, quando ele chegar nessa etapa de configuração do Docker Build, ele vai ver que o driver está setado para ser executado na cloud e vai buscar por esse endpoint, pelo username e pelo nosso espaço de trabalho que a gente criou lá dentro para poder... executar esse build local, esse build na cloud, na verdade. Então, vamos lá, fazer o commit, aí a gente faz o git commit, build cloud docker, e faz um git push, e um git pull, só para manter atualizado, e vamos ver lá na nossa, o nosso arquivo de pipelines, como ele está executando. Bom, aqui no nosso, nas nossas actions, ele começa, ele inicia o processo, né?

**[03:09]** Aqui ele fez o login, as etapas que a gente já conhece. Aqui ele faz a configuração do Docker BuildX. Aqui ele cria a instância lá para ser executada. Aqui ele está usando o driver como cloud e está usando o nosso espaço de trabalho lá na nossa conta Docker, no Docker Hub. Faz o build do builder e aqui embaixo... No nosso build é push da imagem. Ele não está mais executando o build. Aqui dentro da nossa. Não está executando o nosso build aqui. Na nossa máquina.

**[03:58]** Na nossa esteira. No nosso runner. Do GitHub Actions. Ele está executando lá na nossa conta. Do Docker Hub. Bom. Aqui está a nossa conta. Vamos atualizar aqui para ver. Como ele executou. E aqui. Na nossa imagem. Aqui na nossa conta do nosso Docker, está aqui como ele fez o build da nossa imagem. Então aqui tem as informações dele, foi 100% via CI/CD, tem algumas informações que ele adiciona.

**[04:46]** Tem o histórico de builds, a gente clicando nele a gente consegue ver o tempo que ele demorou para executar cada etapa, está vendo? Aqui a gente tem um overview da execução. Aqui tem o tempo que ele utilizou, o de informação que ele colocou no cache, a camada que ele conseguiu reutilizar, né? A porcentagem que foi reutilizada. E aqui tem um gráfico de utilização. Bom, e aqui ele tem as informações de onde ele fez o nosso builder, né? Onde ele executou o nosso build. E aqui tem o endpoint que ele tá usando. Ele fez lá na cloud, usou uma máquina Linux, AMD64, e tá fazendo...

**[05:37]** o nosso build lá na cloud do Docker né e aqui na cloud do Docker tá aqui as informações de como foi executado o nosso build, o tempo de execução do Dockerfile aqui a gente tem o source do Dockerfile como foi criada a nossa imagem, bom e aqui a gente tem o nosso ambiente, né? De como foi executado aqui dentro do Docker. O tempo que ele demorou, as dependências que ele tem dentro do arquivo. A gente tem também aqui o nosso source, nosso Dockerfile, o que foi que ele executou. A gente tem alguns logs de execução, que é a parte importante, mostrando que realmente ele enviou do nosso GitHub aqui para executar no nosso ambiente da cloud do Docker.

**[06:47]** É isso. Esses foram os detalhes de como a gente utiliza o Docker. Aqui um exemplo de como ele faz o build dentro do ambiente da cloud do Docker. E os benefícios que a gente tem aqui de utilizar o cache que a gente falou compartilhado. 100% do build foi feito via esteira CI. O total de builds completos. Então é bem detalhado aqui as informações que a gente tem dos nossos builds. Bom, e essa foi a demo sobre o nosso... Talker Build Cloud.

---

← [Build Cloud](../m03-build-automatizado/f425-m03-a06-build-cloud.md) · [Encerramento](../m03-build-automatizado/f425-m03-a08-encerramento.md) →
