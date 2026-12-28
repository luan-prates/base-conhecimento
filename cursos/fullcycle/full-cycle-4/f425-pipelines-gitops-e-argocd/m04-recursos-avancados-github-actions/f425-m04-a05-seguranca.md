---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Pipelines, GitOps e ArgoCD"
modulo: "Recursos Avançados Github Actions"
aula: 5
titulo: "Segurança"
duracao: "11:51"
status: transcrita
conteudo_id: 18955
video_id: "ed28f399-9cf0-4b3c-abd5-3336d85496ef"
temas: []
---

# Segurança

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Pipelines, GitOps e ArgoCD](../f425-pipelines-gitops-e-argocd.md) › [Recursos Avançados Github Actions](f425-m04-recursos-avancados-github-actions.md)

← [Concorrência](../m04-recursos-avancados-github-actions/f425-m04-a04-concorrencia.md) · [Introdução](../m05-entendendo-gitops/f425-m05-a01-introducao.md) →

## Transcrição

**[00:01]** E agora a gente vai falar um pouco de conceitos de segurança. Bom, a gente está utilizando várias actions dentro da nossa pipeline, e uma boa prática de segurança que a gente tem é, ao utilizar essas actions, a gente não só usar a versão da nossa action, porque essas versões podem ser mudadas, movidas e até comprometidas. E ao invés de a gente usar action... checkout arroba v6 a gente começa a utilizar o hash de commit dessa action ou seja, lembra que todo o código que a gente faz aqui no nosso repositório git ele gera um ID lá único daquele commit onde ele é rastreável e a gente consegue através desse ID único encontrar quais foram as informações que foram alteradas dentro do nosso código, assim também é dentro das nossas actions. Então, essas actions também possuem esse commit imutável.

**[01:09]** E por que isso é importante para a gente? Bom, e por que isso é importante para a gente aprender e entender no contexto do nosso curso? A gente pode usar essas actions, muitas actions são sim homologadas, são do Git e são seguras. Porém, tem algumas actions que são de terceiros, que podem sofrer ataques, como foi um caso real que aconteceu em 2025, onde a TJ Actions barra Changed Files expôs segredos de 23 mil repositórios. Ou seja, os repositórios que utilizavam essa action versionavam pela tag. E quando essa tag sofreu um ataque, foi comprometida, ele acabou expondo informações sensíveis de milhares de repositórios que utilizavam essa tag.

**[02:03]** O que acontece? Se a gente estivesse utilizando, ao invés da tag, esse hash imutável, o próximo commit que gerou o código malicioso não entraria no repositório dessas pessoas que estavam utilizando esse ID. imutável, que é o hash commit. Então, como eles poderiam estar usando esse hash commit, eles não seriam afetados pelo novo código malicioso, impedindo que as informações, os segredos, informações sensíveis desses repositórios fossem expostas a hackers e pessoas mal intencionadas. Porém, um malefício de utilizar esse hash commit é que a gente perde as atualizações da nossa tag.

**[03:00]** Ou seja, se houve alguma atualização de segurança, melhoria de performance, qualquer uma dessas alterações que podem melhorar a utilização da action, a gente também perderia. Por isso, também existe o depend... Depende da bot. Ou seja, é um recurso que fica verificando se o hash foi atualizado e aí sim permite que a gente possa atualizar com segurança sabendo as informações que estão entrando lá dentro da nossa action. Permitindo assim que a gente corra menos riscos do nosso Código será exposto na internet de informações sensíveis e importantes.

**[03:51]** Que muitas vezes têm dos nossos servidores, possam ser expostas na internet. Esse é um ponto bem importante. E o próximo conceito é o que anda paralelo, é o par do conceito anterior, de versionar qual action a gente está utilizando dentro do nosso workflow. E esse é o de permissão mínima. Ou seja, e se mesmo assim, com todas as práticas de segurança que a gente tem, o nosso job for comprometido. Bom, toda GitHub Actions, toda execução, toda nossa pipeline, ela precisa receber um token para ter permissão de execução dentro da pipeline. Ou seja, é uma variável chamada GitHub Underline Token. E essa variável traz informações de quais...

**[04:50]** de quais capacidades a nossa pipeline tem para poder executar dentro do nosso repositório. E a pergunta que fica é, quanto poder? Quanto de poder a gente quer dar para aquela etapa, para aquela execução daquela pipeline? Ou seja, se a gente tem uma dependência ou uma action que foi comprometida, quanto de poder ela vai acabar herdando? Quanto de autonomia ela vai acabar herdando através dessa GitHub Token para executar dentro do nosso repositório? E aqui vai um lembrete importante. Quanto mais permissões a gente tem dentro dessa variável, dentro desse token do GitHub, maior pode ser o estrago dentro do nosso ambiente.

