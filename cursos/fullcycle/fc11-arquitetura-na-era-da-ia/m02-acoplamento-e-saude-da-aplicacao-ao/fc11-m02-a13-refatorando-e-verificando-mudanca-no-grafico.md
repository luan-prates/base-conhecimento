---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Acoplamento e saúde da aplicação ao longo do tempo"
aula: 13
titulo: "Refatorando e Verificando Mudança no Gráfico"
duracao: "06:33"
status: transcrita
conteudo_id: 18123
video_id: "e1133103-a566-423b-85a5-0395d52895bc"
temas: []
---

# Refatorando e Verificando Mudança no Gráfico

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Acoplamento e saúde da aplicação ao longo do tempo](fc11-m02-acoplamento-e-saude-da-aplicacao-ao.md)

← [Handoff para Agentes e Inicio da Refatoração](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a12-handoff-para-agentes-e-inicio-da-refatoracao.md) · [Testando Refatoração Até Desaparecimento no Gráfico](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a14-testando-refatoracao-ate-desaparecimento-no.md) →

## Transcrição

**[00:00]** Bom, pessoal, nossa refatoração foi feita e eu imaginava que ia acontecer o que aconteceu, mas na realidade é um bom sinal. Primeira coisa, lembra que a gente tem que pensar. Ele focou no Dependency Inversion Principle do Payment Gateway no Order Service. O que significa? E no Order Service, a gente vai começar a receber ali uma interface. Isso não significa que a gente ia ter toda a parte de pagamento refatorada e inclusive melhorar aqueles nossos gráficos em relação à parte de acoplamento. Na realidade, a gente adicionou ainda mais uma interface no Order Service. Mas o ponto é que o Order Service utiliza, obviamente, o processo de pagamento.

**[00:48]** E a gente tem uma classe concreta de processo de pagamento, que, por exemplo, é o Stripe, que é a parte de pagamento principal. Então, se você olhar aqui, olha só. Ele coloca antes e depois, ele adicionou mais um teste, o estoque, os testes de valores críticos que ele acabou criando, NPM Start, cobertura, foi para 94, e o Payment Gateway aqui saiu de 1 para 0, ou seja, ele ganhou um consumidor de inversão e saiu da zona de inutilidade. Como assim? Vamos tentar olhar alguma coisa aqui. O que acontecia aqui no meio da história é que o nosso Payment Gateway está quase na zona de inutilidade porque, basicamente, os caras não estão usando ele.

**[01:38]** Então, no nosso script inicial, na nossa versão inicial, a gente tem com ele aqui, se você olhar. Payment Gateway. Ele é instável, abstrato. E tem pouca gente utilizando. Deixa eu ver se ele gerou de novo esse cara aqui. Deixa eu ver. Não atualizou. Deixa eu rodar aqui. Espera aí. O script que gera esse main sequence. Vamos ver se teve alguma alteração agora. Aqui. Olha só que interessante, galera. A gente estava com aquele Payment Gateway aqui quase numa zona de inutilidade, porque os caras não estavam usando ele. Mas agora, olha só que interessante. Eu tenho dois caras utilizando, o Order Service e o Stripe Gateway.

**[02:28]** Então, o Stripe agora está utilizando esse camarada. Ou seja, ele teve mais uma dependência chamada, mas ele começa a utilizar. Então, a gente começa a ver a importância desse nosso gráfico, porque a gente começa a verificar como que as coisas vão começar a ser resolvidas daqui para frente. O que eu vou fazer agora aqui vai ser o seguinte, tá? Eu vou dar um commit para a gente ter essa parada. E aqui ele está dizendo uma coisa importante, tá? Que é o seguinte, não é porque eu resolvi uma dependência que eu não vou ter mais importação ou qualquer coisa desse tipo. Na realidade, ele precisou de uma nova dependência para trabalhar.

**[03:17]** Mas agora, o meu Payment Gateway, ele já está... ali numa zona da forma como eu queria. É abstrato, não está na zona de utilidade e está trabalhando. O que eu tenho certeza aqui, esse cara aqui estava em uma zona de inutilidade. Agora, o Stripe Gateway, Aqui para mim, ele está concreto, ele está em nenhuma aqui, Stripe Payment Gateway, nenhuma concreta saudável, aqui nenhuma fronteira, Em cima do Main Sequence, Aqui para a gente. Então, o que está na zona de perigo? Então, eu acho que aqui a gente pode fazer, a partir do nosso próximo vídeo, Eu acho que dá para a gente iniciar agora, É para que ele consiga fazer isso com o Payment e o Stripe agora aqui para a gente, Porque aqui pode ser uma boa colocada.

**[04:04]** Então, eu vou colocar aqui para ele assim, Eu posso fazer a mesma coisa no Payment Service também, Mas eu quero, na realidade, deixa Eu só dar uma olhada aqui, espera um pouquinho, galera, Onde eu tenho... Cadê o meu camarada do reporting? O database. Utils aqui para mim. Na realidade, eu vou seguir no Stripe, tá? Porque daí ele vai conseguir trabalhar. Eu tenho aqui notification. O sales. Tá de boa. Então aqui, ó. Payment Service. Aqui que ele tá colocando, Né? Se eu quiser fazer a mesma coisa com o Payment Service.

**[04:52]** Para que ele entre como dependência invertida para a parte de pagamento. Eu posso pedir para ele fazer aqui também. Então, eu vou colocar o seguinte. Aplique a mesma Dependency Inversion Principal no Payment Service e faça a refatoração do Stripe aqui para a gente. Utilize aqui. TDD. E garanta que ele sairá da zona de perigo, tá? Ok? Galera, Perceba que a gente está sendo o babá de inteligência artificial nesse momento, tá? Ou seja, Eu estou interagindo com ela, conversando com ela.

**[05:45]** Eu não estou rodando naqueles modos automáticos com TDD e etc. Mas por que eu não estou fazendo isso nesse momento, tá? Eu estou fazendo isso porque eu quero mostrar para vocês Esses processos que são importantes de a gente entender acoplamento. Isso a gente tem que ver, ver arquivo e etc. e tudo mais. Software Update pedindo aqui para mim. Então, agora, a gente tem que aguardar esse cara rodar e verificar como É que vai funcionar todo esse processo que a gente fez até agora. Beleza? Então... Vamos esperar agora um pouco para ele fazer esse processo. E para esse vídeo não ficar muito grande, No próximo vídeo eu trago aqui o que ele executou.

---

← [Handoff para Agentes e Inicio da Refatoração](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a12-handoff-para-agentes-e-inicio-da-refatoracao.md) · [Testando Refatoração Até Desaparecimento no Gráfico](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a14-testando-refatoracao-ate-desaparecimento-no.md) →
