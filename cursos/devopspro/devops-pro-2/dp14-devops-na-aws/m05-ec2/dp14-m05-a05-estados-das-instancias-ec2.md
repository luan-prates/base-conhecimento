---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "EC2"
aula: 5
titulo: "Estados das Instâncias EC2"
duracao: "09:58"
status: transcrita
conteudo_id: 355
video_id: "e6c654f8-4059-4082-9a4d-775d628c86c2"
temas: []
---

# Estados das Instâncias EC2

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [EC2](dp14-m05-ec2.md)

← [Criando uma máquina Ubuntu](../m05-ec2/dp14-m05-a04-criando-uma-maquina-ubuntu.md) · [Introdução](../m06-vpc-e-redes/dp14-m06-a01-introducao.md) →

## Transcrição

**[00:00]** Então, agora, eu quero mostrar para você, a gente terminou aqui de criar as três máquinas, eu quero te mostrar agora o estado das instâncias. O que acontece? Todas essas instâncias, elas estão em execução, elas estão em running. Caso eu queira mudar aqui o estado, eu quero, sei lá, desligar uma máquina. Por que eu vou parar ali a minha máquina? Por que eu pararia uma máquina que está em execução? Porque quando a máquina é parada, ela não está em execução, a cobrança dela é mais barata. Por quê? Porque a AWS entende que esse recurso não está sendo consumido naquele momento e você vai pagar menos por isso você vai pagar o storage porque você precisa salvar ali o disco mas você não vai pagar o recurso computacional completo certo e para parar nossa máquina eu vou pegar aqui em casa eu vou pegar aqui a amazon linux e vou fazer aqui o uso do action ou melhor do instance state e vou fazer aqui o stop instance vem aqui faço o stop e vai começar a parar se eu vir aqui ó na minha máquina Amazon Linux e fazer o refresh ele não vai mais estar ali com o nginINX, por quê? Porque ele está parando, está em stopping na minha máquina, se eu fizer aqui um refresh, ele está em stopping ainda, certo? Está aqui parando ainda, aqui já não está mais respondendo, já está fora, se eu voltar aqui ele está em stop

**[01:45]** já parou se eu quiser voltar a máquina eu venho aqui em start instance se eu quiser vir aqui também na máquina Windows quiser por exemplo reiniciar ele posso fazer o reboot posso forçar aqui o meu reboot aí está aqui em running Se eu der um refresh Ele vai mudar aqui Cadê? Vem aqui, instancing state Dou um reboot Ele vai mudar aqui O estado É porque demora um pouquinho A máquina Windows Demora um pouquinho Mas aqui Eu botei ele para rodar novamente, o Amazon e o Ubuntu, ele vai estar aqui inicializando, deixa ele inicializar, cadê, eu posso fazer aqui em conjunto também ó, posso pegar vários aqui e mudar, ó. Dá um stop, reboot.

**[02:45]** Eu posso selecionar todos de uma vez só. Deixa só ele atualizar aqui. Inicializar todas as minhas máquinas. Vamos ver se ele já voltou aqui. Ubuntu. Não. Deixa eu atualizar aqui. Deixa ele atualizar aqui Deixa eu inicializar Aqui no caso já está rodando novamente Aqui está inicializando Vamos ver Ah lá, já passou aqui O Ubuntu já está de volta Se eu atualizar Daqui a pouquinho ele volta aqui com o serviço também do Nginx. Cadê?

**[03:33]** Será que o Amazon também foi? Vamos ver. Deixa eu ver aqui. Vamos ver. Está aqui rodando aqui ainda. deixa eu ver aqui vamos ver está aqui rodando aqui ainda aqui também deixa eu atualizar aqui o Amazon Linux ainda está rodando deixa eu executar aqui também na máquina de graça se eu consigo conectar e conectar por aqui pelo web Aí inicializou, mas ele... Deixa eu ver se agora que ele foi.

**[04:26]** Não. Deixa eu ver aqui. System. CTL. Status. Nginx. Ah, provavelmente o que aconteceu aqui? Deixa eu dar uma olhada. Ah, o que deve ter acontecido aqui que acontece como eu parei a máquina até um ponto muito importante a detalhes pequenos detalhes pequenos de nós dois aqui que acontece como eu parei a instância do EC2, o que aconteceu aqui? O IP público da minha máquina foi trocado e o domínio também.

