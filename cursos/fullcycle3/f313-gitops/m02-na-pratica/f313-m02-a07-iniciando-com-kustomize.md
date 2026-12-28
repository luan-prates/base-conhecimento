---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "GitOps"
modulo: "Na prática"
aula: 7
titulo: "Iniciando com Kustomize"
duracao: "11:28"
status: transcrita
conteudo_id: 9197
video_id: "8ac9b25c-c6a9-46d5-ab29-f6b72300c0db"
temas: []
---

# Iniciando com Kustomize

[Full Cycle 3.0](../../00-full-cycle-3.md) › [GitOps](../f313-gitops.md) › [Na prática](f313-m02-na-pratica.md)

← [Criando manifesto Kubernetes](../m02-na-pratica/f313-m02-a06-criando-manifesto-kubernetes.md) · [Criando fluxo de CD](../m02-na-pratica/f313-m02-a08-criando-fluxo-de-cd.md) →

## Transcrição

**[00:00]** Bom pessoal, o lance é o seguinte, quando nós, toda vez que a gente mudar a versão, toda vez que a gente mudar a versão da nossa imagem docker, nós vamos ter que conseguir reaplicar, o agente vai ter que conseguir reaplicar esse cara aqui, mas para ele reaplicar esse cara, ele vai ter que estar com a versão correta. Lembra que eu falei para você, que o nosso git, nesse nosso caso aqui, o que tiver aqui é o que conta, é o que vai estar no ar, e para eu fazer isso, o meu manifesto também tem que estar com a última versão toda bonitinha, se não, não vai dar certo.

**[00:56]** Agora, como que eu poderia chegar aqui e mudar a versão, então vamos imaginar que eu acabei de fazer um push, aí eu tenho aquele char, aí eu teria que colocar aquele cara aqui, como que eu faria isso? Então começa essas perguntas, e por conta dessas perguntas, nós temos uma resposta. Primeira coisa é o seguinte, nós temos duas possibilidades, uma possibilidade obviamente é trabalhar com o Helm, e daí toda vez a gente altera o pacote do Helm, ou a gente tem que mudar os deployments mesmo, mas como que a gente consegue fazer essa mudança mais automática do nosso deployment? E é por conta disso, que nesse curso que a gente está fazendo, a gente vai utilizar uma ferramenta também do Kubernetes, chamada de Customize, eu não sei se alguma vez você já ouviu falar, chama Customize Kubernetes, deixa eu entrar aqui pra gente, pra você conseguir ver esse camarada aqui, o Customize, ele nos ajuda a fazer o que?

**[02:06]** A você passar algumas coisinhas no arquivo dele, e quando ele aplicar, ele gera o resultado pra você, aplicado essa mudança nos seus arquivos do Kubernetes, nos seus manifestos. Como assim Wesley? É mais fácil eu mostrar pra você, do que necessariamente eu tentar ficar te explicando, vai ser mais fácil. Vamos aqui pra eu te mostrar, deixa eu só ver se eu estou com o Customize instalado aqui. Olha, o nosso cluster já está no ar, a única coisa que eu não posso esquecer, é de aplicar o contexto nele, beleza, deixa eu ver se eu tenho o Customize, Customize, brew install, estou com máquina nova galera, Customize, vamos ver se ele instala por aqui, mas o Customize você consegue, é uma tool, Customize é um standalone tool, pra gente conseguir customizar o nosso Kubernetes, legal, aí você tem que instalar esse cara aqui, pra você conseguir aqui, install tools, e aqui ele mostra o nosso Customize, install Customize, aqui ó, então essa ferramenta aqui como você instala.

**[03:43]** Como eu estou rodando com o Mac, você tem o gerenciador de pacotes que é o brew, mas se você quiser colocar acesso a customize.io, instala o Customize e ele vai trazer as opções aqui pra você conseguir rodar, legal? Então não tem muito segredo, tá? Então o que o bendito do Customize ele vai fazer, tá? O Customize basicamente, o que você vai ter é o seguinte, você vai ter os seus arquivos deploy e um arquivo do Customize, então eu vou colocar assim, vou criar um arquivo chamado de por exemplo customization.yaml e nesse arquivo aqui, o que eu vou falar, eu vou colocar assim ó, presta bem atenção, api.version.customize.config.k8s.io.v1.beta1, kind, customization, legal?

**[04:55]** E agora a parada fica interessante, tá? Por que que eu estou dizendo isso? Olha só que legal. Eu posso chegar aqui e colocar assim ó, resources e aqui eu vou colocar aqui, um resource eu vou colocar deployment.yaml e outro resource eu vou colocar service.yaml, tá? Não preciso dessas aspas aqui. O que que significa? Que quando ele for customizar alguma coisa, ele vai ler esses dois arquivos aqui pra gente que nós já temos. Agora olha só que interessante, vamos imaginar, eu vou falar o seguinte, o que que você quer customizar? Eu vou falar o seguinte, eu quero customizar o namespace, tá?

