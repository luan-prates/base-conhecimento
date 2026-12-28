---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Engenharia de Prompts"
modulo: "Clareza e Especificidade"
aula: 2
titulo: "Elementos de um Prompt"
duracao: "06:56"
status: transcrita
conteudo_id: 801
video_id: "3cfc7eb0-5d89-42b8-b581-9d5885492246"
temas: []
---

# Elementos de um Prompt

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Engenharia de Prompts](../as23-engenharia-de-prompts.md) › [Clareza e Especificidade](as23-m02-clareza-e-especificidade.md)

← [Criando prompts claros e específicos](../m02-clareza-e-especificidade/as23-m02-a01-criando-prompts-claros-e-especificos.md) · [Persona, Público e Exemplos](../m02-clareza-e-especificidade/as23-m02-a03-persona-publico-e-exemplos.md) →

Material: <https://drive.google.com/drive/folders/1X_Lhn_Cbojzc2J4zeHX6f4c_QyJZEzm9?usp=sharing>

## Transcrição

**[00:00]** Bem-vindos de volta! Muito bom que vocês retornaram, fico muito feliz. Nesta aula a gente vai falar dos principais elementos que constituem um bom prompt. Um prompt não necessariamente possui esses quatro elementos, mas em geral um bom prompt sim vai ter, vai possuir esses quatro elementos. Quais são esses quatro elementos? Primeiro, Contexto. Segundo, Instrução. O terceiro é Dados de Entrada. E o último é o Indicador de Saída. E agora a gente vai falar ponto a ponto, um a um, o que é cada um com exemplos. Primeiro, vou já mostrar aqui para vocês na apresentação. O Contexto. Como a gente falou, quando a gente começa a se comunicar com o modelo de linguagem, ele não tem contexto nenhum sobre quem nós somos.

**[00:49]** O que nós fazemos e a forma que nós pensamos. Ou seja, sempre é interessante a gente adicionar um contexto para que o modelo se situe. E isso vai, com certeza, aumentar muito a clareza do nosso prompt e gerar respostas mais estáveis, mais confiáveis, mais adequadas ao que a gente espera do modelo. Vou dar um exemplo aqui. A gente vai querer desenvolver um plano de investimento, então sou um assessor financeiro. Um prompt para uma assessoria financeira. Qual seria um contexto adequado para essa situação? Eu sou um assessor financeiro de pessoas jovens com até 30 anos de idade, com baixo poder aquisitivo. Ajudo elas a desenvolverem uma educação financeira e formo planos adequados para longo prazo. Para clientes que querem começar cedo a investir pensando em suas aposentadorias.

**[01:38]** Ficou bem claro, né? Deu para entender o que eu espero que esse prompt faça? Ou na verdade, eu espero que ele se comporte, que o modelo se comporte dessa forma, conforme o contexto. Acho que ficou bem claro para ele. Ele conseguiu entender que somos assessores financeiros, para pessoas com até 30 anos de idade. Vários elementos que são fundamentais e nenhum elemento aqui está à toa. Todos eles são importantes para ter uma resposta adequada. Então é isso que o contexto dá. Ele faz com que o modelo entenda, tenha uma visão geral de quem eu sou e a forma que eu me comunico, qual é o meu público, etc, etc. Primeiro, então, elemento principal importante, contexto. Segundo elemento, instrução. A instrução, de fato, é o que eu quero que o modelo faça.

**[02:27]** Desenvolva um plano de investimentos eficaz, definindo tipos de investimento, proporções entre investimentos e diversificação para o perfil de cliente abaixo. Então eu falei para o modelo, faça isso. Dado esse contexto todo, faça isso. E aqui, lembrando, a instrução deve ser específica. Então eu falei para ele, defina tipos de investimentos, proporções entre investimentos, diversificações. Se eu falar só para ele, desenvolva um plano de investimento, não necessariamente ele vai me trazer qual proporção eu tenho que colocar para cada investimento, qual as formas de diversificação, várias coisas que ele poderia deixar de fazer, por eu não ter sido específico. Então a instrução tem que ser específica e o contexto dá clareza. Faz sentido? Legal.

