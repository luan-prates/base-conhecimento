---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Automação e CI/CD"
aula: 2
titulo: "Automação, Pipelines e DevOps"
duracao: "08:17"
status: transcrita
conteudo_id: 888
video_id: "154fae4d-e247-4061-848c-cdd205939b0d"
temas: []
---

# Automação, Pipelines e DevOps

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Automação e CI/CD](dp07-m03-automacao-e-ci-cd.md)

← [Introdução](../m03-automacao-e-ci-cd/dp07-m03-a01-introducao.md) · [Pipeline de CI](../m03-automacao-e-ci-cd/dp07-m03-a03-pipeline-de-ci.md) →

## Transcrição

**[00:00]** A primeira coisa que a gente tem que falar aqui é sobre automação no mundo DevOps e uma pipeline, o conceito de pipeline. Primeira coisa, eu tenho certeza que se você está assistindo aqui a essa aula, você sabe sobre a importância de automação no mundo de DevOps. DevOps automação é uma das palavras-chave no mundo DevOps porque já que a gente fala em entregar software com mais qualidade com mais eficiência segurança garantindo ali a qualidade das nossas entregas automação como toda certeza deve entrar para acabar com processos repetitivos, para garantir que todas as etapas de verificação de qualidade e segurança na entrega de um software, ela está sendo feita, você garante essa execução quando a gente cria a automação.

**[00:54]** E um ponto muito importante, e eu não estou falando só de DevOps, não, tá? Eu estou falando sobre produtividade no desenvolvimento de sistemas ou até no dia a dia, cara. Eu vou te falar que eu utilizo pipelines até na minha criação de conteúdos, até aqui nessas gravações de vídeo, de material que eu faço para vocês, tanto aqui para a plataforma, quanto também para as minhas redes sociais, para o YouTube, Instagram e por aí vai. Porque se você faz a mesma coisa várias vezes de forma manual, você está perdendo tempo, brother. E aqui a gente está falando sobre ganhar tempo, ganhar eficiência. É fazer a mesma coisa que a gente faz em menos tempo. E a melhor forma de fazer isso é o quê?

**[01:41]** Deixando alguém fazer para você aquela tarefa chata, repetitiva, que normalmente a gente perde muito tempo. Então, pipeline vem para ajudar a gente nisso, de ganhar mais produtividade também. Mas um ponto muito importante aqui, antes da gente ir para a prática, é por isso que esse capítulo aqui é mais teórico, explicando para você aqui os passo a passo, é importante o seguinte, quando a gente fala em automatizar um processo, quando a gente fala em trabalhar com DevOps, criar automações, criar fluxos de automações no nosso dia a dia, é importante também você sempre revisar os seus processos e as etapas que esse processo tem antes de automatizar. Por quê? Porque se ele é um processo falho, se ele é um processo meio bosta, que não resolve bem o problema ou está fazendo da pior forma, gerando diversos gargalos, você vai automatizar algo que não funciona da maneira correta, algo que é bosta, algo que não é eficiente que não atende as suas necessidades então antes de você começar a automatizar um processo é importante que você valide esse processo veja se ele realmente funciona e aí na e aí vem a primeira dica antes de você executar um processo de forma automática, eu recomendo que você faça ele de forma manual.

**[03:09]** Você vai lá, executa tudo manualmente, verifica se tudo isso realmente vai te atender, e aí você monta a pipeline, você automatiza o processo. É claro que conforme vai se ganhando experiência em ferramenta, até entendimento de processo, você já vai fazendo alihando experiência em ferramentas tem entendimento de processo você já vai fazendo ali de forma automática você já vai criando para ir lá você já vai criando fluxo automaticamente que você já domina aquele processo não seja domina aquele fluxo mas logo de cara primeiros passos faz manualmente primeiro valida ver se tudo funciona e aí você faz manualmente, certo? Bom, entendido isso, agora vamos para o conceito de pipeline, que é a ferramenta chave, é o conceito chave aqui para a gente trabalhar com automação no mundo DevOps.

**[03:56]** Vamos lá, o que é uma pipeline? Quando a gente pensa em pipeline, quando a gente pensa em construção de pipeline, quando a gente pensa em pipeline quando a gente pensa em construção de pipeline vamos voltar um pouquinho e entender o que que é uma pipeline né vamos começar a pensar o que seria o conceito de pipeline no mundo de tecnologia quando a gente pensa em pipeline logo de cara o que que vem para gente vem a ideia né de um encanamento né você montar uma tubulação deixa eu montar aqui deixa eu tentar desenhar que uma tubulação é meio que super malha na parada então cara o que quando a gente pensa numa pai pela ele vem justamente essa idéia de tubulação de encanamento e quando a gente olha se uma tubulação quando a gente olha o encanamento é o que acontece que a gente enxerga aqui bom a gente vê que o encanamento uma tubulação ela nada mais é do que o guia pra controlar e gerenciar o fluxo de elementos que estão ali dentro da pipeline, da nossa tubulação.

**[05:06]** E aí normalmente são líquidos, água, às vezes gás e por aí vai. Então o conceito de pipeline é justamente entrar aqui, iniciar aqui com a entrada de algum material, de algum produto e sair com ele aqui no final. Conduzir ele aqui nesse fluxo do encanamento e ele sair ali na outra ponta. Quando a gente fala aqui em pipeline no mundo de tecnologia, pipeline CICD e outros tipos de pipeline, a ideia é justamente a mesma, é iniciar aqui um fluxo onde eu vou inserir aqui alguns elementos e no final eu vou ter aqui o resultado. Então a pipeline, ela nada mais é do que o controle do fluxo de um processo.

**[05:55]** E eu posso ter aqui pipelines que vão gerenciar qualquer fluxo de processo. A gente vai falar sobre CICD, entrar mais a fundo aqui em se decidir mas eu posso também fazer algumas outras possibilidades aqui na hora de criar pipelines eu posso ter uma pipeline por exemplo que renove certificado para mim putz eu quero renovar o certificado ali https do meu serviço web da vida minha do meu domínio. Você pode criar uma pipeline para isso. Eu quero criar uma pipeline para criar meus recursos de cloud, executar a minha infraestrutura como código, utilizando Terraform ou outra ferramenta que você utilize no mercado.

**[06:43]** Você pode criar uma pipeline para isso também. Você pode executar rotinas de teste, criação de cards. Você pode até utilizar a pipeline para disparar uma rotina caso você precise. Eu gosto, por exemplo, além de criação de cards de tarefas que eu uso muito aqui na formação DevOps Pro com alguns processos que a gente trabalha, mas eu uso muito também o conceito aqui de pipeline para poder executar lem também a exclusão da estrutura de nuvem que eu utilizei em uma live ou em uma aula aqui com vocês.

**[07:32]** Eu crio o pipeline justamente para isso, para me ajudar com que eu não seja cobrado ali porque eu esqueci algum elemento de cloud rodando. Então, o pipeline é muito mais do que simplesmente CI e CD dá um universo de possibilidades pra gente trabalhar no dia a dia e eu quero fazer com que você entenda esse conceito não só o CI e CD mas que você pode fazer qualquer coisa com pipeline que é importantíssimo no mundo de devops certo mas aqui no GitHub Actions a gente vai implementar basicamente pipelines de CI e pipelines de CD. Então, vamos entender agora o que é uma pipeline de CI e o que é uma pipeline de CD.

---

← [Introdução](../m03-automacao-e-ci-cd/dp07-m03-a01-introducao.md) · [Pipeline de CI](../m03-automacao-e-ci-cd/dp07-m03-a03-pipeline-de-ci.md) →
