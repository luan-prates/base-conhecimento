---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Reaproveitamento de Workflows"
aula: 5
titulo: "Reaproveitamento em múltiplos repositórios"
duracao: "07:34"
status: transcrita
conteudo_id: 929
video_id: "b5dc98b4-c018-4cd2-a6da-9264b4cf133a"
temas: []
---

# Reaproveitamento em múltiplos repositórios

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Reaproveitamento de Workflows](dp07-m09-reaproveitamento-de-workflows.md)

← [Worflow_call com secrets](../m09-reaproveitamento-de-workflows/dp07-m09-a04-worflow-call-com-secrets.md) · [Como usar o repository_dispatch](../m09-reaproveitamento-de-workflows/dp07-m09-a06-como-usar-o-repository-dispatch.md) →

## Transcrição

**[00:00]** Show de bola. Então agora você aprendeu como reaproveitar os seus workflows, inserindo input para gerar parâmetros de reaproveitamento, colocando secret da maneira correta para conseguir trabalhar com dados sensíveis. Mas agora, para encerrar, eu quero te mostrar um último recurso aqui que vai maximizar o reaproveitamento dos seus workflows. Porque o que acontece? utilizar o reaproveitamento dos seus workflows. O que acontece? Até agora, aqui o que a gente fez foi criar aqui um arquivo YAML com a declaração do nosso workflow separado, mas tudo no mesmo repositório. Tudo aqui está no mesmo repositório. E aí o que acontece? Eu na verdade estou chamando um workflow que já está ali fazendo parte do meu repositório.

**[00:46]** Agora, eu quero te mostrar como utilizar o workflow de outros repositórios. Porque aí, dessa forma, o que você pode fazer? Você pode criar um repositório com diversos workflows que você vai reaproveitar. E aí, você chama ele remotamente a partir do outro workflow. Beleza? Então, vamos fazer isso. Eu vou agora vir aqui, vou criar um outro repositório, para não utilizar esse mesmo repositório aqui. Então, deixa eu abrir aqui uma nova aba. E eu estou utilizando aqui, repo reaproveitável. E aí eu vou fazer então aqui o seguinte eu vou criar um outro repositório que eu vou chamar de repo deploy deixa eu ver se está disponível tá disponível então vou botar aqui repo deploy ele vai ser público mas vou deixar ele aqui como público vou adicionar aqui um readADME e vou criar esse repositório vai criar já aqui para mim com o README e eu vou fazer o seguinte agora esse cara aqui o CD que vai ser o meu deploy não eu sei que o meu deploy fake ele vai para o outro repositório por repo deploy e a gente vai ver como chamar esse cara e ver como é que funciona então eu vou adicionar aqui a minha action configurar aqui é eu mesmo vou botar aqui o nome dele de deploy para ficar aqui mais claro que vai ser o meu workflow de deploy e eu vou simplesmente pegar aqui esse conteúdo e vou colar aqui no meu código aqui do repositório então deixa

**[02:28]** eu só diminuir aqui um pouquinho para ficar melhor de enxergar aqui ó beleza e aí você deve tá pensando pô Fabrício mas você vai deixar aqui o ambiente de entrega e tal é esse Secret é do outro repositório pode deixar assim pode como eu disse você passar lá o secret como em relicina como herança ele vai pegar aqui tranquilamente não precisa estar no mesmo repositório não tem problema nenhum inclusive eu vou deixar desse jeito para você ver e aqui eu poderia colocar input secret parametrizado da mesma forma aqui no caso só quero copiar e colar para mostrar para você que não vai fazer diferença então vou salvar ele não vai disparar aqui o meu workflow porque porque esse cara na verdade ele é chamado por outros workflows e aqui no outro projeto eu vou fazer o seguinte vou deletar esse cd para gente ver que não precisa e agora eu eu vou mudar aqui também a chamada aqui do workflow.

**[03:28]** Vou tirar esse repo reaproveitável, vou botar o repo deploy, eu tenho que botar o nome do repositório, eu tenho que sempre colocar aqui o nome do usuário ou da organização, o nome do repositório e aqui depois eu vou colocar o diretório para o caminho lá do arquivo embo que no caso aqui eu tô com deixa eu pegar aqui no código eu tô aqui com workflows e aqui o deploy.yml deixa eu até copiar aqui para ficar melhor botar ele aqui deploy.yml dessa forma aqui eu fecho e agora fecho aqui e ele vai detectar aqui a alteração aqui no meu na minha chamada que eu mudei aqui o repositório e esse cara tem que funcionar mesmo estando em outro repositório Fabrício é simples assim é simples assim chamada workflow remoto vai ver que é tão simples quanto isso agora vem aqui faço um commit e aí vamos ver o que vai acontecer vou executar ele manualmente aqui e agora eu vou ver aqui e vou fazer o run workflow se eu atualizar aqui ó ele começa a disparar e aqui ó ele vai disparar normalmente quem está fazendo o CI vai fazer toda aquela etapa de CI e aqui ele vai decidir chamando o deploy kubernetes e aí ele tem que passar o parâmetro lá

**[05:12]** pro meu pro meu cão aqui ele vai exibir o output exibiu aqui o valor é o melhor ele mostrou que utilizou um valor né e aqui eu tenho o call também aqui ele está passando e se eu vir aqui no webhook site deixa eu atualizar ele aqui vamos lá está aqui, ambiente desenvolvimento exatamente a hora que eu executei 3 e 8 deixa eu limpar ele aqui e a gente executa de novo para ficar melhor, aqui vim more, vou deletar todos os requests, eu vou alterar aqui o valor, eu botei desenvolvimento, agora eu vou botar a produção, vamos imaginar que eu tô fazendo deploy ali para a produção então altera aqui produção do update ele vai pedir aqui a minha senha beleza authentiquei ok atualizou agora eu vou executar de novo na munheca vamos lá lá se a esse de fake executo o workflow e aí vem aqui em action lá se a esse de fake ele vai executar aqui se ai e vai fazer aí todo o passo a passo e aí tudo certo vai vir aqui beleza ambiente se eu vir aqui agora já foi inclusive aqui ó ambiente produção então dessa forma eu consigo

**[06:56]** como eu disse para você criar vários workflows colocar em um repositório compartilhado e utilizar eles aqui em diversos outros workflows. Então, dessa forma, você vai se diferenciar porque você vai ser capaz de criar workflows totalmente reaproveitáveis, facilitando muito mais a distribuição das suas automações e também o reaproveitamento e a manutenção. Então, agora vamos entender como trabalhar com o repository de espécie, que é uma outra forma de utilizar para reaproveitamento os nossos workflows.

---

← [Worflow_call com secrets](../m09-reaproveitamento-de-workflows/dp07-m09-a04-worflow-call-com-secrets.md) · [Como usar o repository_dispatch](../m09-reaproveitamento-de-workflows/dp07-m09-a06-como-usar-o-repository-dispatch.md) →
