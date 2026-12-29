---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Linux"
modulo: "Gerenciamento de Processos"
aula: 1
titulo: "Gerenciamento de processos no Linux"
duracao: "08:37"
status: parcial
conteudo_id: 19
video_id: "4ff1d68e-b7e0-4d66-9e67-58aba523a75d"
temas: []
---

# Gerenciamento de processos no Linux

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Linux](../dp03-linux.md) › [Gerenciamento de Processos](dp03-m05-gerenciamento-de-processos.md)

← [Como gerenciar pacotes no Linux](../m04-gerenciamento-de-pacotes/dp03-m04-a01-como-gerenciar-pacotes-no-linux.md) · [Como utilizar SSH pra acesso remoto](../m06-acesso-remoto-ssh/dp03-m06-a01-como-utilizar-ssh-pra-acesso-remoto.md) →

## Transcrição

> A legenda da plataforma termina em 03:10 de 08:37. O restante está pendente.

**[00:00]** Um ponto fundamental para você lidar com o sistema operacional, para você ser capaz de trabalhar com aplicações no Linux, é o gerenciamento de processos, saber os comandos que você vai utilizar para gerenciar os processos no Linux. E para você instalar os processos que estão em execução no Linux, você tem aqui o comando PS. O comando PS vai instalar todos os processos que estão em execução. Mas aqui o PS sozinho não mostra muita coisa, vai mostrar todos os process e que não estão sendo gerenciados pelo terminal por exemplo discord cadê aqui o chrome esses caras não são executados e não são controlados pelo terminal. Estão rodando ali em background.

**[01:06]** E eu também posso utilizar aqui o ps-aux, que vai mostrar também o usuário que criou esse processo. E cada processo tem aqui o pid, que é o ID do processo. E com esse PID aqui eu consigo matar o processo, utilizando o comando Q. Vamos fazer aqui um teste? Vou abrir aqui o VS Code, está aqui rodando. Vou listar aqui o meu processo, utiliz ps-x vou utilizar aqui o menos a porque eu não quero ver de outros usuários e eu não quero ver aqui o nome dos usuários também vou só executar aqui o menos x e deixa eu pegar aqui o id deixa eu pegar aqui o vs code, cadê, cadê, cadê?

**[02:06]** Deixa eu executar ele aqui de novo, agora vai dar para ver melhor. Aqui, 59351, deixa eu botar esse carinha lado a lado novamente, vou dar um clear. Vou utilizar aqui o kill, vou colar, ele mata o processo para mim. Olha lá, ele mata o processo para mim. Então, o PS vai listar os meus processos e o Q vai matar utilizando o PID. Eu tenho também o TOP, que vai mostrar aqui os processos rodando e também detalhes sobre consumo de memória, CPU. E eu tenho também o HTOP, que vai me dar isso também uma interface melhor eu tenho que consumo de memória tenho aqui o consumo de cada CPU eu tenho aqui na minha máquina e tenho aqui os meus processos que eu posso verificar aqui ó com a setinha ou então posso utilizar o scroll do mouse. Então, esses comandos aqui são fundamentais para você gerenciar os seus processos no Linux.

---

← [Como gerenciar pacotes no Linux](../m04-gerenciamento-de-pacotes/dp03-m04-a01-como-gerenciar-pacotes-no-linux.md) · [Como utilizar SSH pra acesso remoto](../m06-acesso-remoto-ssh/dp03-m06-a01-como-utilizar-ssh-pra-acesso-remoto.md) →
