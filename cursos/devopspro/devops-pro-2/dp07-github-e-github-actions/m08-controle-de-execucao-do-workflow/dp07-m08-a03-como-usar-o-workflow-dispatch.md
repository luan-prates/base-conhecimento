---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Controle de Execução do Workflow"
aula: 3
titulo: "Como usar o workflow_dispatch"
duracao: "07:49"
status: transcrita
conteudo_id: 913
video_id: "e4cf54ba-6da6-457f-a231-6562207a7bbe"
temas: []
---

# Como usar o workflow_dispatch

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Controle de Execução do Workflow](dp07-m08-controle-de-execucao-do-workflow.md)

← [Triggers no Workflow](../m08-controle-de-execucao-do-workflow/dp07-m08-a02-triggers-no-workflow.md) · [Como usar o push](../m08-controle-de-execucao-do-workflow/dp07-m08-a04-como-usar-o-push.md) →

## Transcrição

**[00:00]** Bom, então vamos começar aqui pelo Workflow Dispatch. O Workflow Dispatch a gente já utilizou aqui algumas vezes nas nossas aulas. O Workflow Dispatch é utilizado para você executar manualmente os seus workflows. Então toda vez que você estiver querendo executar uma automação manualmente, seja para teste ou porque é uma automação que você realmente quer decidir manualmente como disparar você vai utilizar o workflow dispatch quando você tá desenvolvendo ali a sua automação tá testando desenvolvendo eu sempre recomendo que você coloque ele para você executar os testes depois caso você não vai remar ele manualmente, você pode remover sem problema nenhum, certo?

**[00:48]** Então aqui a gente já utilizou bastante, mas vamos revisar aqui o workflow dispatch. Então vou compartilhar aqui minha tela de novo e a gente vai criar um workflow aqui de exemplo, um workflow simples para ver novamente funcionando o workflow dispatch. um workflow simples para ver novamente funcionando o workflow dispatch. Então eu vou vir aqui em actions, setup workflow yourself e a gente vai fazer aqui a edição direto aqui na tela do GitHub actions, ou melhor do GitHub. Então vamos lá, vou botar aqui name, workflow evento evento beleza vou botar aqui o on e aí eu vou declarar o workflow dispatch certo dessa forma aqui tão simples quanto isso eu venho coloca aqui o workflow dispatch está declarado aqui o evento como eu disse ele só vai ser disparado caso eu execute manualmente então fiz um pull request fiz ali um envio de código para minha branch e qualquer outro tipo de evento não vai acontecer nada e só vai executar se eu executar manualmente então beleza vou colocar aqui vou definir aqui é os jobs no caso vou botar aqui só um um job vou chamar ele aqui de teste mesmo e aí eu vou colocar aqui o runs on utilizando aqui o Ubuntu latest, certo?

**[02:26]** E aqui eu vou definir os meus steps, certo? Dessa forma aqui. E aí, vou botar aqui um step action, opa, action de teste. E aí, eu vou, opa, faltou aqui dar um espaço aqui no name, certo? e aí eu vou executar aqui o comando echo disparou o evento beleza? tão simples quanto isso, dou aqui um commit salvo, e aí ok, se eu vir aqui em actions tá aqui, minha action criada e nada vai disparar ela só eu executando manualmente e aí eu venho aqui ó run workflow executo aqui o meu workflow e aí ele vai ser disparado evento workflow evento ele é disparado aqui vai ser alocado aqui o runner para executar esse job e aí beleza, veio aqui e executou.

**[03:30]** Essa é a primeira forma que a gente está vendo de disparar um evento, ou melhor, de disparar aqui o nosso workflow. Bom, além da criação aqui do Workflow Dispatch, da declaração do Workflow Dispatch, eu posso, como a gente já viu também, inserir inputs. Então eu posso vir aqui no meu arquivo YAML, colocar aí para editar e declarar aqui os inputs de dados, inserir aqui parâmetros para iniciar esse workflow. A gente já viu isso também, mas vamos rever aqui o conteúdo, é sempre bom revisar. Então, eu posso botar aqui, exemplo, input, declarar o type como um string, lembrando que eu tenho outros tipos de declaração posso botar como string posso botar como number, posso botar como boolean e posso colocar como choice certo? então vem aqui description bota aqui o meu description e eu declaro aqui que vai ser um teste de input certo?

**[04:46]** E aí depois aqui eu posso botar ele como required, dessa forma aqui. E aqui embaixo eu posso trabalhar a informação do input. E a gente vai ver também como trabalhar melhor esses parâmetros para tomadas de decisão, controle de fluxo, aqui nesse capítulo. Então, eu venho aqui e coloco aqui inputs.exemplo input, que é aqui o nome que eu dei para esse input. que é aqui o nome que eu dei para esse input. Dessa forma aqui, a gente consegue disparar a nossa automação passando aqui os inputs.

**[05:37]** Está dando um erro aqui, deixa eu ver. Bom, não estou identificando aqui o erro. Deixa eu ver aqui, bom, deixa eu tirar aqui beleza aí eu vou botar aqui, commit e eu vou botar aqui a minha action para disparar, só que agora vai ser diferente, vai botar teste de input, e aí eu coloco exemplo de entrada algo desse tipo, e executo aqui, ele vai disparar agora a automação certo? e aí vai disparar aqui beleza deixei terminar.

**[06:27]** Aqui foi. Action de teste. Exemplo de entrada está aqui. Ele imprimiu para mim exemplo de entrada. Então essa aqui é a primeira forma. É o workflow de SPAT onde a gente executa o nosso workflow na nossa automação de forma manual. Eu posso inserir input caso eu queira parametrizar algo para ter um reaproveitamento ou não. Posso simplesmente disparar e aí eu vou utilizar todos os parâmetros do próprio workflow ou dos contextos do GitHub. Mas essa aqui é a forma mais simples de você executar um workflow. Onde é que eu recomendo que você utilize o workflow dispatch? Novamente, quando você tiver ali uma automação que você queira realmente disparar manualmente, que você quer ter a decisão ali de executar, ou quando você estiver desenvolvendo a sua automação, sua pipeline, o seu workflow e quiser testar ali no desenvolvimento sem necessariamente ficar executando o evento que você espera executar sempre para estartar o workflow.

**[07:41]** No desenvolvimento é bem importante você habilitar o workflow de SPAT. Então agora vamos para o próximo evento.

---

← [Triggers no Workflow](../m08-controle-de-execucao-do-workflow/dp07-m08-a02-triggers-no-workflow.md) · [Como usar o push](../m08-controle-de-execucao-do-workflow/dp07-m08-a04-como-usar-o-push.md) →
