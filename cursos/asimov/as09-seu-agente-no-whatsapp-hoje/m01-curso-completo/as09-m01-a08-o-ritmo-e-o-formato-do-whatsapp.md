---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Seu Agente no WhatsApp Hoje"
modulo: "Curso Completo"
aula: 8
titulo: "O ritmo e o formato do WhatsApp"
duracao: "08:05"
status: transcrita
conteudo_id: 91923
video_id: "367f3be7-80a7-47b6-ae04-fe345b580c63"
temas: []
---

# O ritmo e o formato do WhatsApp

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Seu Agente no WhatsApp Hoje](../as09-seu-agente-no-whatsapp-hoje.md) › [Curso Completo](as09-m01-curso-completo.md)

← [O agente no WhatsApp com o WAHA](../m01-curso-completo/as09-m01-a07-o-agente-no-whatsapp-com-o-waha.md) · [Áudio, imagem e documento](../m01-curso-completo/as09-m01-a09-audio-imagem-e-documento.md) →

Material: <https://drive.google.com/file/d/1qsXBNCRZ8S8O9101OFvLf-2tkBkkPg9J/view?usp=sharing>

## Transcrição

**[00:00]** Fala pessoal, então bem-vindos aqui a aula número 8. Na aula passada, o teu agente conseguiu chegar aqui no WhatsApp de verdade. Ele lembra do cliente, ele fala do jeito da barbearia, e responde até direto aqui no teu celular. Só que se tu olhar a régua da aula 2, ele ainda tá no degrau 2. Por quê? Se eu mandar aqui, por exemplo, Olá, tudo bom? Preciso saber... Olha só, repara, temos um grande problema aqui. Porque essas 4 mensagens que eu mandei, elas podem se resumir em uma só. Ela pode ser agrupada na resposta pro agente. Então, o cliente mandou 4 respostas picadas, e ele acabou recebendo 4 respostas picadas. Tudo na hora, sem ir digitando, às vezes num bloco só. O cliente não sabe explicar o que tá errado nisso, mas ele sente que é um robô.

**[00:46]** E antes de qualquer coisa, é bom a gente colocar todos os pontos da régua da qual o nosso agente precisa ter pra ele se tornar um agente de fato humanizado. Então, como que um bom atendente, ele responderia, tá? Ele vai sempre esperar o cliente terminar de falar. Ele vai ler a mensagem, e vai aparecer o visto em azul. Vai aparecer o digitando, quando ele tiver digitando. E ele demora um tempo proporcional ao tempo que ele tá escrevendo a mensagem. Fora isso, ele também tem que mandar mensagens curtas. Esse vai ser os 5 passos que a gente vai levar essa aula adiante. Então, vem comigo aqui que a gente vai começar a melhorar esse nosso agente. Então, a primeira coisa que a gente precisa é o buffer de mensagem.

**[01:32]** Que é esperar o cliente mandar a mensagem antes de qualquer resposta. E aí, eu tenho o prompt aqui, ó. O agente responde cada mensagem picada separada. Eu quero que ele espere o cliente terminar de falar antes de responder. Repare que eu tô dizendo aqui, ó. E ele já tá falando aqui, ó. Cria o app, barra ritmo, com o buffer de mensagem. Quando chega uma mensagem, ela entra na fila. Ou seja, vai chegando mensagem, elas vão acumulando numa fila. Na qual vai entrar um timer. E depois desse timer, que vai entrar de uma vez pra a LLM processar. Todas aquelas 4 mensagens picadas, como se fosse uma só. Quando a contagem acaba, sem nova mensagem, junta todas as mensagens da fila. Numa só, uma por linha e manda pra o agente.

**[02:17]** Um contato nunca recebe duas respostas ao mesmo tempo. Se chegar a mensagem enquanto a gente tá respondendo, ela espera a vez. Então, vou botar aqui, ó, um buffer de 7 segundos, tá. Reparem, pessoal, que tudo o que a gente tá configurando, vem tudo do env, aqui, ó. Todas as nossas configurações ficam no env do nosso agente. E aí agora, vamos esperar aqui ele me trazer e vamos ver. Aí ele vai botar aqui, ó, reinicie o servidor pra valer as mudanças, ó. Então, beleza, a princípio é pra ter funcionado. A gente vai fazer, a gente vai fechar esse aqui, ó, Ctrl-C, Shutting Down, e vai rodar de novo. Agora sim, o que que a gente fez agora? Vamos testar. Olá, tudo bom? Queria saber o valor do corte.

**[03:02]** Vamos ver como que vai ser feito. Oi, Pedro, corte masculino custa R$50. Perfeito, era isso que a gente precisava. Então, o agente agora, ele não tá respondendo mais uma mensagem por mensagem. Agora, ele já tem o nosso buffer. O buffer, ele tem que ser maior que o tempo de mensagem de um cliente e o outro. Então, é muito importante, pessoal, porque assim, ó, dentro do teu negócio vai existir diferentes tipos de público-alvo. E esse agente, ele... eu coloquei o padrão de 7 segundos pra cada buffer, porém, se o teu público, ele for um público mais idoso, eu recomendo que tu aumente esse buffer pra ir até 15 segundos, porque eles demoram mais pra digitar. E aí, como que tu vai fazer isso? Lá no env, né, aqui, como eu te falei, tem aqui, ó, o buffer 7 segundos, tu muda pra 12.

