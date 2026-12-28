---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Seu Agente Conhece Tudo Sobre Seu Negócio"
modulo: "Curso Completo"
aula: 7
titulo: "O ritmo da Duda"
duracao: "08:04"
status: transcrita
conteudo_id: 96657
video_id: "96c8ae92-f18e-465c-a23d-e430a60ce1e7"
temas: []
---

# O ritmo da Duda

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Seu Agente Conhece Tudo Sobre Seu Negócio](../as11-seu-agente-conhece-tudo-sobre-seu-negocio.md) › [Curso Completo](as11-m01-curso-completo.md)

← [Retomando o atendimento](../m01-curso-completo/as11-m01-a06-retomando-o-atendimento.md)

Material: <https://drive.google.com/file/d/1cjJdXlTlYom6vVaCGgGNc_EZvdOplN1P/view?usp=sharing>

## Transcrição

**[00:01]** Bem-vindos, então, à sétima e última aula desse curso. A Duda já sabe do negócio, que é a nossa barbearia. Ela fala bem, ela passa a vez, volta a conversa. Só que tem coisas ainda que a gente pode melhorar aqui nesse contexto, que é, por exemplo... Se tu reparar bem, a Duda não aparece digitando entre as conversas, e isso é um problema. E aí, o que a gente vai fazer? A gente chama ela, ela tá demorando um bom tempo ali, que é a fila, né, pra receber mais mensagens. Porém, fica esses sete segundos ali, entre uma resposta dela e outra, e não aparece o digitando entre uma e outra. Isso é uma coisa que a gente vai corrigir aqui, né, antes da gente encerrar esse curso. Pra ela tá ali, redondinha, pra gente poder avançar pro projeto da agenda.

**[00:48]** Então, por exemplo, aqui ó, eu vou mandar um oi aqui pra ela. E aí, vamos botar aqui, ó, cronômetro na tela, pra vocês entenderem. Quero saber se vocês aceitam PIX. Cronômetro na tela, já passou ali quase um segundo, mas vamos ver ali a resposta. Então, ó, conta como sete, né, a demora de nós, a tela, processar. Sim, aceitamos PIX. Ó, repare que não apareceu ali o digitando, olha só. Então, a gente tem um problema aqui, real, pra ser resolvido. Trinta segundos pra ela responder uma simples fase ali. E aí, a gente vai trazer esse prompt aqui, ó, pra melhorar nesse aspecto. A Duda tá demorando pra responder no WhatsApp. Quero saber onde vai o tempo, antes de mudar qualquer coisa. Então, a gente precisa entender onde tá indo esse tempo.

**[01:34]** E não vamos mudar nada no comportamento. Vamos entender o que tá por detrás aqui do código, pra a partir daí, a gente tomar uma ação. Agora, a Duda escreve no log uma linha por respostas com os tempos. Não mudei nada no comportamento. Testei no notebook. Então, ela tem a espera, o agente, o digitando e o total. E aí, o que que isso vai fazer, ó? Ele vai me trazer ali alguns pontos. Beleza. Então, o que que ela vai fazer? Ela vai me trazer isso. E aí, agora, a gente vai aplicar isso aí, pessoal, porque eu quero ver lá no WhatsApp essa mudança. Pra a gente poder corrigir, né, esses pontos dela aí, de atenção. E no final desse curso, eu vou subir, tá? Essas mudanças todas aqui, numa branch separada no GitHub. Pra quem usa o GitHub e quiser utilizar aí, pegar o projeto pronto, tá?

**[02:24]** Ele vai tá disponível no material didático de vocês. Mas, o interessante é vocês construírem aí, todo o raciocínio lógico aqui mesmo, que em VibeCoding, pra vocês entenderem como funciona. Perfeito. Duda está atualizada, né? E aí, agora, a gente, o histórico, tem uma conversa. Eu vou pedir pra ele apagar de novo o histórico. Apaga. Que apagando o histórico aí, a gente consegue testar um pouco melhor, né? Vamos para o nosso teste. Olá. Seria bom aí a gente testar áudio também, né? Vamos testar áudio. Acho que é interessante. Boa noite. Então, a nossa variável, né, de bom dia, boa tarde, boa noite, já tá funcionando. Também, né, é uma coisa que a gente só consegue testar de fato. Ela não vai trazer aqui. Será o que a gente botou nos logs, na verdade, né?

