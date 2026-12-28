---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Pipelines, GitOps e ArgoCD"
modulo: "Entendendo GitOps"
aula: 1
titulo: "Introdução"
duracao: "08:29"
status: transcrita
conteudo_id: 18956
video_id: "d304ac3a-4d49-40b2-a81d-36e3bfc2b895"
temas: []
---

# Introdução

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Pipelines, GitOps e ArgoCD](../f425-pipelines-gitops-e-argocd.md) › [Entendendo GitOps](f425-m05-entendendo-gitops.md)

← [Segurança](../m04-recursos-avancados-github-actions/f425-m04-a05-seguranca.md) · [Benefícios](../m05-entendendo-gitops/f425-m05-a02-beneficios.md) →

## Transcrição

**[00:00]** Bom, galera, agora a gente já passou por toda a primeira metade aqui do nosso curso, onde a gente falou bastante sobre a parte de integração contínua, a gente fez o build da nossa aplicação, a gente fez testes, a gente criou o nosso primeiro workflow e a gente também gerou a nossa imagem. A gente aprendeu alguns conceitos mais avançados para gerenciar o cache. para a segurança das nossas chaves, e algumas coisas para otimizar o nosso pipeline. E agora a gente chega na segunda parte do nosso curso, que é a parte do deploy. E agora vem a segunda metade do nosso curso, que é levar a nossa imagem para ela ser executada no nosso cluster, do nosso servidor, de uma forma confiável, garantindo que a gente sempre esteja lá fazendo o deploy.

**[00:55]** de uma forma segura, não manual. E para ajudar a gente nesse processo de deploy, a gente vai trabalhar através da filosofia dos conceitos de GitOps. E quais são os objetivos do nosso módulo? Bom, a gente vai entender primeiramente o que é o GitOps e o modelo declarativo dele, como que ele funciona, os princípios oficiais do OpenGitOps, o que ele se baseia para ser tão seguro. Quais são os princípios que mantêm essa ferramenta, que faz ela ser tão boa. Então, a gente também vai falar sobre esse modelo nosso de reconciliação contínua, né? Que é o processo de sempre manter a saúde lá da aplicação. E o modelo de pool, que é como ele vai buscar as nossas imagens para fazer o deploy no nosso servidor.

**[01:44]** E também a gente vai entender como tudo isso, né? Como esse fluxo do GitHub se conecta à nossa estrutura, né? À nossa pipeline que a gente já construiu. Bom, e onde a gente está? A gente começou fazendo o build e os testes, criando lá o nosso primeiro workflow. Depois a gente gerou a nossa imagem, ou seja, essa parte a gente já passou, já está verdinho aqui no nosso workflow. E agora a gente vai pegar essa imagem que a gente gerou e vai levar para o nosso cluster, ou seja, a gente vai fazer o nosso deploy. E aí que entra o nosso ator principal aqui, que é o GitOps. Vai gerar esse processo que é seguro, escalável e também que é fácil para auxiliar a gente no processo de rollback.

**[02:32]** Em caso de falhas, para a gente poder corrigir como ele se comporta em caso de erros. Bom, mas por que a gente precisa utilizar o GitOps? Qual que é o benefício que ele traz? Bom, para entender o benefício que ele traz, a gente tem que entender também as dores que ele resolve. Bom, a gente tinha, como a gente já conversou, um problema do deploy manual. Bom, quando a gente faz o deploy manual, ninguém sabe ao certo o que está rodando lá. Porque se a gente tem aqui todas as ferramentas configuradas aqui, a gente também... no momento lá que está fazendo uma implantação, se acontece qualquer erro com o nosso pacote, ou um problema no servidor, ou algo que foi um bug inesperado por uma carga muito alta, e a gente faz uma correção ali na nossa máquina bem rápida, com as ferramentas que a gente tem, A gente gera um novo pacote, gera uma nova imagem, A gente faz lá o nosso deploy manual, A gente começa a interferir no processo, e a gente começa a colocar pontos de falha, Onde a gente começa a depreciar o código que está dentro da nossa pipeline, Dentro do nosso Git.

