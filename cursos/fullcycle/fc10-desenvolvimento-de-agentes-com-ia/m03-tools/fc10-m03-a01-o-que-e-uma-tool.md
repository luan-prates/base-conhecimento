---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Tools"
aula: 1
titulo: "O Que É Uma Tool"
duracao: "07:26"
status: transcrita
conteudo_id: 18098
video_id: "6a7f1e29-f95c-4a15-8cfb-c30f85c74d6e"
temas: []
---

# O Que É Uma Tool

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Tools](fc10-m03-tools.md)

← [Definição de Instruções e Modelos](../m02-criando-primeiro-agente-de-ia/fc10-m02-a06-definicao-de-instrucoes-e-modelos.md) · [Como Criar Uma Boa Tool](../m03-tools/fc10-m03-a02-como-criar-uma-boa-tool.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos falar sobre as tools, que é um conceito muito comum nesse advento da IA. Eu imagino até que você já tenha ouvido falar, e não somente pouco, mas muitas vezes essa palavra tool. Nós vamos aprender o que é essa tool nesta aula. Eu tenho um novo agente, que é um operador de conta. Estou passando o modelo Flashlight, mas uma versão mais atualizada do Gemini, que é o 3.1, que também tem... o uso gratuito, e no System Prompt, dizendo que ele é um atendente de conta interativo de uma Acme, que é uma empresa fictícia. Você é responsável por informar ao cliente sobre a assinatura dele, tirar dúvidas sobre as faturas, cancelar a assinatura do cliente se solicitado, e o usuário precisa fornecer as informações corretas, no caso que é o ID do cliente, para que...

**[00:55]** o agente possa fazer as operações. Então, seja direto e objetivo, um system prompt básico. Obviamente, se nós rodarmos esse agente, dizendo assim, list as faturas, ele vai pedir que eu informe o ID do cliente. Ele está falando justamente isso. Então, se eu informar qualquer coisa, ele não tem acesso a dados. Veja que ele até inventou. Eu posso até pedir para ele assim, você inventou? Os dados. Agora está falando que, como não tem acesso ao banco de dados real, então os dados são fictícios, né? Enfim, nós poderíamos até melhorar aquelas instruções aqui, mas isso aqui foi apenas um laboratório. Antes de entender as tools, nós precisamos entender que a LLM sozinha é um cérebro inútil.

**[01:55]** Por quê? Se eu preciso acessar banco de dados, fazer chamadas HTTP, ler arquivos, ela não consegue fazer isso e nem vai conseguir em nenhum momento. Se eu preciso realizar essas tarefas e mais outras, isso vai ser feito através das tools. E, obviamente, quem dá o comando de quais tools vão ser executadas vai ser a própria LLM. Então, por isso que o agente é importante, porque... Ele que vai obedecer aos comandos da LLM. Então, uma tool é essa extensibilidade da LLM, permitindo que ela consiga, de forma indireta, ter acesso aos dados, fazer chamadas HTTP. A gente vai entender isso agora.

**[02:56]** Então, se eu quero trabalhar com faturas, vou criar uma tool que, no final das contas, é apenas uma função. Eu quero listar faturas como? Todas ou por cliente? Quero por cliente. Vamos colocar cliente ID, que vai ser uma string, e aí nós vamos fazer uma busca. Por enquanto, vamos fazer apenas com uma lista do Python. Então, aqui eu tenho uma lista de faturas, uma pequena lista com ID, client ID, valor, data de emissão, data de vencimento e status. Então aqui eu posso fazer um retorno, e o Python é muito bom nesse caso de selecionar dados, porque nós conseguimos fazer isso numa linha só.

**[03:46]** Então veja que eu tenho aqui um for, que para cada fatura que for capturada, eu tenho um if que verifica se o client ID da fatura... é igual ao que está sendo passado. Então, ele acaba colocando isso nessa lista, esse padrão aqui do Python chamado de List Comprehension. Enquanto em outras linguagens eu teria que fazer isso... Deve fazer em uma linha só, mas acabaria se fazendo em várias linhas. Então, uma tool é apenas uma função que desempenha qualquer coisa. Então, aqui nós poderíamos ter acesso ao banco de dados, fazer chamada HTTP, ler arquivos.

**[04:35]** É uma função comum. Então vamos declarar tools no agente, passamos uma lista e eu passo apenas a assinatura da função, porque quem vai decidir executar vai ser o agente através da LLM. Então vamos rodar isso aqui novamente. Eu vou aproveitar e colocar duas instruções no... Vou colocar, na verdade, uma primeiro, que a gente vai colocando isso aos poucos. Para não ficar mostrando esses warnings toda hora, nós podemos colocar uma variável de ambiente, que é essa aqui de fazer uma supressão dos warnings.

**[05:27]** Ele vai mostrar... Na verdade, eu tenho que iniciar o terminal de novo, porque aqui ele vai colocar a variável de ambiente no novo terminal. Deixa ele ativar. Virtualenv, então agora fica bem melhor. Então eu quero listar as faturas. Aí aqui nós já temos a confirmação em que ele está chamando essa tool, porque o ADK chama a tool como function tool. Então aqui ele está mostrando um warning que ele teve que fazer o carregamento daquela função, ele não executou nada ainda. Mas aqui ele pediu o ID do cliente, então vamos colocar Na verdade, vamos colocar 001, porque nós não vamos ter nenhuma fatura associada. Então, olha só.

**[06:25]** Verifiquei, mas não encontrei faturas registradas para o seu ID. Então, com o ID válido, vou pegar esse cliente, 123, é o meu ID. Ele vai ter que mostrar as faturas. Pronto. Eu poderia pedir uma explicação para as faturas. E agora, com o contexto, ela vai conseguir me falar sobre. Uma já foi paga, outra está pendente, enfim. Um agente pode ter quantas tools forem necessárias. Aqui nós temos apenas uma. Nós vamos empilhando tools conforme for preciso.

**[07:12]** Então, a tool é fácil de entender. É porque você já tem um conhecimento básico de programação. É uma função que você vai criando para poder desempenhar qualquer coisa local, acessar qualquer coisa externa, enfim.

---

← [Definição de Instruções e Modelos](../m02-criando-primeiro-agente-de-ia/fc10-m02-a06-definicao-de-instrucoes-e-modelos.md) · [Como Criar Uma Boa Tool](../m03-tools/fc10-m03-a02-como-criar-uma-boa-tool.md) →
