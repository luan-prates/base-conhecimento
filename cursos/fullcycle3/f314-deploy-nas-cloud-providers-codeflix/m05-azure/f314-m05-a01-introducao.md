---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Deploy nas Cloud Providers - Codeflix"
modulo: "Azure"
aula: 1
titulo: "Introdução"
duracao: "03:22"
status: transcrita
conteudo_id: 14985
video_id: "d229cfe7-392f-4df1-b2c3-db202b457b1e"
temas: []
---

# Introdução

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Deploy nas Cloud Providers - Codeflix](../f314-deploy-nas-cloud-providers-codeflix.md) › [Azure](f314-m05-azure.md)

← [Criando o Workflow de CI/CD](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a28-criando-o-workflow-de-ci-cd.md) · [Regiões do Azure](../m05-azure/f314-m05-a02-regioes-do-azure.md) →

## Transcrição

**[00:00]** Olá pessoal, seja muito bem-vindo a mais uma sessão aqui do nosso curso. E bom, agora que nós já temos a nossa solução implantada lá na AWS, nós utilizamos o EKS para isso, nós iremos agora trabalhar no Azure. A ideia é que a gente tenha aqui o deploy na nossa solução, nos três principais cloud providers, AWS, Azure e GCP. Agora chegou a hora de nós falarmos de Azure, e assim como nós tivemos ali na parte de AWS, uma sessão para nós simplesmente revisarmos alguns serviços mais básicos, mais fundamentais da AWS, nós teremos a mesma coisa aqui para o Azure, tá? Porém eu já adianto que será algo bem objetivo, bem mão na massa ali e bem superficial também porque a ideia não é que a gente nos tornarmos experts nos serviços do Azure, tá?

**[00:46]** A ideia é mais para que você relembre esses principais serviços e mais direcionado também a quem nunca teve contato com o Azure, tá? A quem não conhece o Azure, a quem está tendo contato com esse Cloud Provider pela primeira vez. Nós iremos criar uma máquina virtual, então eu vou mostrar ali através do portal a criação de uma máquina virtual, explicando os principais conceitos, os principais parâmetros que nós passamos no momento de criação de uma máquina virtual. Depois nós iremos falar um pouquinho sobre a parte de autorização, sobre a parte de IAM, mais especificamente no que se refere a controle de acesso baseado em função, aquele famoso RBAC, novamente também superficial, mas teremos ali o exemplo da criação de um role assignment, veremos ali os conceitos de scope, de service principle e assim por diante.

**[01:36]** E nós falaremos também por fim da parte de redes virtuais, a parte virtual networks, onde nós iremos criar a nossa própria Virtual Network, iremos falar ali sobre subnets e depois falaremos também sobre Security Groups. Então, novamente, caso você já tenha tido contato com Azure, caso você já conheça esse serviço, já tenha essa base, realmente não vai agregar muito nessa primeira sessão. E aí você já pode pular diretamente para a próxima sessão que é mais direcionada mesmo aplicação dos manifestos cobranete que nós criamos aqui dentro do Eger tá bom bom mas para que você continue aqui com as aulas é necessário que você tem uma conta no Eger Então caso você não tenha, acesse aí, procure aí no Google Azure Sign Up, você será direcionado provavelmente a esse site e aqui você tem o Try Azure for Free.

**[02:31]** Então quando você cria uma conta pela primeira vez, você tem ali 12 meses, você tem uma subscription que é válida por 12 meses, onde você pode utilizar alguns serviços de forma gratuita. Então quando você clica em try as for free você vai ser direcionado para uma tela de login primeiramente onde você vai informar o seu e-mail a sua senha e você será direcionado a essa tela de sign up tá para mim não apareceu a tela de sign in porque eu já havia feito o sign in já estou logado aqui na minha conta. Então, aqui aparece para mim o formulário para eu preencher o meu profile e as informações necessárias para a criação da conta, beleza? Então, faça isso aí do seu lado, crie essa conta para ter acesso a vários serviços de forma gratuita por 12 meses e nós nos vemos na nossa próxima aula.

---

← [Criando o Workflow de CI/CD](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a28-criando-o-workflow-de-ci-cd.md) · [Regiões do Azure](../m05-azure/f314-m05-a02-regioes-do-azure.md) →
