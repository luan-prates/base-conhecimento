---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Containers Deep Dive"
modulo: "Sistemas de arquivos"
aula: 5
titulo: "Resumo de todos topicos"
duracao: "08:29"
status: transcrita
conteudo_id: 14591
video_id: "a59ab18d-197a-44dd-b35f-18dfbb3627e1"
temas: []
---

# Resumo de todos topicos

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Containers Deep Dive](../f404-containers-deep-dive.md) › [Sistemas de arquivos](f404-m04-sistemas-de-arquivos.md)

← [Mais sobre sistema de arquivos](../m04-sistemas-de-arquivos/f404-m04-a04-mais-sobre-sistema-de-arquivos.md) · [Resumindo todo conteúdo do curso](../m04-sistemas-de-arquivos/f404-m04-a06-resumindo-todo-conteudo-do-curso.md) →

## Transcrição

**[00:00]** E agora, pessoal, vamos resumir o que a gente aprendeu nesse curso. Teve bastante slide, a gente trabalhou com alguns pontos práticos para que você conseguisse entender um pouco, tangibilizar um pouco isso. Mas como é bastante informação, eu quero trazer esse resumão somente para a gente recapitular o que a gente já viu. Então, vamos lá. O resumo do nosso curso de forma geral. Conceitos fundamentais. A gente entendeu que containers empacotam aplicações e as suas dependências para a portabilidade e consistência entre ambientes. Eles são leves e mutáveis e utilizam o kernel do host oferecendo uma inicialização rápida e com baixo overhead.

**[00:50]** Os containers têm uma diferença bem grande em relação a máquinas virtuais, que acabam virtualizando o hardware. Os containers virtualizam o sistema operacional. Eu acho que é esse ponto que é interessante. E é sempre importante você lembrar, galera, virtualização não é algo que acontece apenas em máquinas virtuais. Containers, tá? Trabalhar com containers também é uma forma de virtualização, mas é uma forma diferente, porque uma forma diferente, porque uma máquina virtual, você tem acesso à instalação de um novo sistema operacional, esse cara, através de um layer de virtualização, nos dá acesso direto, inclusive, ao hardware.

**[01:40]** No caso dos containers, a gente trabalha com uma virtualização, mas ela virtualiza na realidade o sistema operacional. Então a gente não precisa reinstalar o sistema operacional inteiro. Outro ponto importante, isolamento e gerenciamento de recursos. A gente tem os namespaces que garantem o isolamento dos processos, rede, sistemas de arquivos e outros recursos. E a gente tem os cgroups que a gente consegue controlar e limitar o uso de recursos, como CPU, memória, disco e rede. Depois disso, a gente falou sobre padrões de runtimes, ou seja, a gente tem a Open Container Initiative, que é a OCI, ou Open Containers, se você acessar o site deles, e eles acabam definindo padrões abertos para a gente ter um formato preciso, conciso, de containers, containers on time, permitindo interoperabilidade.

**[02:41]** É por isso que eu consigo com essas especificações deixar um ambiente muito mais homogêneo e muito mais independente, especificamente de uma única ferramenta. O runc é uma implementação de referência da especificação do runtime de OCI. A gente viu isso inclusive quando a gente gerou um arquivo config.json onde ele nos mostra claramente ali o que a especificação e colocando inclusive a versão da especificação do OCI e coisas desse tipo. A gente tem o cara, que é o containerd, que também é um runtime mais de alto nível, que gerencia o ciclo de vida dos containers e utiliza a implementação base do RunC.

**[03:30]** Eu acredito que deu para ficar muito claro, inclusive nos exemplos que a gente acabou falando, o quão mais manual é o processo trabalhando diretamente com o RunC, onde a gente teve que baixar a imagem, descompactar a imagem numa pasta, para formar as pastas iniciais daquela imagem, para depois gerar o arquivo de configuração, para ter as especificações ali daquele container, para executar o container ali para a gente. Já no container D, a coisa foi muito mais automática. A gente baixou uma imagem e já executou aquele container sem ter tanta complicação como o Run C, que roda mais baixo nível, acaba tendo, tá? Importante lembrar que o LXC, ele foi um dos precursores, tá?