**[03:12]** Então, continuando. Dados de entrada. Aí sim é o que eu vou analisar. Eu falei, desenvolva um plano de investimentos, mas para quem? E aqui a gente está falando de um dado de entrada. Então, digamos assim, eu posso reutilizar diversas vezes o contexto e a instrução. Vou reutilizando, reutilizando, reutilizando. Mas agora o dado de entrada vai, em geral, sendo modificado conforme eu processe um novo dado, conforme eu processe uma nova entrada. Então agora eu vou utilizar aquele meu contexto e aquela minha instrução para processar uma entrada. No caso é um homem de 25 anos, com baixa proporção a risco, consegue aportar R$1.000 por mês em novos investimentos. Hoje ele possui R$50.000 investido em ações. Então é para este cliente que eu vou desenvolver um plano de investimentos.

**[03:57]** Faz sentido, né? Esse é um novo dado de entrada. Os dados de entrada são mutáveis e eles cada vez vão mudando. Agora, o resto do prompt, em geral, eu vou reutilizar. Porque eu vou querer... Em geral, eu não vou pensar muito sobre um prompt que eu vou utilizar uma vez só. Mas agora eu tenho vários prompts. Os prompts mais importantes, quando a gente vai utilizar, são aqueles que eu reutilizo e vou melhorando ele de forma que ele tenha respostas mais consistentes. E essa consistência vai se dar principalmente através do contexto e da instrução e vai processar os nossos dados de entrada. E o último elemento é o indicador de saída. Aqui é só algo dizendo para o modelo. A partir daqui, eu quero a sua resposta. Então, em geral, isso fica no final do nosso prompt. Que nem eu coloquei aqui neste caso, indicador de saída.

**[04:43]** Plano de investimento, dois pontos. Às vezes, eu posso dar um indicador de saída dizendo assim, resposta, dois pontos, e daí ele vai dar a resposta a partir dali. Ou, complete este texto, dois pontos, e daí ele vai completar o texto a partir daí. E assim por diante. Então, eu estou indicando ao modelo. Agora chegou a sua hora de processar o contexto e fazer a instrução que eu solicitei nos dados de entrada que eu lhe dei. A partir do indicador de saída. E agora vamos pegar este prompt que a gente chegou. Com instrução, contexto, dados de entrada e plano de investimento. Vamos dar ao modelo. Vou aumentar aqui o tamanho da saída. E dar um submit. E ele sim vai dar o meu plano de investimento.

**[05:28]** Podem ver aqui. Ele vai fazer todo um plano bem pensado e bem adequado à minha instrução e ao meu contexto. É isso nesta aula. Bem simples, bem básico. Mas se lembrem. Em geral, um bom prompt vai conter quatro elementos. Instrução, contexto, dados de entrada e um indicador de saída. Muito importante. E agora vocês vão ver cada vez mais. Esses conceitos vão se formando na sua mente conforme vocês forem aplicando e utilizando exemplos diferentes. Eles vão se solidificando, eu tenho certeza. E vocês agora vão ver algumas técnicas também de formar um contexto melhor. De fazer um indicador de saída melhor. A partir desta aula.

**[06:13]** Espero que vocês estejam gostando até aqui. Lembre-se. Tentem sempre utilizar o contexto, a instrução. Quando vocês vão escrever um prompt novo, coloquem consciência sobre isso. Pensem. Isso aqui faz parte da instrução. Isso aqui faz parte do contexto. Olha, o contexto deste prompt está muito pequeno. Ou não adicionei o contexto. Será que não seria melhor eu adicioná-lo? Isso vai dando algumas clarezas e um ganho de consciência. Quando vocês perceberem, vocês estão escrevendo naturalmente prompts melhores. Contexto, instrução, dados de entrada e indicador de saída. Quatro elementos básicos. E vamos lá para a nossa próxima aula. Muito obrigado até aqui, gente.

---

← [Criando prompts claros e específicos](../m02-clareza-e-especificidade/as23-m02-a01-criando-prompts-claros-e-especificos.md) · [Persona, Público e Exemplos](../m02-clareza-e-especificidade/as23-m02-a03-persona-publico-e-exemplos.md) →
