---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Testes e Evaluation em Arquiteturas com IA"
aula: 24
titulo: "Criando o dataset de evaluation do agente"
duracao: "04:15"
status: transcrita
conteudo_id: 18803
video_id: "9c1c5c96-1939-44b6-bc8a-01d294e04203"
temas: []
---

# Criando o dataset de evaluation do agente

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Testes e Evaluation em Arquiteturas com IA](fc11-m08-testes-e-evaluation-em-arquiteturas-com.md)

← [Agente funcionamento na prática](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a23-agente-funcionamento-na-pratica.md) · [Avaliando tool selection argumentos e trajetória](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a25-avaliando-tool-selection-argumentos-e-trajetoria.md) →

## Transcrição

**[00:00]** Bom, pessoal, e agora o que acontece? A gente já tem um agente, nós já temos as ferramentas que o agente está funcionando, mas para a gente trabalhar com evaluation a gente precisa de um dataset. E nesse caso o dataset do agente é diferente do dataset que a gente fez lá para o nosso reg. Ele tem mais campos, ele tem outras informações aqui. Esse arquivo é somente para você saber que é Eval Agent Database, onde nós temos aqui basicamente os campos que a gente precisa. Ou seja, se ele tem que responder, se ele tem que clarificar, se ele tem que criar o ticket, se ele tem que refuse. E aqui a gente tem ferramentas esperadas, ferramentas proibidas, argumentos esperados, trajetória esperada, trajetória com match type, o número máximo de steps.

**[00:51]** Os termos esperados e as tags. Então, basicamente, essa vai ser a ideia do nosso dataset. Para a gente saber trajetória e tudo mais, basicamente, nesse caso, é um monte de if para proteger a nossa regra de negócio nesse tipo. Ou seja, se ele tem que criar um ticket e o ticket não tiver... ali a gente vai ter problema. Por quê? Porque isso aqui vai ajudar a gente a validar o nosso dataset igual a gente fez com o nosso dataset antes, tá? E aqui a ideia é exatamente a mesma do Evolve Components, tá? Do dataset padrão, que ele vai sincronizar lá no nosso LangFuse, de forma geral, tá? Então, essa aqui é a ideia principal do que foi feito aqui nesse nosso caso.

**[01:40]** Então, se você chegar aqui, ó... Acho que a gente tem 20 caras, deixa eu só olhar, eu tinha dado um WC aqui, peraí. Aqui, ó, eu tenho 20 casos de Evolve Supports, né? Aí eu tenho casos onde o Should Refuse é igual a True, que são três. E eu tenho outro caso também, que é do Should Clarify. Quantos caras esse era do Should Clarify? São três caras também. E aí a gente vai começando a entrar em outros casos, onde a gente tem diversas informações. Mas o ponto é que se você for aqui em Evolve e olhar aqui, suporte triage agent aqui, você vai conseguir ver...

**[02:29]** todos os 20 casos que vão ter esse dataset. Então, se ele tem que responder, se ele tem que clarificar as ferramentas esperadas, as ferramentas que são proibidas, ou seja, se ele tem que buscar os dados no reg, quer dizer, no banco de dados, chamando a pipeline do reg, ele não tem que, nesse caso, poder utilizar essas ferramentas que são proibidas. Ele está esperando algum argumento. Então, a gente tem todas essas informações aqui para a gente. E quando a gente roda esse cara, que no final das contas é a chamada principal, que é o Python -m -evol -agents -dataset, ele vai fazer a inserção aqui no Langfuse, eu já tinha rodado, então não preciso rodar de novo, que é aqui, a triage -agent.

**[03:14]** Então aqui eu tenho todos os casos aqui no Langfuse de todos os meus datasets. Se eu clico aqui nesse cara, eu consigo ver a mensagem e o expected output. São esses caras aqui. Então, aqui é como eu estou fazendo a avaliação específica, inclusive, desse agente com esse tipo aí de pergunta. Então, essa é a ideia principal. Então, assim, foi criar o dataset aqui nessa interação, esse vídeo para mostrar que a gente vai precisar do dataset, mas o que a gente precisava tanto ter nesse dataset? Inclusive, a trajetória esperada. Ou seja, ele tem que pegar primeiro a usage e depois ele tem que criar um suporte ticket. Então, esses tipos de coisas são importantes para a gente conseguir trabalhar.

**[04:00]** Lembrando que Spected Tools é diferente de Spected Trajectory, porque Spected Tools pode trazer diversas ferramentas e o Trajectory é a ordem que essas ferramentas vão ser chamadas, inclusive. Então, vamos seguindo aí, galera.

---

← [Agente funcionamento na prática](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a23-agente-funcionamento-na-pratica.md) · [Avaliando tool selection argumentos e trajetória](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a25-avaliando-tool-selection-argumentos-e-trajetoria.md) →
