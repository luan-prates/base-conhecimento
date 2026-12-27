---
tipo: aula
curso: "Engenharia de Software em IA Aplicada"
disciplina: "Ferramentas de IA para DevOps"
modulo: "Módulo 13"
aula: 3
titulo: "DOCKERIZAÇÃO: CRIANDO O ARTEFATO DE IA IMUTÁVEL (PT-3)"
formato: video
duracao: "05:32"
status: transcrita
video_id: "6a287584852073e8b5d66fc3"
temas: []
---

# DOCKERIZAÇÃO: CRIANDO O ARTEFATO DE IA IMUTÁVEL (PT-3)

[Engenharia de Software em IA Aplicada](../../00-curso.md) › [Ferramentas de IA para DevOps](../d06-ferramentas-de-ia-para-devops.md) › [Módulo 13](d06-m13.md)

← [DOCKERIZAÇÃO: CRIANDO O ARTEFATO DE IA IMUTÁVEL (PT-2)](../m13/d06-m13-a02-dockerizacao-criando-o-artefato-de-ia-imutavel-pt.md) · [KUBERNETES LOCAL: DO DOCKER AO CLUSTER COM MINIKUBE (PT-1)](../m13/d06-m13-a04-kubernetes-local-do-docker-ao-cluster-com.md) →

## Transcrição

**[00:07]** Beleza. Depois que a gente trabalhou com toda essa questão do, já expliquei a questão do para vocês, a gente já está com essa imagem aqui e eu vou mostrar para vocês, como que está essa imagem aqui. Que que a gente vai fazer aqui agora? Eu vou mostrar para vocês no docker imagens, a minha imagem ela está aqui, olha, eu dei 1 e ela e ela essa imagenzinha aqui, ela está com, o conteúdo dela é de 70 mega mais o uso total aqui dela, o total dela aqui é 300 mega de tamanho. É 1 imagem, 300 mega não, é a de baixo. Ela tem 2 giga e pouco, é 1 imagem até meio grande, né? Podia ser menor. Mas enfim, eu não vou me atentar muito nesses detalhes agora, mas fica aí o cuidado e o toque aí da boa prática de tentar reduzir ela ao máximo possível, né? E o conteúdo aqui dela é de aproximadamente 600 mega, o total ali de 5.4, beleza? Só que eu vou rodar essa essa imagem aqui, com e vou utilizar como parâmetro ali, vou utilizar aquela minha chave do lá atrás que a gente configurou, né? A gente vai utilizar essa chave para que o meu docker o meu código que está dentro do docker acesse, né? Aquela minha chave que permite eu trabalhar com os e os modelos de LLM que eu estava trabalhando antes do light LLM, de outras LLMs ali porque eu consegui ter os pra eu conseguir ter respostas né, conversar ali com LLM e ter respostas, lá

**[01:49]** na frente a gente vai falar sobre o Olhama, mas agora a gente vai continuar trabalhando com LLM online e acessando ela via token como se fosse né, é na verdade 1 API. Então eu vou pegar aqui, docker run, aí essa daqui é, que que eu tenho aqui? Eu vou remover caso tenha algum outro container aí rodando com esse nome, com essa imagem né? Eu vou adicionar, esse menos e de né, ela é de, na verdade é de variable né? E aí eu estou citando aqui essa porque de novo né eu vou acessar via essa o pra eu ter acesso a LNM lá né? E eu estou chamando pra subir essa Nexus bot v 1. Na verdade que que esse carinha vai fazer, né?

**[02:42]** Ele vai subir e vai meio que acabar, né? Porque não é 1, não é como 1 serviço que é 1 processo que fica on, né? O Nexus ele, ele vai mostrar o relatório e vai morrer, mas isso é só pra mostrar pra vocês que dá pra encapsular esses agentes e se quiser dá pra manter de outras formas a gente vai falar 1 pouco mais sobre jobs lá na frente né, que não precisa manter esses caras em pé como serviço a gente pode chamar como 1 recurso que está em pé mas ele é chamado quando a gente quiser e só se quiser que é o conceito de job, que é muito forte em, mas aqui eu vou só fazer 1 brincadeira então eu vou subir esse cara aqui né. E aí ele está fazendo a mesma coisa que eu faço no meu PC, só que eu fiz aqui, né, com o. E aí por que que deu certo? Porque claro eu passei a chave né o é igual, mas eu tenho que passar a chave, se eu não passar ele vai ficar estourando o erro de que ele não conseguiu acessar o a minha LLM. E ele fez a mesma coisa que a gente fez no módulo anterior, né? Ele pegou, né, analisou custo da subiu 40 por 100 de última hora, o está fora do ar, então esse agentão que está meio estressado com o que está acontecendo na infra, ele chama múltiplos agentes aí pra tentar resolver a situação, né?

**[04:01]** A gente de segurança, né, isso está até no nosso código aqui se a gente olhar de novo, né? Eu tive que fazer umas modificações, mas aqui, né? Ele vai chamar o de de segurança ou de SRE né que é mais voltado pra estabilidade do sistema, e ele vai perguntar pra essa galera 1 repórter completo, unificado do que que está acontecendo, ele fala aqui né? Checkout está fora do ar, crítico, custo da infra subiu, o SRE analisou e blábláblá o analista chegou em tal conclusão, o finalpse identificou que o pico do custo é por causa disso e disse disso, resultado o ROI da operação resultou em economia de 20 por 100, e a gente rodou tudo isso dentro de 1 docker esse docker, se eu colocar aqui né, ele morreu né eu não estou conseguindo olhar ele aqui, porque ele já terminou o que ele tinha pra terminar né esses que estão abertos aqui são coisas do meu mini clube etcétera, que a gente também vai falar mais pra frente. Então, então basicamente galera foi isso que a gente fez hoje, a gente trabalhou com imagem docker, a gente encapsulou a nossa aplicação de agente de a dentro de 1 imagem docker pra trazer portabilidade e facilidade pra sua equipe de devs e Devops. Nos próximos, a gente vai falar 1 pouquinho mais sobre como jogar isso num, como integrar isso com nuvem, etcétera, beleza? A gente se vê no próximo bônus e tchau.

---

← [DOCKERIZAÇÃO: CRIANDO O ARTEFATO DE IA IMUTÁVEL (PT-2)](../m13/d06-m13-a02-dockerizacao-criando-o-artefato-de-ia-imutavel-pt.md) · [KUBERNETES LOCAL: DO DOCKER AO CLUSTER COM MINIKUBE (PT-1)](../m13/d06-m13-a04-kubernetes-local-do-docker-ao-cluster-com.md) →