**[03:49]** E aí, aqui, a gente já tem essa configuração do nosso agente padronizada pra 12 segundos. Então, ele vai esperar 12 segundos, se não vier nenhuma mensagem, ele responde. E aí, agora, a gente vai na parte 2, que é o digitando. Eu acho que é uma das coisas mais importantes aqui, também, pra nós colocar a fazer. Então, ó, agora eu quero que o agente responda no tempo de uma pessoa. Então, eu vou botar aqui, adicionar a marca, como lida, e seção sempre default, no ritmo, aparece digitando, chama o agente, espera o tempo proporcional pra enviar, digitando e envia. E é isso. E aí, eu botei aqui, ó, 1 segundo mais 0,6 por caracter. Então, aí, eu coloco um tempo pra fingir que ele tá digitando. E aí, eu vou dar ali, aqui, nesse prompt, e aí, depois, a gente vê como vai ficar.

**[04:37]** Então, o agente agora responde no ritmo de uma pessoa, testei só com o agente, e o arra simulado, não com o agente de Whatsapp de verdade. Então, o que eu faço agora? Vamos dar um Ctrl C aqui no nosso terminal do lado, de novo, e vamos rodar de novo do 0. E aí, a gente já consegue simular aqui, por exemplo, ó, olá, Pedro, aqui, quero marcar para amanhã, meu corte. E já, começou a aparecer o digitando. Claro, Pedro, qual horário prefere a minha equipe? Confirmo em seguida. Então, perfeitamente. Mas, eu acho, a resposta ainda chega num bloco só. Eu quero que ele quebre essas mensagens em até 3 blocos. E, também, que ele seja mais devagar no digitar. Então, o que eu vou fazer? Vou colocar esse prompt aqui. Resposta ainda chega num bloco só, quero que ela chegue em mensagens curtas e, também, mais demorado.

**[05:28]** Faz uma pesquisa, se necessário, da demora de escrita por caractere de um ser humano, para ele parecer o mais natural. Repara que ele vai mexer, também, no System Prompt. Vamos acompanhar o que ele vai mexer aqui, mas eu acho que é no formato, também. É, ó, máximo 3 mensagens, legal. Ele, também, mudou o ritmo ali, ó. Feito isso, o que eu vou fazer agora? Vou dar um Ctrl C e vou rodar de novo aqui o meu app. E aí, o que eu posso fazer, tá, pessoal? Eu vou pedir para ele limpar o histórico e conversa todos. Ah, perfeito, vamos ver. Olá, ele vai esperar um tempinho. Olá, tudo bom? Eu preciso cortar o cabelo amanhã. Vamos ver. Acho que, nesse caso, não precisa ter até um buffer tão grande, mas acho que 7 segundos aqui, nesse caso, seria bom.

**[06:19]** Aí, depende, varia do teu público, né? Repare que ele não fracionou. Então, a gente tem um erro aqui, ó, de fato. Vou copiar aqui, ele não fracionou, mas ele não fracionou a mensagem em bloco. E aí, agora, ele já criou aqui um histórico, também. Às vezes, pode acontecer, tá, pessoal? Nesse sentido de tu ter que fazer algumas pequenas correções. Resolvido, tá? Acredito que agora vai funcionar. Vamos ver. Fazer duas perguntas aqui, vamos ver como ele se sai respondendo. Ele me respondeu. Atendemos de tarde de terça a sábado de 2019. Beleza, ele me respondeu aqui, fracionado, como vocês podem ver. Então, recapitulando, pessoal, aqui ela continua a mesma de antes. O que mudou foi o nosso código em volta de todo o ecossistema aqui do nosso agente humanizado.

**[07:08]** E agora, ele também atende ali de um jeito que tu vai personalizar ele ali de acordo com o System Prompt utilizando a linguagem natural aqui. Então, agora, o buffer, ele espera o cliente terminar de falar e o tempo de demora tá numa variável lá dentro do env. O agente marca como lido também, mostra o digitando quando ele tá enviando essa mensagem e responde num tempo proporcional ao tamanho da mensagem. E a resposta chega em mensagem curta como um Prompt Pad. E o código garante isso. Com isso, o teu agente, ele já pode se considerar que ele subiu mais um degrau aí nessa curva de aprendizado e ele já tá chegando ali no degrau 3, que é o agente humanizado. E agora, pessoal, na próxima aula, o que que a gente precisa fazer? A gente precisa fazer ele entender áudio, imagens e documentos como PDF.

**[07:56]** Então, eu espero que vocês tenham entendido até aqui, entendido esses conceitos e na próxima aula eu te espero, então, pra gente aprimorar ainda mais. Até lá!

---

← [O agente no WhatsApp com o WAHA](../m01-curso-completo/as09-m01-a07-o-agente-no-whatsapp-com-o-waha.md) · [Áudio, imagem e documento](../m01-curso-completo/as09-m01-a09-audio-imagem-e-documento.md) →