**[05:16]** Porque o domínio é baseado aqui no endereço público IP. Então, ele realmente não ia funcionar. Porque o domínio mudou, ó 34, 229 1563, aqui ó tá diferente, esse é o ponto, esse é o detalhe se eu pegar aqui agora o novo e o rodar aqui, ó, tá funcionando certo? Então foi uma falha minha aqui, porque eu não me atentei ao IPv4 que mudou. Tem como deixar fixo? Tem. Tem como deixar fixo utilizando o IP elástico. Mas aqui no caso eu não vou utilizar. Por quê? Porque quando eu reservo um IP, eu tenho uma cobrança direta para isso. Então aqui no caso não tem problema, eu não vou trabalhar aqui com o IP fixo, eu não vinculei o IP elástico direto aqui, então não tem problema.

**[06:17]** Mas se atenta a isso quando você para a máquina. É diferente do reboot. Quando você dá um reboot na máquina, isso não acontece. Ele não vai trocar o IP. Eu vou pegar aqui o Ubuntu e vou fazer um reboot. Eu vou pegar aqui o Instance State e vou dar um reboot. Se eu der um reboot, ele não vai mudar aqui o IP. Deixa eu dar um refresh aqui. Cadê a instância? Ah lá, tanto que ele está como running ainda. Eu fiz o reboot. Beleza, o IP não mudou. Certo? Está aqui, deixa eu ver aqui no instance. Não vai ter alteração em relação a isso.

**[07:04]** Beleza? Então é importante se atentar a esse ponto. Aqui o IP público mudou também da máquina com o Amazon Linux. Deixa eu ver aqui se ele vai mudar. Aqui no caso o Amazon Linux não foi. Deixa eu conectar aqui. Ver aqui o servi Linux. Ele não foi, deixa eu conectar aqui, ver aqui o serviço beleza, deixa eu botar aqui, Systemctl start nginx. Opa! Ah, tem que entrar como root. Como tem que executar aqui sudo.

**[07:49]** Systemctl start Nginx. Beleza. Vou rodar aqui. Olha lá, o Nginx rodando. Beleza? Então, se atentem a isso. Quando você para uma instância, ele troca o IP público. Agora, eu vou fazer o seguinte. Eu vou vir aqui, vou selecionar todos esses caras e eu vou terminar a instância. Eu vou terminar todas as instâncias que eu criei. E aí, o que eu estou fazendo? Eu estou desligando, estou parando e estou eliminando todas essas máquinas. Então, o que estava no storage não está mais, eu estou perdendo todos os dados dessa máquina. Eu estou realmente falando, olha, não preciso mais cobrado pelo que está sendo utilizado Porque esses serviços estão sendo eliminados E se você olhar aqui, vou só vir aqui em Virginia, vou mudar para Ohio Você vai ver que essas máquinas não vão aparecer na listagem Porque eu estou mudando a localização.

**[09:06]** Então, se atenta sempre a isso, em qual localização você está trabalhando. E aí, agora eu terminei de rodar as minhas instâncias na EC2. A partir desse momento, quando as minhas instâncias estão em Terminated, elas não estão sendo mais cobradas, eu já eliminei as minhas instâncias estão em Terminated, elas não estão sendo mais cobradas. Eu já eliminei as minhas máquinas. Depois de um tempo, eles vão sumir daqui. Beleza? Certo? Então, agora, você já entendeu como trabalhar com as instâncias EC2 na AWS. Viu como criar máquinas virtuais na AWS. E o próximo passo que a gente vai ver na próxima aula é como trabalhar com redes na AWS e trabalhar com as EC2 também combinadas na rede da AWS utilizando VP6 e subnets.

---

← [Criando uma máquina Ubuntu](../m05-ec2/dp14-m05-a04-criando-uma-maquina-ubuntu.md) · [Introdução](../m06-vpc-e-redes/dp14-m06-a01-introducao.md) →