**[05:40]** E um princípio que a gente usa sempre é o princípio do menor privilégio. Ou seja... a gente vai dar para cada job, para cada execução, as permissões que ele precisa para executar aquela pipeline do começo ao fim. Isso é a mesma lógica quando a gente tem um sistema onde várias pessoas têm alguns níveis de acesso. Se uma pessoa pode ler o relatório e ela ainda não tem a alçada para aprovar aquele relatório, não faz sentido conceder a permissão dela para aprovação. Por quê? Se aquela pessoa for comprometida, se aquele usuário do sistema for comprometido, ele tem muito acesso para vasculhar e acabar sabotando o nosso sistema em permissões que aquele usuário que não era um usuário perigoso ou malicioso pudesse causar dentro do nosso sistema.

**[06:40]** Mas porque a gente deu tanta permissão para ele, ele acaba, quando ele é comprometido, ele acaba afetando todo o sistema. Ou seja, a gente só precisa dar permissão para o job de acordo com o escopo de atuação dele. Ou se o nosso job, se o nosso contexto, se o nosso step, ele precisa apenas ler as informações, a gente não precisa dar informações de escrita para aquele job. Para a gente não correr o risco de trazer uma... vulnerabilidade desnecessária para dentro do nosso repositório ou para dentro do nosso workflow.

**[07:27]** E esses são alguns conceitos que a gente tem de segurança. E agora, recapitulando o nosso módulo, a gente começou vendo sobre segredos, então a gente viu como criar o mascaramento, que eles podem estar divididos por ambientes também, além de ambientes, por repositórios e também... a gente pode colocar em um nível mais alto, onde a gente pode criar uma organização dentro do nosso repositório GitHub, onde vários repositórios vão estar compartilhando os mesmos segredos. A gente também viu o cache, a importância do cache, a diferença que a gente pode fazer pelo built-in e o manual, onde a gente tem uma maior onde a gente tem um maior controle daquilo que é salvo, de como é salvo e como acessar esse cache, como renovar esse cache.

**[08:21]** A gente também viu um pouco de otimização através das matrizes e do concurrency, ou seja, quando a gente envia mais de um push, ele cancela o anterior e deixa só um, e também uma parte de segurança, para a gente garantir que as nossas actions, mesmo utilizando por terceiros confiáveis, a gente possa... garantir que a gente diminui a chance de vulnerabilidade dentro do nosso sistema. Então todos esses conceitos a gente consegue começar a trabalhar de uma forma um pouco mais escalada, um pouco mais corporativa, onde a gente trata problemas do mundo real realmente, onde a gente precisa esconder os nossos segredos, senão a gente pode correr o risco de tomar alguns ataques.

**[09:11]** De vulnerabilidade na web, a gente também aplica conceito de cache, onde quando a gente está utilizando as nossas aplicações em produção, a gente precisa garantir que elas executem cada vez mais rápido, a gente precisa entregar as aplicações mais rápido, a gente também viu a parte de otimização, onde a gente precisa que às vezes paralelizar algumas execuções e também a parte principalmente de segurança. E hoje em dia, na internet como um todo, hackers estão sempre tentando invadir repositórios, acessar informações. Então a gente sempre tem que garantir que a gente tenha a nossa casa fechadinha, que a gente diminui a possibilidade de ter a nossa casa invadida por alguma vulnerabilidade que a gente está deixando escapar.

**[10:08]** Ou seja, a gente está abrindo às vezes a janela da nossa casa e não está sabendo, esses são os conceitos importantes que a gente precisa começar a entender, estudar e se aprofundar para poder garantir a segurança das nossas aplicações e também a entrega do nosso código, garantir que sempre aquilo que a gente está utilizando e que a gente está garantindo principalmente que não haja falhas de vazamento das nossas informações, permitindo assim que hackers, pessoas com intenções maliciosas, possam afetar a nossa aplicação. E aqui a gente fecha a parte nossa de Continuous Integration, onde a gente viu toda a nossa parte, desde como criar o nosso primeiro arquivo de workflow, o nosso primeiro arquivo para executar dentro do nosso GitHub Actions.

**[11:11]** Até essa parte, a gente conseguir fazer o build gerar. A imagem dentro do Docker, Enviar para o Docker e também algumas práticas de segurança, Como otimizar o nosso código. E agora a gente vai para a segunda parte do nosso treinamento, A segunda parte do nosso curso, que é a gente fazer a entrega desse código, Entender os conceitos de GitOps, entender os pilares. Que vão possibilitar que a gente entregue agora software de qualidade em produção. Vamos lá? Te vejo no próximo capítulo.

---

← [Concorrência](../m04-recursos-avancados-github-actions/f425-m04-a04-concorrencia.md) · [Introdução](../m05-entendendo-gitops/f425-m05-a01-introducao.md) →
