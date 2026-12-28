---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Pipelines, GitOps e ArgoCD"
modulo: "Entendendo GitOps"
aula: 3
titulo: "Como Funciona?"
duracao: "10:36"
status: transcrita
conteudo_id: 18958
video_id: "84efad8b-067e-416a-a305-af3c1da068c0"
temas: []
---

# Como Funciona?

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Pipelines, GitOps e ArgoCD](../f425-pipelines-gitops-e-argocd.md) › [Entendendo GitOps](f425-m05-entendendo-gitops.md)

← [Benefícios](../m05-entendendo-gitops/f425-m05-a02-beneficios.md) · [Encerramento](../m05-entendendo-gitops/f425-m05-a04-encerramento.md) →

## Transcrição

**[00:00]** Bom, agora que a gente já viu os benefícios do GitOps, como ele funciona na prática, né? Aqui está mais um passo a passo de como que é essa parte da integração junto com a nossa pipeline. Bom, e como que isso funciona na prática, né? Bom, na prática, basicamente a gente vai no nosso... repositório Git, a gente quer alterar alguma coisa, alguma informação no nosso servidor, atualizar a nossa aplicação. A gente edita as informações que a gente quer, a gente abre um PR e faz o merge. A partir do momento que a gente faz o merge, tem um agente que detecta essa mudança. Bom, esse é um modelo que a gente comentou que ele sempre está olhando lá o nosso repositório.

**[00:50]** Então, ele viu que teve uma mudança, ele detecta essa mudança, aplica no nosso cluster e garante que tudo que está no nosso servidor, no nosso cluster, está igual ao nosso repositório. Bom, e nesse cenário, a gente garante que o nosso deploy vira uma mudança, toda a nossa alteração no nosso servidor, no nosso cluster. Vira uma mudança versionada, rastreada, então a gente sabe o que foi modificado, quando foi modificado e até por quem foi modificado. E aí a gente consegue garantir a consistência nos ambientes. O que garante o funcionamento do GitOps são os quatro princípios, que até está na documentação do OpenGitOps, que são os modelos. Um, declarativo, versionável e mutável.

**[01:47]** Puxado automaticamente e continuamente reconciliado. O que é esse sistema declarativo? E esse modelo declarativo do GitOps, o foco dele, o objetivo dele é garantir como a gente quer que as coisas estejam. Então, por exemplo, a gente quer definir lá quantas tasks, quantas réplicas a gente quer que execute, quantidade de memória, a quantidade de utilização de CPU antes de escalar, então a gente se preocupa em declarar o estado que a gente quer colocar no nosso servidor e não fazer a criação de scripts, onde ele precisa executar um script e cada script ir instalando a aplicação e subindo o servidor.

**[02:34]** Não, isso aqui é feito de uma forma diferente. E é esse modelo declarativo que permite que a gente coloque o estado final do nosso sistema. Então a gente consegue fazer um gerenciamento e armazenar essas informações dentro do Git de uma forma mais simples. Bom, isso é importante porque permite que a gente consiga ver o estado final do sistema apenas lendo o nosso código, sem precisar acessar vários scripts para entender como subir o nosso ambiente. Onde às vezes se a gente executa mais de uma vez ele quebra ou se executa na ordem errada ele também pode gerar algum problema. O segundo princípio é versionado e imutável. Bom, os benefícios de ser versionado é que a gente consegue ter uma rastreabilidade melhor, a gente garante que tudo que está sendo modificado dentro Do nosso repositório a gente tem um controle, a gente sabe... Quando foi alterada, a gente tem uma ordem cronológica também das alterações do nosso sistema.

**[03:38]** Isso é importante porque implicitamente isso também traz algumas soluções de problemas para a gente, como auditoria. E a gente também tem uma forma mais simples de voltar a alguma versão que estava funcionando de uma forma melhor. A gente resolve o problema de alterar o servidor de produção e não ter aquela alteração rastreada, aquela alteração mapeada, sabendo por onde passou e o problema que era para ter sido resolvido. O princípio 3 é que ele é puxado automaticamente, ou seja, toda a versão, toda a alteração que é feita no nosso repositório, puxada, atualizado automaticamente. Ou seja, toda alteração no nosso repositório, como ele é a única fonte da verdade, ele reflete, ele traz essa alteração para o nosso servidor, garantindo que tudo que está sendo desenvolvido, foi aprovado e está pronto para entrar no nosso ambiente de produção, vai ser aplicado.

**[04:39]** E o quarto pilar é aquilo que mantém a integridade do nosso ambiente. Ou seja, ele mantém o sistema idêntico de forma ativa e ininterrupta. Ou seja, caso tenha alguma configuração, alguma alteração diretamente no servidor, esse pilar de manter ele continuamente reconciliado tem a responsabilidade de acessar o que tem dentro do nosso repositório Git com o nosso ambiente produtivo. Esse é um ponto que a gente vai falar um pouquinho mais pra frente em detalhes. Bom, aqui tem um exemplo prático de como que é esse manifesto declarativo.