**[05:41]** Eu vou colocar assim ó, namespace é igual a Wesley NS, por exemplo, tá? E agora, olha só que interessantíssimo galera. Só fiz isso, concordam comigo? Não mudei mais nada aqui pra mim. Agora, quando eu aplicar um comando do Customize aqui pra gente, ele vai pegar tanto o deployment quanto o service e vai fazer o que? Adicionar um namespace Wesley NS pra gente. Essa que é a grande sacada que o Customize ele consegue fazer. Wesley, como que a gente consegue fazer isso?

**[06:29]** Como é que funciona? Eu vou fazer o seguinte, basta você conseguir fazer a aplicação aqui do Customize. Por exemplo, eu vou colocar em linha de comando aqui somente pra você, vou colocar assim ó, Customize, tá aqui, tá rolando. Eu vou colocar assim ó, Customize, legal, Edit, Set Namespace, ou posso fazer qualquer coisa desse tipo, ou mudar até mesmo a minha imagem, tá? E a minha imagem eu consigo mudar com as configurações do Customize aqui pra gente. Então essa que é a grande sacada, entendeu?

**[07:17]** Então ao invés de eu querer mudar um namespace, até poderia, eu quero mudar a minha imagem. E eu quero mudar a minha imagem com a versão nova dela. Então toda vez que a gente aplicar o Customize, ele vai mudar a imagem com a versão nova de acordo com o que a gente colocar aqui. Então como que nós vamos fazer? Como que funciona isso aqui na prática quando a gente for trabalhar com o Customize? Ao invés de eu trabalhar com o namespace aqui, eu vou colocar aqui Images, tá? E aqui eu vou colocar assim, qual é a imagem que você quer mudar? Aí eu vou colocar Name, o nome da minha imagem é GoServer, perfeito Wesley?

**[08:04]** E agora, qual é o novo name, o new name que você quer mudar? Eu vou colocar Wesley Williams barra git opsfc aqui pra mim. E qual a tag da imagem que você quer colocar? E aí eu vou colocar assim ó, qualquer coisa aqui somente pra você ver como é que isso aqui funciona. Então só de eu fazer isso aqui, ele vai pegar esse meu deployment e vai alterar a minha imagem de acordo com essa minha customização. É basicamente isso aqui, quando o Customize roda, ele faz exatamente isso galera, tá?

**[08:52]** Ele faz exatamente isso, quando a gente aplica o Customize, ele muda essa alteração aqui pra gente. Mas, o que que acontece? A nossa ideia então vai ser o seguinte, deixa eu tentar explicar bem essa parada aqui pra você pra ficar claro. Nós vamos ter aqui um arquivo com uma tag qualquer, tá? E a nossa ideia no nosso CD vai ser o que? Alterar essa tag pelo Shadow GitHub. E depois que nós alterarmos, nós vamos fazer o que? Dar um commit e mudar esse arquivo só, entendeu?

**[09:43]** Lembra que quando nós estávamos aqui, a nossa ideia é alterar o repositório Git e depois o agente vai perceber o que que o agente, como que o agente vai saber que mudou alguma coisa. O agente vai ficar olhando o nosso Customize e quando ele olhar o nosso Customize, ele vai verificar se a versão da imagem que tá aqui foi alterada. Então, toda vez, tá? Então presta bem atenção. Todas as vezes que nós fizemos uma alteração, nós vamos mudar o Shadow aqui e dar um commit. E aí, toda vez que nós darmos esse commit, o que que vai acontecer?

**[10:29]** Simplesmente, aquele agente vai perceber essa mudança e daí a gente vai querer sincronizar as versões. Por isso que o Customize aqui pra gente, ele é importante, porque vai ser a partir dele que ele consegue fazer essas mudanças na imagem, tá? Então essa que é a grande sacada aqui pra você. Wesley, não sei se eu entendi direito, tá? E o porquê que eu tô dizendo isso? Porque a primeira vez que eu fui tentar entender isso, não entrou tão rapidamente assim na minha cabeça. E eu espero que isso pode estar acontecendo com você. Então sabe aquela parada que ao invés de você tentar ficar explicando, se você fizer faz mais sentido?

**[11:20]** Então a gente vai implementar isso e daí vai fazer todo sentido aí pra você, beleza? Então vamos nessa nos próximos vídeos.

---

← [Criando manifesto Kubernetes](../m02-na-pratica/f313-m02-a06-criando-manifesto-kubernetes.md) · [Criando fluxo de CD](../m02-na-pratica/f313-m02-a08-criando-fluxo-de-cd.md) →