**[03:10]** Nos logs. Perfeito. Vou mandar um áudio aqui pra ela. Então, o que eu preciso? Eu preciso saber o valor pra fazer a sobrancelha. E se tem algum preço aí, promocional. Aí ele vai encaminhar pra um humano. Aí eu vou responder aqui, ó. 10 reais. Ó, e ela já contou com um combo, né, promocional. Eu vou perguntar agora. Tá, e me diz uma coisa. E a barba, quanto que fica? Perfeito. Então, beleza. Agora me traz os logs da VPS. E aí, com base nisso, a gente vai colocar aqui, ó. O nosso segundo prompt. Na qual temos tudo aqui, ó. A Duda tá lenta digitando. Some entre as mensagens. Ajusta o ritmo dela. Lido marca a mensagem como lida. Espera, né, tempo de 7 passa pra 3.

**[03:56]** Não, o buffer tá bom. Vamos botar 6. 7 passa pra 6. 6 segundos de buffer. A digitação, o tempo de cada mensagem passa de 1 segundo. Para 0 por caractere. No mínimo de 1.5 segundos. No máximo de 4 segundos na primeira mensagem. Então, beleza. O digitando não some. WhatsApp apaga o digitando quando uma mensagem é enviada. Depois de cada envio, espera meio segundo. E liga o digitando de novo antes da próxima mensagem. A planilha não segura a resposta. Não mexe na pausa. Vamos aplicar essas mudanças. Que essas mudanças vão melhorar aqui, né. Ainda mais a fluidez dela no chat do WhatsApp. Perfeito. Então, pessoal. Aqui, ó. Aqui que a gente vai subir agora, né. A gente vai pro nosso promptzinho. Sobe a dúvida na vps.env Troca só o buffer para 3.

**[04:44]** Não mexe nas outras variáveis. Anota no CloudMD todas as mudanças que a gente precisa. Importantíssimo, pessoal. A gente colocar nas subidas na VPS. Anotar no CloudMD essas mudanças. Porque lembra que no projeto do Cloud Code na VPS. É isso aí que vai importar na hora de utilizar o Cloud Code. Para fazer essas alterações em tempo real. Claro que aqui a gente faz as alterações locais. Depois sobe ela para a produção. Mas, utilizando o Cloud aí de vocês na VPS. Vocês vão conseguir fazer essas alterações mais rápidas. Assim, mais pontuais. E aí, já vamos testar na prática. Antes de encerrar esse ciclo da dúvida aqui, pessoal. Vou pedir aqui para ela. Vamos lá, né.

**[05:29]** Apaga o histórico de novo. Eu vou me encerrar aí criando um comandinho. Cria um comando. Quando eu digitar hashtag reset para ela. Vai apagar o histórico. E me mandar uma mensagem. A gente é iniciado. E com isso, apaga o histórico daquela conversa. E é isso daí, pessoal. Aí a partir daí a gente tem o hashtag reset ali. Dentro da conversa para melhorar os testes. Mas nisso, a gente já pode ir testando já. Olá. Muito melhor. Gostaria de saber se vocês aceitam Pix. Aceitamos Pix, sim. Claro. Pode ser. Quanto está o corte? Aí aqui, por exemplo. Ela está sendo redundante.

**[06:14]** Isso é uma coisa que a gente pode melhorar. Mas daí isso fica a critério aí de vocês fazerem essa mudança, né pessoal. Porque isso vocês vão ter o feeling aí com o tempo de criar esse costume. É isso. E aí o que a gente vai fazer agora, né? A gente vai testar ali a parte do código do reset. E vamos ver se funcionou. Antes de nós encerrar essa aula aqui com chave de ouro. Vamos lá. Vamos ver aqui o hashtag reset. A gente reiniciado. Vamos ver. Olha lá. É isso, pessoal. Então a gente encerra esse curso, pessoal. Na qual eu passei aí para vocês todas as técnicas de humanização de agentes de A.

**[07:03]** E agora, pessoal, o que fica do restante aqui dessa trilha é os projetos para te absorver mais conhecimento. Na qual eu te recomendo dois a seguir. O próximo é a gente colocando a agenda. E aí colocando qualquer agenda no teu agente. Tu não depender de fazer essa comunicação com o Google, por exemplo. E aí depois tu mudar de agenda e ter que fazer de novo. E também um outro projeto que eu te recomendo vai ser a gente copiando por conversas no WhatsApp. Moldando aqui a nossa inteligência artificial. Então basicamente o próximo projeto vai ser o seu melhor atendente virando uma inteligência artificial. Então eu espero que vocês tenham gostado desse curso. Espero que vocês tenham adquirido conhecimento nessa trilha para construir os teus agentes de atendimento humanizado.

**[07:50]** Eu aqui quem fala é o Vitor. Qualquer coisa tu pode deixar aqui nos comentários as tuas dúvidas que eu vou com muito prazer responder elas e ajudar vocês. Então eu espero vocês aí no próximo projeto ou no próximo curso e até lá.

---

← [Retomando o atendimento](../m01-curso-completo/as11-m01-a06-retomando-o-atendimento.md)