**[05:28]** E aqui, o nosso foco não é configurar passo a passo de como ele deve fazer, mas sim o que ele vai fazer e quais são as informações que a gente quer que tenha nesse nosso cluster. Então, a gente coloca o nome da nossa app, a gente coloca a quantidade de réplicas, que a gente quer que sejam executadas, a gente coloca a especificação do nosso container, o nome dele, a imagem que ele vai buscar. Então, todas essas informações aqui não estão explicando lá para o nosso servidor como ele vai fazer esse deploy, mas sim o que a gente quer que tenha lá dentro. E nos próximos modos a gente vai entrar bem a fundo nele, vai criar o nosso e vai fazer passo a passo, entrando no detalhe de cada, entrando no passo a passo de cada parâmetro que a gente pode enviar, bom e o pilar de reconciliação, quais são os benefícios que a gente tem, bom Um dos principais benefícios que a gente tem é a segurança, porque a credencial do cluster não fica mais na nossa pipeline.

**[06:36]** Antes, a gente tinha que fazer o login, saber qual era a senha dos ambientes que a gente ia aplicar os nossos deploys. Então com isso a gente garante que a nossa pipeline só precisa se preocupar em gerar o build, deixar o nosso pacote pronto e não precisa saber as configurações do nosso servidor. Outro ponto é a autocura. É quando alguma mudança manual é feita no nosso servidor, como tem esse agente, esse looping, que ele está continuamente olhando para o nosso repositório para saber se o estado atual do nosso cluster é igual à nossa origem, quando tem alguma modificação que é feita diretamente no cluster, no servidor, ele prontamente... acessa o repositório, verifica o que tem lá, se tiver diferente, ele aplica a versão do repositório, porque é a versão confiável.

**[07:37]** E aqui, um ponto, que é o Git permanece como a fonte da verdade. Ou seja, para todos os efeitos, o Git é sempre onde o nosso loop de reconciliação vai buscar as informações. E aí, eu já dei um spoiler, né? Como ele faz? Como esse loop de Reconciliação. Bom, então ele fica observando continuamente o que tem no Git e o que tem no nosso servidor para ver se o estado do nosso servidor é o mesmo daquilo que foi declarado no Git. Por isso que é importante... é por isso que é a vantagem na verdade a gente tem o nosso arquivo declarativo ele sempre vai olhar o estado ideal da nossa aplicação e se o estado ideal é ter três réplicas lá rodando não faz sentido ele tá executando com cinco então ele entende isso compara e aplica o resultado desejado ou seja se nós fizemos alguma operação na mão o look desfaz e se o kit foi atualizado um O loop de reconciliação aplica aquela atualização, garantindo assim a consistência dos nossos ambientes. Bom, e aqui está um exemplo prático.

**[08:54]** Se a gente vai lá no nosso servidor, escala a nossa aplicação, aumenta a quantidade de réplicas, com esse looping de reconciliação ativo, ele vai, analisa o que tem no Git, verifica que não é informação verdadeira, que não é o estado verdadeiro. que a gente tem, e faz o revert para aquilo que a gente tem na nossa aplicação. Isso é o que a gente vai ver mais a fundo no próximo módulo. E aqui, qual que é a conexão que a gente tem com os nossos módulos, né? Então, o GitOps, tá? Ele complementa a nossa esteira. Ou seja, aquilo que a gente fez nos módulos passados, onde a gente fez o build, onde a gente gerou a imagem, agora a gente entrou numa parte onde...

**[09:41]** e gerou a imagem agora a gente vem chegar na parte mais legal a gente vai fazer o deploy onde a gente vai colocar todas essas esses conceitos que a gente aprendeu na prática então que vai conectar aqui os nossos módulos né os primeiros a gente fez o build da imagem com os nossos depois não vai ser um monte de configuração que a Gente vai colocar lá para subir o nosso servidor então, A gente vai fazer o commit, Configurar a nossa esteira, configurar lá o nosso cluster, E aí a gente vai ver toda essa esteira automatizada rodando e aplicando as nossas alterações, As novas versões da nossa aplicação, Vendo tudo isso rodar em uma esteira só, de ponta a ponta. Bom, E quais as ferramentas a gente pode utilizar para aplicar tudo isso?

**[10:31]** O Argus CD é uma ferramenta declarativa de GitOps para Kubernetes.

---

← [Benefícios](../m05-entendendo-gitops/f425-m05-a02-beneficios.md) · [Encerramento](../m05-entendendo-gitops/f425-m05-a04-encerramento.md) →
