---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Criando Sistemas Agenticos com Langchain"
modulo: "Módulo 1"
aula: 4
titulo: "Adicionando memória na LLM"
duracao: "04:27"
status: transcrita
conteudo_id: 81613
video_id: "ad0d71f4-788f-429c-9a3c-55a20ad98b84"
temas: []
---

# Adicionando memória na LLM

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Criando Sistemas Agenticos com Langchain](../as16-criando-sistemas-agenticos-com-langchain.md) › [Módulo 1](as16-m01-modulo-1.md)

← [Primeiros passos trabalhando com LLMs](../m01-modulo-1/as16-m01-a03-primeiros-passos-trabalhando-com-llms.md) · [Como fazer a LLM usar ferramentas](../m01-modulo-1/as16-m01-a05-como-fazer-a-llm-usar-ferramentas.md) →

## Transcrição

**[00:00]** Então, o primeiro grande desafio que a gente vai tentar resolver é, cara, como é que a gente pode fazer agora para esse modelo lembrar da gente? Porque, putz, eu mandei uma mensagem aqui, eu esperava que lá a OpenAI guardasse para mim essa informação, gerenciasse tudo, mas isso não acontece. Eu quem tenho que fazer isso aqui a partir do código, isso é uma coisa positiva, porque eu tenho o poder de organizar as coisas e as informações da forma que melhore o meu objetivo específico. A OpenAI não sabe a priori como guardar a informação da forma como eu quero. É por isso que nós temos aqui o máximo de controle possível sobre o nosso projeto. Então, a primeira ideia que pode estar vindo na cabeça de vocês é o seguinte, cara, se esse modelo não lembra quem eu sou, porque ele só está vendo esta pergunta e completando a partir dessa pergunta, será que se eu, de repente, eu passasse uma lista e toda vez que ele me devolvesse alguma coisa, eu guardasse nessa lista aqui o histórico da conversa e mandasse para ele toda vez o histórico da conversa, será que ele conseguiria se lembrar? Sim, essa é a principal estratégia e isso que a gente faz para adicionar memória dos modelos, a gente precisa desenvolver essa memória na mão.

**[01:06]** Eu posso fazer isso de duas formas, eu posso vir aqui, sei lá, criar uma conversa hipotética aqui com ele, passando essa lista e trocando aqui o que a IA respondeu, o que o usuário respondeu e assim por diante, mas como não é o objetivo desses cursos, dessa trilha aqui em todo tocar em código e sim apenas, como eu comentei, desenvolver a intuição e entender os conceitos para guiar a IA para que ela implemente o código para mim, eu não quero mais codar, não quero mais ter que eu estar digitando coisa, a gente vai abrir essa janela de chat aqui, eu vou fechar esse Jupyter, quando a gente fecha o Jupyter a gente perde tudo que a gente rodou, eu vou abrir aqui o meu chat e eu vou dizer o seguinte, agora gostaria que você desenvolvesse uma lógica para guardar a conversa para mim em uma lista, salvando mensagens que o modelo enviou.

**[01:51]** Perfeito, passando isso para ele, ele vai modificar a lógica para mim aqui, vamos ver essa implementação dele, vamos ver se a gente consegue compreender. Então, o que ele fez? Ele deletou um pouco do que já havia sido feito antes e reescreveu tudo, é uma implementação muito simples, podem aceitar aqui sem problema nenhum. E olha o que o meu fez, leu minha chave, criou a conexão, instanciou aqui a classe com a OpenAI e ele criou uma lista, como eu comentei para ele, e aqui ele criou um while true, que ele vai ficar num loop aonde eu posso mandar mensagens, se eu falar sair, especificamente sair ou digitar sair, ele quebra esse loop e o programa vai embora, do contrário, ele fica guardando na minha lista de mensagens históricas o que eu falei, ele salva aqui um dicionário com a pergunta, manda para a OpenAI, pega a resposta da OpenAI, salva na lista, printa na tela o que o modelo falou e ele vai adicionando essa conversa na lista, aqui ele adiciona o que eu falei, aqui ele adiciona o que a AI falou.

**[02:55]** Essa é a lógica básica de memória para modelos de linguagem dentro de agentes, nós temos que gerenciar essa lista, eu sei que pode parecer um pouco demais para quem está chegando agora nisso, que putz cara, se eu tenho que gerenciar a memória, imagina o resto, mas fiquem tranquilos que vocês vão ver que esse processo aqui vai ser muito mais simples do que parece nas próximas aulas. Vamos testar esse software aqui, então o que eu vou fazer, eu vou selecionar tudo isso aqui, vou ocultar minha conversa aqui, porque eu não tenho muito espaço nessa tela, rodei isso, e nesse caso aqui eu vou precisar rodar o nosso while loop inteiro, ou a gente poderia simplesmente dar um uv run app.py e a gente teria experiência no terminal. Ao rodar, a experiência do Jupyter, ele tem esse input aqui, input é uma palavrinha reservada do Python para a gente poder digitar uma frase em específico, e ele me diz você, então eu vou dar mensagem para a OpenAI aqui, olá, tudo bem? Ele está mandando para a OpenAI, e ele me diz, olá, tudo bem sim, com você?

**[03:50]** E eu vou dizer, meu nome é Rodrigo, olá, prazer Rodrigo, como posso te ajudar? Qual o meu nome? Seu nome é Rodrigo. Então ele sabe, eu vou digitar aqui agora um sair, ele fechou o meu loop, e a vantagem da gente poder brincar aqui com o Jupyter é que eu consigo agora inspecionar porque o Jupyter está carregando as variáveis ainda, ele não fechou, não quebrou a aplicação aqui, então eu poderia selecionar mensagens e ver o que aconteceu, e ele guardou todo o histórico de conversa comigo, olá, tudo bem? Tudo bem sim, você? Meu nome é Rodrigo, prazer Rodrigo, e assim por diante. E é isso que precisa ser feito para a gente adicionar memória no modelo.

---

← [Primeiros passos trabalhando com LLMs](../m01-modulo-1/as16-m01-a03-primeiros-passos-trabalhando-com-llms.md) · [Como fazer a LLM usar ferramentas](../m01-modulo-1/as16-m01-a05-como-fazer-a-llm-usar-ferramentas.md) →
