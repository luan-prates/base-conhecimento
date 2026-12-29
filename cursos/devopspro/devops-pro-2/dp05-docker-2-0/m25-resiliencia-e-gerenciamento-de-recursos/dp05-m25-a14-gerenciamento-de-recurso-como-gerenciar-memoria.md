---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Resiliência e Gerenciamento de Recursos"
aula: 14
titulo: "Gerenciamento de Recurso - Como gerenciar Memória"
duracao: "03:30"
status: transcrita
conteudo_id: 589
video_id: "a4f8834e-8ea4-43ac-a166-eeb291779562"
temas: []
---

# Gerenciamento de Recurso - Como gerenciar Memória

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Resiliência e Gerenciamento de Recursos](dp05-m25-resiliencia-e-gerenciamento-de-recursos.md)

← [Gerenciamento de Recurso - Gerenciamento de CPU na Prática](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a13-gerenciamento-de-recurso-gerenciamento-de-cpu-na.md) · [Gerenciamento de Recurso - Gerenciamento de Memória na Prática](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a15-gerenciamento-de-recurso-gerenciamento-de-memoria.md) →

## Transcrição

**[00:00]** Legal, então agora, gerenciamento de CPU no ambiente Docker não é mais problema para você. Você não só sabe como limitar, mas você sabe como funciona o scheduler do sistema operacional quando a gente fala em CPU. Agora, vamos falar de memória RAM, que é o segundo elemento mais importante, ou o primeiro, não sei, mas é um elemento importante quando a gente vai executar um processo em um ambiente computacional e em containers não vai ser diferente. Quando a gente fala em memória RAM, eu acredito que você já saiba, mas vamos recapitular, né? Memória RAM é aquela memória temporária que é utilizada para os processos para armazenar as informações, onde não é persistida essas informações.

**[00:48]** Se eu matar o computador ou reiniciar a minha máquina, essas informações vão embora. A memória ROM, que é a memória em disco, é onde eu armazeno arquivos, dados que vão ser armazenados continuamente e eu não perco quando eu desligo o computador. Beleza, isso aí você provavelmente já sabe. Mas o que acontece? Quando eu tenho a minha memória RAM, eu também tenho junto a minha memória swap, que é a memória que é utilizada de forma complementar pela minha memória RAM. Quando eu tenho ali a minha memória RAM, aí tipo 2 GB, 4 GB, 8 GB, 16 GB, enfim, e essa minha memória está ali sendo ocupada no limite, a memória RAM começa a utilizar a memória swap, que é um espaço em disco, ou seja, é um espaço com muito menos velocidade, é um armazenamento, uma memória com muito menos velocidade, mas ela utiliza aqui para armazenar informações da memória RAM de forma temporária, para evitar o estouro de memória.

**[01:57]** E aí é claro que quando chega no limite da swap também, o sistema está com um estouro de memória, o sistema operacional começa a eliminar os processos disparando a exceção de Out of Memory. Ou seja, quando eu limito a CPU de um processo, ou quando eu tenho um consumo alto de CPU e minha CPU está no limite, as minhas aplicações passam a passar por um efeito de throttling, de engasgo, de limitação de recurso. Mas elas não são eliminadas por conta disso, por conta de consumo de CPU. Já quando a gente fala em consumo de memória, quando eu estou estourando a memória da minha máquina, do meu computador, do meu servidor, da minha cloud, ele passa a eliminar os processos, a disparar um kill nos processos com a exceção de out of memory. Então, CPU não mata processo, faz aí um engasgo, um estrangulamento, mas memória RAM, sim, elimina os processos e as aplicações, tá?

**[03:14]** Isso é importante que você tenha em mente. Por padrão, o Docker, ele tem acesso também a toda a minha memória RAM e ao meu swap. Então vamos ver agora como limitar o recurso de memória RAM aqui no meu ambiente de containers.

---

← [Gerenciamento de Recurso - Gerenciamento de CPU na Prática](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a13-gerenciamento-de-recurso-gerenciamento-de-cpu-na.md) · [Gerenciamento de Recurso - Gerenciamento de Memória na Prática](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a15-gerenciamento-de-recurso-gerenciamento-de-memoria.md) →
