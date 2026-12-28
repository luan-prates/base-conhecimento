---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "CI e CD"
aula: 3
titulo: "Criando o workflow de CI"
duracao: "10:30"
status: transcrita
conteudo_id: 10383
video_id: "bfd6fe28-df24-4f64-82c7-1cd3f2187992"
temas: []
---

# Criando o workflow de CI

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [CI e CD](f330-m31-ci-e-cd.md)

← [Primeiros passos com github actions](../m31-ci-e-cd/f330-m31-a02-primeiros-passos-com-github-actions.md) · [Criando um repositório do dockerhub e secrets no github actions](../m31-ci-e-cd/f330-m31-a04-criando-um-repositorio-do-dockerhub-e-secrets-no.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje, eu vou ensinar pra vocês a como configurar o GitHub Exynos aqui no nosso projeto. Chega do fundamento e vamos partir pra prática. Então, a primeira coisa que a gente vai fazer é ir até o nosso repositório. Então, eu tô aqui no repositório público da FullCycle deste nosso projeto. Eu andei já fazendo uns testes aqui, ele não vai estar 100% limpo, mas tá tudo bem. Então, estamos aqui no nosso repositório. A gente vai vir aqui em Settings, tá vendo aqui, dentro das abas, o Code, o Request, a gente vai vir na aba Settings. E a gente vai vir aqui embaixo, na lateral, tem Actions aqui. Então, a gente vai vir até em Actions, Geral. Aqui, o nosso está desabilitado. Então, a gente vai vir aqui, a gente vai vir aqui em Allow All Actions and Reusable Workflows. Então, eu vou clicar em Save.

**[00:56]** Reparem que não tem nenhuma aba de Actions aqui, tá vendo? Quando eu clicar em Save, ele vai aparecer a nossa linha de Actions e o nosso GitHub Exynos está habilitado agora para este nosso repositório. Então, vamos vir até Actions e ele não vai ter nada. Então, ele está na página aqui, na landing page, ainda não tem informação nenhuma. Então, o que a gente vai fazer para aparecer alguma coisa aqui? Vamos para o código. Aqui é a nossa aplicação, a gente vai dar início na configuração do nosso GitHub Exynos. Então, a gente vai vir aqui na pasta raiz do projeto, New Director. Vamos criar uma nova pasta aqui chamada .github. Então, é .github. Depois disso, a gente vai criar um novo diretório chamado Workflows.

**[01:47]** E aí, nesse Workflows, a gente vai criar um arquivo chamado ci.yml, YAML. Perfeito. Então, já temos aqui o nosso primeiro arquivo de CI e a gente pode ter vários. A gente vai ter dois, por exemplo, esse de CI e um outro de CICD. Então, vamos começar a configurar aqui o de CI. A primeira coisa que a gente vai fazer é dar um nome para essa nossa impressão, o Workflows. O arquivo vai ser CI e a gente vai dar um nome mais bonito para ele. A gente vai chamar de CI Pipeline. Depois do nome, a gente vai configurar através de quais gatilhos esse arquivo de Workflows vai ser executado. A gente configura através do on, dois pontos.

**[02:34]** A gente poderia configurar aqui o push. Sempre que fizer um push, ele vai ser engatilhado. Mas, eu não quero só através do push. O push é uma das modalidades. Eu também quero habilitar o gatilho manual através da interface do GitHub Actions. Então, habilita o gatilho manual. Vamos até o final. E como é que habilita o gatilho manual? É só declarar aqui o workflow dispatch. Perfeito. Com isso, a gente já habilita o gatilho manual e habilita o gatilho de push a partir de qualquer branch.

**[03:24]** Próximo passo, voltando na indentação para raiz, o primeiro nível, a gente vai configurar agora os jobs. O primeiro job que a gente vai configurar vai se chamar Tests. Esse job, vamos até colocar aqui, Job para a execução dos testes. Esse job, ele vai ter um name. Então, vai ser TestsRunner. Ele precisa da configuração de onde ele executa. Então, vamos passar aqui o Ubuntu Latest. E agora, a gente vai configurar quais são os passos que esse nosso job vai ter.

**[04:11]** Então, passo, configuração de passos do nosso job. Então, quais os passos que a gente vai ter? O primeiro deles, deixa eu até colocar aqui o comentário, o primeiro deles, Checkout do código-fonte. Então, ele vai fazer o checkout do nosso código-fonte. Uses actions barra checkout e a versão que é arroba v3. Então, actions checkout arroba e a versão v3.

**[04:56]** Legal. Segundo passo, configurar a JDK na máquina. Segundo passo, então, name setupjdk arroba 17. Uses actions barra setupjava e arroba v3. Ou seja, a gente vai usar a actions setupjava na versão 3 e o if, e aí a linha novamente, java version. O if é uma forma da gente passar parâmetros para essa action.

**[05:45]** Então, a gente quer a versão 17 e a distribution, ou seja, a distribuição do java-adopt. Lembra que existem várias distribuições, essa aqui é da adopt-open-jdk. Vamos agora para o passo 3, executar os testes da aplicação. Então, name run application-tests e a gente vai executar o comandinho run direto, que é .gradle test.

**[06:32]** Perfeito. Temos o nosso primeiro arquivinho de configuração aqui do nosso CI. Então, git add, git commit-m, deixa eu pegar o nome aqui da aula, e git push origin é esse aqui, módulos-29-cicd. Beleza, vamos lá agora no nosso repositório para ver se mudou alguma coisa aqui, se ele já interpretou. Ele ainda não interpretou, porque o código ainda não está na master. Então, a gente vai abrir um pull-request, módulo-29-cicd-part1, porque ele vai ter vários.

**[07:29]** Para cada arquivo é uma parte. Então, configuração da pipeline de CI. Só de criar o pull-request ele já identificou aqui e já começou a executar. Se a gente ir aqui para o nosso actions, então vou até mudar o nome aqui, não vou nem colocar part1, vou deixar isso mesmo, configuração de CI-cd. Porque não vou precisar mergear, eu achei que precisava. Então, vamos aqui, actions. Está vendo aqui, lembra que não tinha absolutamente nada? Agora que a gente abriu o pull-request ele já identificou que tem um arquivo novo.

**[08:16]** Então, ele até disponibilizou aqui todos os workflows. No caso, a gente só configurou um workflow, que é o CI-pipeline. E aí, automaticamente, por ter dado o push, ele já identificou o nome do commit e colocou aqui para a gente e já começou a executar o nosso workflow. O nosso workflow tem apenas um job, que é o job de testes. Esse job está sendo executado e vamos ver o que está acontecendo. Clicando no nosso job que está sendo executado, ele aparece aqui todas as steps que a gente configurou. E até tem um pouco mais aqui de post, que são póstumas. Então, no caso, ele já fez o setup, fez o download de todo o repositório.

**[09:01]** Ele fez o setup ali, depois ele fez o checkout aqui do nosso repositório. Depois ele foi para a parte do setup JDK, então configurou a JDK. E agora ele está na parte de execução de testes, que inclusive já está no módulo de infrastructure. Já passou pelo build source, domain, application, agora está nos testes do infrastructure. Então, vamos aguardar que muito em breve ele deve terminar. Bom, já está executando, terminou de buildar, então está executando aqui todos os testes. Aquele monte de log. E beleza, os testes passaram com sucesso, nenhum teste quebrou. O post run actions também passou com sucesso. E é isso aí.

**[09:47]** Então, o nosso CI ficou com um checkzinho, passou com sucesso. Se a gente voltar lá para o nosso pull request, ele já tem até o check aqui de sucesso. E vamos entrar aqui para ver. All checks have passed, está vendo? Por quê? Porque o nosso CI passou com sucesso. Então é isso, espero que vocês tenham gostado. Na próxima aula eu vou mostrar para vocês como fazer o continuous integration e o continuous deployment. E inclusive vou mostrar também para vocês caso um teste falhe, o nosso CI quebrando aqui. Então, espero que vocês tenham gostado e vejo vocês na próxima aula.

---

← [Primeiros passos com github actions](../m31-ci-e-cd/f330-m31-a02-primeiros-passos-com-github-actions.md) · [Criando um repositório do dockerhub e secrets no github actions](../m31-ci-e-cd/f330-m31-a04-criando-um-repositorio-do-dockerhub-e-secrets-no.md) →
