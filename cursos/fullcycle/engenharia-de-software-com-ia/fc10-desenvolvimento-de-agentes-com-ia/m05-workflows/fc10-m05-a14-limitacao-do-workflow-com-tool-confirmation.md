---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Workflows"
aula: 14
titulo: "Limitação do Workflow com Tool Confirmation"
duracao: "05:16"
status: transcrita
conteudo_id: 18578
video_id: "898279e4-4cc6-4621-9cd3-629efb7adf49"
temas: []
---

# Limitação do Workflow com Tool Confirmation

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Workflows](fc10-m05-workflows.md)

← [Finalizando o workflow com RequestInput](../m05-workflows/fc10-m05-a13-finalizando-o-workflow-com-requestinput.md) · [Exemplo de aplicação WEB com os agentes](../m05-workflows/fc10-m05-a15-exemplo-de-aplicacao-web-com-os-agentes.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos falar sobre uma limitação do workflow em relação a esse request input que nós utilizamos na última aula para poder finalizar o workflow pedindo uma autorização para o usuário. Nós tivemos aqui essa etapa do await e found input note, ficou esperando que a gente mandasse o confirmed igual a true, depois tivemos aqui o resultado final, grava no banco de dados e tudo mais. Ele é idêntico ao toConfirmation em questão de parar o processo esperando que um humano faça a interação. E quando nós estamos trabalhando com esse workflow, você vai continuar utilizando esse request input substituindo o toConfirmation.

**[00:54]** Então, vamos pegar... O que eu quero dizer com isso? Vamos pegar o código que nós já havíamos criado. Nós tínhamos feito... que é um cancelar assinatura que precisa da autorização. Então tem que ter lá o tool confirmation confirmed, e aí sim, se ele tiver ok até a questão da senha, nós vamos autorizar. No momento que eu estou gravando esse vídeo, por isso que eu tomo bastante cuidado com isso, porque como esses frameworks, o SDK e outros, são muito novos, com certeza... Com o passar das releases, nós vamos ter mudanças, transformações, expansões, mas no momento, quando nós colocamos tool confirmation, vamos colocar assim a receitinha, workflow mais agent mais tool confirmation, não tem problema nenhum, nós usamos durante todo o capítulo, não funciona.

**[02:00]** Nessa comunicação do agent com... na verdade do workflow do agent com o LLM, quando você para e pede para o usuário interagir e manda de novo, é como se você não tivesse iniciado o processo do tool confirmation, então ele não consegue manter. Então eu acredito que isso aqui deva ser corrigido, mas a gente tem que entender no momento que mesmo que seja corrigido, nós conseguimos mudar a dinâmica de trabalho para adaptar com o request input. Então vamos imaginar que você tenha um agent que vai ter determinadas tools. Você vai ter que criar o seu agent de modo que pode ser uma tool que vai ser executada, que vai precisar mudar o estado de alguma coisa ou várias tools.

**[02:54]** Você vai transformar isso num function code. Na verdade também dá para poder fazer tool como nó, como nós já vimos falar lá atrás. Você vai ter que tirar esse comportamento de dentro do agent, fazer com que o agent retorne esses valores, você pode muito bem usar a saída estruturada, como nós usamos na maioria dos nossos agents, deu a saída estruturada, então você cria o request input, você pode passar aqui também o payload, como eu já havia falado com as informações, então você recebe aqui o node input e passa o payload, falando assim, ah, tem a informação tal, etc, etc, etc.

**[03:44]** Aí mostra lá para o usuário se ele autoriza ou não. Então você vai num próximo nó com o function code, pega esses valores, vê se confirmou, se não confirmou, e executa o seu código. Então, você tem o agente, tem a saída estruturada, aí nó request input, de processamento. A dinâmica é essa. Quando tiver alguma versão que corrija isso, não vai precisar fazer isso, mas esse é o ponto. Mesmo que tenha, você pode trabalhar dessa forma também.

**[04:35]** O que eu acho interessante de um ponto de vista de organização, porque você deixa também para as coisas serem mais determinísticas. Você aproveita, colhe os frutos do agente de IA, mas processa as coisas com mais certeza. Enfim, outras pessoas podem ter outras visões, mas já deixo essa informação aqui registrada. Em versões mais para frente da 2.2, que é a que nós usamos, ainda não foi corrigido, mas pode ser que seja corrigido a qualquer momento, então fica registrado para que você tome atenção.

---

← [Finalizando o workflow com RequestInput](../m05-workflows/fc10-m05-a13-finalizando-o-workflow-com-requestinput.md) · [Exemplo de aplicação WEB com os agentes](../m05-workflows/fc10-m05-a15-exemplo-de-aplicacao-web-com-os-agentes.md) →