**[04:17]** Para a tecnologia de containers também. A gente falou com esse cara, a gente mostrou ele aí para você, para trazer realmente esse tipo de informação bem, a gente falou com esse cara, a gente mostrou ele aí pra você pra trazer realmente esse tipo de informação e deixar mais claro um pouco mais essa história dos containers, tá? Por último, né, não é por último ainda, né, mas não menos importante nesse caso, qual que é o ecossistema dos containers? O Docker é o cara que mais popularizou a utilização dos containers e as suas ferramentas de construção e gerenciamento de imagens. Então, lembrando, o Docker não é apenas um runtime, inclusive ele usa caras por baixo dele, tá? Mas ele conseguiu gerar um bundle muito grande de ferramentas que conseguiu facilitar a nossa vida para gerar imagem, né?

**[05:04]** Baixar imagens, padrões de registros de imagem, a execução de container, gerenciamento de containers, a facilidade com rede. Ele tem ferramentas em volta dele, como o Docker Compose, que ajuda a gente a subir, levantar e gerenciar vários containers de uma vez e coisas do tipo. Já o Kubernetes, é importante você entender que existe uma diferença grande entre o Docker e o Kubernetes. Enquanto o Docker, ele apenas ajuda a gente a executar containers e também um monte de ferramenta para desenvolvedores, o Kubernetes ele já orquestra os containers em larga escala, automatizando a implantação, gerenciamento e escalonamento. O que significa é que quando eu quiser gerenciar mil containers de uma vez, dez mil containers de uma vez, eu não vou subir e executar um Docker Run ou ter um Docker Compose gigante, né?

**[06:01]** Eu também preciso ficar gerenciando rapidamente se esses containers estão subindo ou não, eu preciso ter gerenciamento de segredos, eu preciso conseguir pegar e gerar volumes persistentes, eu preciso fazer um monte de coisa, eu preciso subir mais réplicas, né? Pra que eu consiga escalar esses containers quando eu tô tendo mais acesso ou menos acesso, isso aí tem que rodar de forma completamente distribuída para não ficar dependendo apenas de uma máquina, então o Kubernetes, nesse caso, ele faz tudo isso, ele tem nós, ele trabalha em clusters, né? E ele também roda para executar um container, um container runtime, onde ele implementa a interface do OCI. Logo, eu posso rodar o Kubernetes com containers runtimes diferentes desde que eles implementem diretamente a especificação da OCI.

**[06:56]** Legal? Lembrando que existem também outros containers runtimes, como o Cryo, por exemplo, que é um projeto específico para o Kubernetes, e o Podbank, que é um concorrente mais diretão ali do Docker, principalmente, tá? E aqui, a gente tem novamente, né, que é um dos últimos pontos que a gente falou, que é a parte de sistemas de arquivos nos containers. A gente tem o TMPFS, né, que fornece um sistema de arquivos em memória para dados temporários, o PROC e o SISFS, que eles dão para a gente uma interface para a gente interagir com o kernel do sistema host, a gente consegue acessar os processos, a gente consegue ver devices, e a gente tem bastante informação sobre isso. Temos também o MQ, que nos ajuda para a comunicação IPC, Inter Process Communication, através de mensagens, num determinado padrão. E também nós temos o Debug FS, que a gente consegue debugar melhor o kernel e ter mais informações ainda do que o Proxy e o SysFS ele traz ali pra gente. Certo?

**[08:03]** Pessoal, esse é o resumo do que a gente viu nesse curso, tá? O último vídeo eu quero fazer algumas considerações finais pra você e eu acho que eu quero pontuar algumas coisas que vale a pena reforçar ou que eventualmente eu acabei não falando de uma forma tão expressiva pra vocês. Beleza? Então, vamos nessa.

---

← [Mais sobre sistema de arquivos](../m04-sistemas-de-arquivos/f404-m04-a04-mais-sobre-sistema-de-arquivos.md) · [Resumindo todo conteúdo do curso](../m04-sistemas-de-arquivos/f404-m04-a06-resumindo-todo-conteudo-do-curso.md) →
