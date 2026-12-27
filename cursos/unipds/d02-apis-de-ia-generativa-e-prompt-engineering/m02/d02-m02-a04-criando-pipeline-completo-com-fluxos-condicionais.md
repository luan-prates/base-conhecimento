---
tipo: aula
curso: "Engenharia de Software em IA Aplicada"
disciplina: "APIs de IA Generativa e Prompt Engineering"
modulo: "Módulo 02"
aula: 4
titulo: "CRIANDO PIPELINE COMPLETO COM FLUXOS CONDICIONAIS E TESTES AUTOMATIZADOS"
formato: video
duracao: "05:40"
status: transcrita
video_id: "69a045e8aaeee7497abc3aec"
temas: []
---

# CRIANDO PIPELINE COMPLETO COM FLUXOS CONDICIONAIS E TESTES AUTOMATIZADOS

[Engenharia de Software em IA Aplicada](../../00-curso.md) › [APIs de IA Generativa e Prompt Engineering](../d02-apis-de-ia-generativa-e-prompt-engineering.md) › [Módulo 02](d02-m02.md)

← [CRIANDO ESTRUTURA INICIAL DE NODES E EDGES NO LANGCHAIN](../m02/d02-m02-a03-criando-estrutura-inicial-de-nodes-e-edges-no.md) · [DEFININDO NODE DE FALLBACK, IMPLEMENTANDO CASOS DE TESTE RESTANTES](../m02/d02-m02-a05-definindo-node-de-fallback-implementando-casos-de.md) →

## Transcrição

**[00:08]** Então agora eu vou criar bem mais rápido agora né que a gente já entendeu como que é a estratégia então vou criar o case node TS vou criar também o lower case node TS e eu vou copiar esse cara aqui ó basicamente então o lower case a gente coloca aí só altera o nome então vai ser lower case node e agora a gente já pode passar assim ó ponto to Lower case então remove essa mensagem as mensagens a gente não precisa alterar aqui vai ser o nosso output que vai ser o nosso responsetect então é 1 etapa de processamento que a gente está modificando output e repassando pra frente. Só isso só isso mano copia aí também vamos jogar pro uper case porque a única coisa que muda pra ele é que to uper case beleza então aqui a gente muda uper case agora sim então a gente está criando 1 sequência de nós que a gente pode identificar aí e saber qual executar Então beleza vamos entender lá o que que a gente quer fazer agora a gente já pode definir os nós de processamento então pronto a DD node vai ser quem vai ser o up Case up Case node aí o outro é o lower case e vai ser o lower case node beleza e aí o que que a gente vai fazer bom aqui tá o processamento certo então aqui ali em cima é só definição e agora a gente vem com o processamento então para fazer o processamento agora a gente vem e tem que adicionar 1 1 item condicional para a gente saber para onde que a gente vai chamar então o que que eu vou fazer primeiro eu vou dar 1 ponto add condicional

**[01:48]** Edge que ele vai vir depois do nosso Identify intent aqui então ele vai identificar qual que é ele com o resultado dele a gente precisa redirecionar esse comando Então esse cara pode ser 1 função basicamente que vai receber 1 stage que a gente pode colocar 1 função depois mas vou deixar assim opa graph stage e a gente faz algo bem bobinho de novo né então faz 1 switch case aí se o stage.comand for quem se for o case upper case então return upper case se for laure case return laure case e coloca 1 default então se não for nada eu vou colocar como fallback ah tem que colocar o nosso pontinho de de 2 pontos aqui senão ele dá aí o sintaxe. É isso ou não? Aqui beleza então dependendo do comando que foi retornado pelo Identifyentent a gente vai executar alguma coisa vai chamar 1 nó diferente beleza? Então como que a gente faz isso? A gente já passou esse essa função pra ele poder verificar o que que a gente pode fazer a gente só simplesmente pode falar que se veio como uper case ele vai pro nó uper case se veio lowry case ele vai pro nó lowry case e o fallback eu ainda não criei então vou deixar ele por enquanto aí mas é fallback ainda não existe a gente vai dar eu então tá vamos ver o que que vai rolar agora então depois que a gente identificou a intenção a gente sabe qual que é o tipo de comando que foi escolhido agora a gente tem que identificar pra onde que ele vai né então agora a gente adiciona

**[03:30]** o quê? Agora a gente adiciona aqui o que que acontece se chegar no upper case então se chegou no upper case ele vai processar o dado e vai mandar pro Chat response e os outros mesma coisa mano se for é na verdade vou salvar vamos ver se nosso teste já começa a passar né? Então ele falou que tem 1 erro de import vamos ver se faltou algum TS vamos ver aqui é aqui oh o graph faltou ponto TS deixa eu ver se nos outros faltou também é isso faltou também e no upper case 1 teste também olha esse aqui também então só adicionando os pontos t s aí para ele não dar erro de import aqui tem também esse problema aqui tem não index também não e server também não certinho então tá vamos lá pro graph agora o nosso teste passou cara então o que que já aconteceu ele mandou o nosso dado e ele passou pelo Identify Intential a intenção foi entendida como upcase a partir do texto e porque ele identificou como upcase ele manda sempre o chat response e o chat response manda pro end então se a gente for fazer pro larcase é a mesma ideia cara então vou colocar aqui, chat responsie então se a gente for lá no nosso teste agora copiar e colar ele e só fazer o a diferença né então agora vai ser lower case então eu vou fazer o seguinte eu vou selecionar isso aqui vou deixar tudo em upper então to upper case e aqui eu vou colocar como lower então agora a gente espera o contrário to lowr case beleza? Salvei e já passou aí no laware case também e agora se a gente quisesse 1 1 1

**[05:12]** comando que não existe né então sei lá, unkan non hader que que vai acontecer? Ele vai basicamente na verdade a mensagem que a gente espera nesse caso ele simplesmente falou cara não sei que que fazer nesse caso né preciso de 1 fallback né preciso de 1 de 1 dado aí pra poder redirecionar pra quando não entender o item também

---

← [CRIANDO ESTRUTURA INICIAL DE NODES E EDGES NO LANGCHAIN](../m02/d02-m02-a03-criando-estrutura-inicial-de-nodes-e-edges-no.md) · [DEFININDO NODE DE FALLBACK, IMPLEMENTANDO CASOS DE TESTE RESTANTES](../m02/d02-m02-a05-definindo-node-de-fallback-implementando-casos-de.md) →
