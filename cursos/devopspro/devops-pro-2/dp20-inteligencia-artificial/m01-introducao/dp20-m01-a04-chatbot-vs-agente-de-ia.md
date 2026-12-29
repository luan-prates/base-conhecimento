---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Inteligência Artificial"
modulo: "Introdução"
aula: 4
titulo: "ChatBot vs Agente de IA"
duracao: "06:49"
status: transcrita
conteudo_id: 1259
video_id: "33492f3e-f1fb-4fc5-8f3c-769c88106b12"
temas: []
---

# ChatBot vs Agente de IA

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Inteligência Artificial](../dp20-inteligencia-artificial.md) › [Introdução](dp20-m01-introducao.md)

← [Como funciona a IA e o LLM](../m01-introducao/dp20-m01-a03-como-funciona-a-ia-e-o-llm.md) · [Introdução](../m02-introducao-a-engenharia-de-prompt/dp20-m02-a01-introducao.md) →

## Transcrição

**[00:00]** Bom, agora você já sabe como é que funciona o LLM, como é feita a interação utilizando o input e o output e o que acontece ali por debaixo dos panos através da arquitetura transforme. Mas quando a gente trabalha com ferramentas de inteligência artificial, existem várias formas diferentes de interagir. Então, é importante você entender com qual tipo de ferramenta você está lidando. Basicamente, existem duas formas, os agentes de A e também as ferramentas de chatbot. E os agentes de A podem interagir com humanos ou não. Então, vamos ver como é que funciona cada um deles, como é feita essa estrutura. Começando aqui pelo chatbot. O chatbot, ele acaba que é o modelo mais conhecido, né? Por quê?

**[00:48]** Até tá errado aqui, vou botar aqui, arrumar direitinho, mas o modelo de chatbot, ele é o mais conhecido, por quê? Porque ele simula uma ferramenta de chat, então você vai ter ali a interface do chat, onde você vai colocar ali as entradas de textos, vai ter ali o histórico de conversa, o botão para você enviar, muitas vezes tem ali também um anexo para você subir, enfim, mas a interação é feita toda por uma interface de chat. E aí, com isso, você vai ter a inserção dos prompts fazendo ali um processamento prévio se tiver um arquivo por exemplo para inserir no prompt e também validação e formatação e aí esse dado ele é enviado ali para o LLM onde vai fazer todo o processamento que você já viu utilizando o transforme e gerando aqui o output e um ponto muito importante aqui do chatbot é que muitas vezes quando a gente está trabalhando com esse tipo de ferramenta, você vai ter ali o histórico de conversa.

**[01:53]** Quando você está trabalhando ali com o chat GPT, você tem ali o histórico, você consegue ver todas as informações desde que você começou a interagir com o chatbot. Isso é o que a gente chama aqui de janela de contexto, onde eu vou ter aqui todo o histórico da conversa, mensais anteriores e aqui os dados que fazem parte da conversa. E aí é importante o seguinte, essa janela de contexto tem um limite. Por quê? Porque o meu modelo, ele tem um máximo de tokens que ele consegue trabalhar. E aí, eu vou ter esse limite de tokens que eu vou poder armazenar o meu histórico. Mas, basicamente, o fluxo é trabalhar com a interface para gerar o meu input, enviar para o LLM, trabalhar aqui com a janela de contexto, caso eu tenha ali o histórico, e gerar aqui para mim o output.

**[02:48]** Já o agente de IA, ele é muito mais complexo. Por quê? Porque ele simula ali, na verdade ele vai ser ali, um robô, vai ser uma automação, onde eu posso interagir com ele ou não. Então aqui o input, ele muda bastante. Por quê? Porque eu posso enviar comandos, posso enviar um prompt, ou eu posso enviar eventos de sistema. Então, sabe aquele exemplo de troubleshoot, onde você vai coletar os logs, você vai coletar os elementos do cluster Kubernetes, as métricas e tudo mais? Pois é, você pode disparar uma ferramenta como essa simplesmente por um endpoint de API. Você joga ali as informações do que está acontecendo e o agente vai fazer tudo isso sozinho. Então, aqui muda bastante porque eu posso ter uma intervenção humana ou não.

**[03:44]** E aí, esses dados são enviados por agente de IA, e esse agente, ele não só vai construir a resposta e enviar o output. Não, ele é um pouco mais, entre aspas, inteligente. Porque a gente já viu que a inteligência artificial não é inteligente. Ela tem ali simplesmente a estatística e os tokens os parâmetros para tomar a decisão então esse agente aqui ele vai ter um pouco mais de autonomia porque ele vai ter ali as instruções para refletir na e tomar decisões utilizando memória que vai entrar aqui um histórico de interações pode ser um histórico de conversa ou que já aconteceu previamente, bem parecido ali com a janela de contexto.

**[04:32]** Eu vou ter aqui conhecimentos armazenados como um documento, posso colocar ali algumas instruções da empresa, as normas de segurança da empresa e tudo mais, para esse agente utilizar também, e nós chamamos aqui de embeddings, e eu posso ter também tools, que são ferramentas, são serviços que o meu agente de IA, ele pode invocar, caso seja necessário. Então, você percebe que o agente de IA, ele é muito mais do que um chatbot, que é o que nós costumamos utilizar. Ele tem muito mais inteligência, ele tem muito mais recursos e ele consegue tomar certas decisões. E aí, é claro que eu vou ter aqui as ações que vão ser executadas com as tools e também as respostas que eu posso enviar ali para o meu usuário.

**[05:23]** E essa resposta não vai ser em formato de chatbot. Pode ser um e-mail, pode ser uma resposta de API, pode ser um envio de uma mensagem em uma mensageria, um RabbitMQ, um Kafka, ou até uma notificação em algum canal de comunicação, como um Slack, um Discord, um Teens e por aí vai. Certo? O objetivo aqui é que você entenda esses dois formatos, para você saber com qual ferramenta que você está trabalhando, mas eu não vou ensinar aqui a criar esses agentes de IA. Esse conteúdo você vai ver no meu outro treinamento, que é o treinamento de automação com N8n, Python e inteligência artificial. Ele está para sair, ou já saiu, dependendo do momento que você está vendo aqui o vídeo.

**[06:12]** De qualquer forma, vai ter o link aí da lista de espera ou até do treinamento para você dar uma olhada. Então, depois você dá uma conferida se você quiser saber mais, beleza? Bom, com tudo isso, essa introdução em relação à inteligência artificial, como funciona e as estruturas que eu posso utilizar, vamos começar aqui a trabalhar os conceitos separadamente para que você consiga trabalhar melhor com inteligência artificial. Então, vamos agora entender mais sobre engenharia de prompts, que é a base para você interagir corretamente com a inteligência artificial. Bora lá!

---

← [Como funciona a IA e o LLM](../m01-introducao/dp20-m01-a03-como-funciona-a-ia-e-o-llm.md) · [Introdução](../m02-introducao-a-engenharia-de-prompt/dp20-m02-a01-introducao.md) →
