---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Iniciando projeto de sistema de chamados"
aula: 5
titulo: "Trabalhando com state temporários"
duracao: "06:24"
status: transcrita
conteudo_id: 18560
video_id: "a1e97f89-3ef1-42b9-ae33-052f07429290"
temas: []
---

# Trabalhando com state temporários

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Iniciando projeto de sistema de chamados](fc10-m04-iniciando-projeto-de-sistema-de-chamados.md)

← [Criando tool de registrar o ticket](../m04-iniciando-projeto-de-sistema-de-chamados/fc10-m04-a04-criando-tool-de-registrar-o-ticket.md) · [Idempotência](../m04-iniciando-projeto-de-sistema-de-chamados/fc10-m04-a06-idempotencia.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos falar sobre state temporário. Nós já entendemos que o state é uma informação que vive na sessão, porém, esse state tem um modificador, na verdade um namespace, que faz com que a vida dele possa ser muito pequena ou muito longa, ou convencional, que é a forma que nós estávamos trabalhando. Com o último teste que nós fizemos, o ticket foi registrado com sucesso. Temos aqui o ID dele, inclusive até se a gente quiser verificar no banco de dados, nós podemos fazer o SELECT asterisco FROM do ticket. Se eu quiser registrar outro ticket, será que é possível? Nessa mesma sessão?

**[00:50]** Numa outra sessão, sim. Mas será que eu posso registrar outro? Vamos falar que agora eu quero registrar outro ticket. com a mensagem. A gente pode até enviar tudo num só. Ele vai lá fazer a classificação de novo. Pronto, então tem um outro ticket sendo registrado. E nós temos que tomar cuidado com a continuidade da sessão. Ela pode trazer um comportamento inesperado para o seu agente dependendo de como você define esse fluxo.

**[01:39]** Veja, na tool temos uma verificação se... O output key do classifier está presente no state, porque se ele não estiver, vai retornar esse erro aqui. Ok, mas uma vez que nós definimos um state convencional, isso aqui pode causar um comportamento inesperado. Quer ver só? Porque uma vez que eu criei o ticket, esse state aqui permanece em todo o tempo de vida da sessão.

**[02:29]** E se numa segunda mensagem, apesar de nós termos colocado aqui que ele precisa ativar o processo de classificação, o usuário pode tentar fazer uma trapaça, ou o modelo pode ficar confuso, o nosso system prompt pode ter mais informações e o modelo se confundir, são várias possibilidades, e ao invés dele fazer a classificação, ele já ativa o registro do ticket. Eu enviei a mensagem, E aí ele não vai fazer a classificação. Se ele chegar na tool, ele vai ver que tem a classificação e a classificação é antiga.

**[03:15]** Então teremos uma mensagem corrente registrada com a classificação anterior. Então o que eu quero chamar a atenção justamente para a definição do state, porque existem três formas de você definir esse state. Um state convencional, que é esse que nós fazemos com um nome, convencional qualquer. Um temporário, como é esse que está aqui. Ele só vai sobreviver à noite. Sobrevive à noite. Parece que até que está me ouvindo. E de usuário, que vai sobreviver para O usuário. Ou seja, entre sessões.

**[04:11]** Esse aqui é o state que tem a sobrevida maior. Enquanto... estivermos trabalhando com aquele usuário, nós conseguimos usar esse state através de sessões. Até isso aqui vai de encontro um pouco com memória de longo prazo. Então, trabalhar com esse state dessa forma é interessante porque toda vez que a gente olha para cá, para o state, não tem nada. Porque quando o modelo já vai terminar o turno enviando a mensagem para o usuário, ele morre. Ele não fica armazenado. Eu preciso ficar armazenando... O ticket classifier output, não. Eu estou precisando apenas como uma forma de comunicação.

**[04:57]** Nós já vimos que o state é usado por essa forma. Então, pense bem na hora de você determinar o state, porque tem essas alternativas e também se uma definição, um valor que vai ter uma sobrevida maior, se ele não pode causar um problema. Isso é muito comum. O modelo se confunde, começa a entrar num loop e vai chamando as informações, vai chamando as tools de forma inesperada, chamando a LLM várias vezes, e aí ela pode até chamar esse registrar ticket algumas vezes, mas eu não quero falar sobre essa questão dele poder duplicar esse ticket que nós estamos registrando aqui.

**[05:44]** Mas a questão é que esse state temporário, ele nem seria obrigatório, mas é aquele conhecimento, aquele fundamento que nos dá segurança. Agora que você já sabe, você vai tomar decisão mais assertiva. Se você estiver utilizando a inteligência artificial para desenvolver com a ADK, você vai olhar para isso e saber que... tem os três modos e isso aqui pode trazer um problema dependendo do rodeio que está acontecendo, porque ele vai lá, faz a classificação, depois o coordenador vai fazer a chamada da tool.

---

← [Criando tool de registrar o ticket](../m04-iniciando-projeto-de-sistema-de-chamados/fc10-m04-a04-criando-tool-de-registrar-o-ticket.md) · [Idempotência](../m04-iniciando-projeto-de-sistema-de-chamados/fc10-m04-a06-idempotencia.md) →