**[03:45]** Então, o que acontece? Quando a gente gera um deploy assim, Que faz um deploy manual, A gente não sabe ao certo o que está rodando. Eu posso colocar uma versão da minha máquina, Ou às vezes algo bem pior. A gente pode colocar uma versão antiga. Então a gente perde essa rastreabilidade. E o que gera isso? Como eu falei, A mudança manual gera o que a gente chama de drift, Que é a diferença entre o que está no ambiente real E o que está aqui no ambiente do Git. Quando a gente opta por fazer um workaround, Uma solução de contorno na nossa máquina, Ajustando um problema e não passando esse problema para a pipeline, Gerando um pacote diferente para implantar. A gente gera esse drift, Que a gente acaba corrompendo a consistência e a governança do nosso ambiente.

**[04:38]** E aí a gente começa a perder o histórico, A gente não sabe quando mudou isso, nem como foi, E nem quem foi, e nem o que foi corrigido. Então esses são os problemas que a gente começa a trazer quando A gente começa a tirar a automação dessa parte de deploy. E outra coisa que acontece também, A gente começa a ter muito rollback, Muita complexidade em caso de rollback. Por que acontece isso? Porque se a gente corrigiu algo que não foi lá rastreado, Que a gente gerou um pacote por mais bem intencionado que a gente possa ser, Se a gente gerou lá um pacote com alguma Correção e aquilo não está no nosso repositório, Aquilo ali pode gerar um problema pior no futuro. Porque se aquilo ali não está mapeado, Quando uma nova versão vir, ele pode...

**[05:27]** Uma nova versão for aplicada no nosso servidor, ele vai trazer um problema antigo. Então, isso aumenta as nossas complexidades. E, mais uma vez, Aqui, como a gente já falou, Também gera inconsistência entre ambientes. Porque o código de produção, O código que está em produção, Fica totalmente diferente daquilo que a gente tem nos demais ambientes. Ou seja, quando a gente pega esse... Esse artefato corrompido, bom, A gente pode colocar um código muito antigo ou uma aplicação Que já não está atendendo produção da forma que ela deveria atender. Bom, E nesse cenário, o que é o GitOps? O que ele vem resolver de problema para a gente?

**[06:15]** Bom, essa é uma abordagem onde ele utiliza... A fonte do Git como uma fonte única de verdade. Ou seja, Sempre que ele vai fazer um deploy novo no cluster lá no nosso servidor, Ele vai recuperar dentro do Git a versão do software que ele precisa implantar. E além disso, o arquivo, A forma que é construído o nosso arquivo, É uma infraestrutura declarativa e contém a versão da aplicação. O que quer dizer que ele é uma... infraestrutura declarativa. Bom, Ele vai ter informações lá de quantas máquinas ele quer que sejam executadas, Onde é o servidor, onde é o cluster, Todas essas informações vão estar explícitas no nosso Arquivo que a gente chama de manifesto. Bom, E todas as mudanças do ambiente saem do Git. Bom, Lembre-se que nos módulos, no módulo de container, De gerar a nossa imagem. A gente falou que a gente gerava lá uma imagem.

**[07:17]** E deixava ela lá no nosso Docker. No nosso Docker Hub acessível. Então ele vai lá. Puxa a nossa imagem. E aplica aqui no servidor. No nosso cluster. Essa imagem está totalmente rastreável. Está versionada. Está auditada. Ou seja, a gente sabe quem alterou, quando alterou. As correções que a gente aplicou ali dentro. E caso haja Algum problema no ambiente no momento do deploy ou posteriormente, a gente garante a Consistência do nosso ambiente, consegue fazer um Rollback ou reverter mais rapidamente. Esse é O GitOps. Ele é responsável por gerenciar todo esse processo do nosso deploy, então Ele, através dos princípios que ele contém, que a gente vai falar um pouquinho Mais para frente, cada um deles no detalhe. Através desses princípios, Ele garante a nossa governança do nosso deploy, Ele garante a segurança, ele garante a velocidade, E ele garante também que, em caso de falha, A gente possa ter um rollback consistente de uma versão totalmente conhecida.

**[08:24]** E, principalmente, a gente tem a rastreabilidade daquilo que a gente está implantando.

---

← [Segurança](../m04-recursos-avancados-github-actions/f425-m04-a05-seguranca.md) · [Benefícios](../m05-entendendo-gitops/f425-m05-a02-beneficios.md) →
