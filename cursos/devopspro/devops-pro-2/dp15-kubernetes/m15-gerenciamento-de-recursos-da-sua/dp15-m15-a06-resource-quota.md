---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Gerenciamento de Recursos da sua Aplicação e dos Ambientes"
aula: 6
titulo: "Resource Quota"
duracao: "14:09"
status: transcrita
conteudo_id: 122
video_id: "73196e11-542f-4ed6-93af-ddc8b415bc3f"
temas: []
---

# Resource Quota

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Gerenciamento de Recursos da sua Aplicação e dos Ambientes](dp15-m15-gerenciamento-de-recursos-da-sua.md)

← [LimitRange](../m15-gerenciamento-de-recursos-da-sua/dp15-m15-a05-limitrange.md) · [Introdução](../m16-o-ciclo-de-vida-de-um-pod/dp15-m16-a01-introducao.md) →

## Transcrição

**[00:00]** Beleza, o Limit Range, ele me dá uma limitação, ele me dá uma proteção no processo de admissão a nível de pod, de container ou de volume. Como a gente viu lá que tem como definir esses três tipos. Mas, e o caso em que eu estou trabalhando com vários namespaces, separando o meu CRUSHED BRS em vários ambientes, e eu quero limitar os recursos a nível de namespace eu não quero simplesmente limitar só a nível de pod eu quero limitar também a nível de namespace esse namespace aqui ele pode consumir x de c, X de memória, tudo isso limitando a nível do namespace. Porque se eu limitar apenas um pod, beleza, eu estou limitando aquele pod.

**[00:52]** Mas dependendo da quantidade de réplicas que eu tiver de cada pod, eu também posso estourar a quantidade de recursos, ou melhor, roubar recursos de um ambiente para o outro. Então, isso daí não é legal, porque digamos que eu tô em um cluster Kubernetes que tem um ambiente de teste e de homologação, de desenvolvimento e de homologação. Cara, eu quero limitar os recursos de cada namespace para que, sei lá, o desenvolvedor está lá consumindo muito recurso no meu ambiente de desenvolvimento e começou a puxar recurso do meu ambiente de homologação. Isso não pode acontecer, porque a quantidade de recursos em cada namespace tem que estar muito bem definida, porque senão eu posso acabar roubando recurso de um ambiente para o outro isso não é legal então para isso eu vou utilizar um outro objeto no cluster kubernetes que é o resource cota com resource cota eu especifico para cada namespace quanto que vai ter de consumo nele. Então eu tenho aqui o meu deployment com o nginx, aquele padrãozão, vou aplicar esse cara, kubectl apply-f deployment-yaml, beleza, tá lá funcionando já, kubectl get pods tá lá criando sem problema mas eu consigo aqui ó

**[02:33]** criar uma porrada de réplicas kubectl deixa eu alterar aqui deixa eu colocar aqui réplicas, sei lá, 20 e aplicar aqui no meu cluster. mctl get pods. Olha lá, ele vai criar lá as minhas 20 réplicas. Por quê? Porque eu não estou limitando o recurso desse namespace. Então agora eu vou criar o resource quota para poder limitar o meu namespace. Vou criar aqui o meu objeto e aqui a estrutura mesma que a gente utiliza.

**[03:19]** API version. Kind. Resource quota. payvolution kind resource quota metadata vou colocar aqui o name compute resource e agora aqui eu vou botar o meu spec, a mesma estrutura payvirtual, kind, metadata e spec e agora eu vou colocar minha especificação eu vou definir que o meu request de cpu vai ser de 2 o meu request de memória vai ser de 4 gigas então eu vou ter aqui um mínimo de request eu posso definir como mínimo de request em cada pod ou melhor, eu posso definir que o total de valores definidos em resource de request no meu pod vai ser 2 CPU e 4 GB de memória então eu posso ter uma soma de resources mínimos no meu pod, nos meus containers, de 4 GB.

**[04:48]** E agora, então, eu vou colocar aqui o limit de CPU como 3. como opa 3 e aqui o meu limite de memória opa memory eu vou colocar aqui como 6 gigas colocar aqui cachos beleza então vamos lá estou definindo aqui que a soma de resources limit de containers nos meus pods vai ter que ser de 3. E aqui, no caso CPU e de memória, vai ser de 6.

**[05:36]** Vou aplicar esse cara, kubectl, apply, nosf, resource quota. Beleza. a pai é um exército e só se corta beleza o bict é e get pode ainda tem aqui porque eu apliquei isso depois mas vamos diminuir aqui a quantidade de réplicas dois eu vou aplicar cubctl apply-f deployment beleza lá alterou e yeti podes está terminando aqui ó tem dois rodando deixar encerrar encerrando vamos ver aqui tá já tem dois rodando agora deixa eu colocar aqui uma forma que ele vai bloquear eu coloquei o mínimo aqui dia dois e aqui eu botei no caso request como sem deixa eu alterar esse cara 200, que aí eu consigo botar aqui, eu vou conseguir colocar no máximo 10 deixa eu aplicar esse cara, beleza e agora eu vou fazer esse teste se eu colocar aqui 10, ele vai deixar por quê? porque está dentro ali da minha cota de recursos cubctl, get pods por quê Porque tá dentro ali da minha da minha cota de recursos o bictl jetpod a ver aqui um dois três quatro cinco seis sete oito nove dez beleza tá aqui no total de boa e vai aplicar uma boa porque o meu máximo aqui é dois e aqui no caso seria

**[07:28]** dois mil não dois é a mesma coisa que dois mil m e agora eu vou aumentar esse número vou botar aqui e é tipo pode falar e não deixa criar ainda tem aqui os meus 10 se eu dar uma olhada no meu réplica 7 e aqui eu tenho o número de quantidades desejadas quantidade de corrente e quanto tem então se eu olhar aqui describe replica set e olhar aqui ó ele diz ó não tô conseguindo aplicar por conta do limite então eu consigo limitar a quantidade de recursos do meu namespace se eu aumentar esse cara aqui para sei lá 3000 e aplicar ele vai deixar eu aplicar mais apliquei deixa eu aplicar novamente vamos dar uma olhada eu tenho que alterar aqui o valor deixa eu botar aqui 15 vou botar 16 só para ele tentar aplicar novamente e vai aumentar o número de pos cadê cadê aqui deixa eu deletar ele aqui, cpl, init, deployment, opa, Ah lá!

**[09:50]** Eu salvei? Meu mínimo... Ah rapaz! Deve ser aqui outra kubectl get replica set Deve estar batendo em alguma outra regra. vamos ver aqui kubectl describe replica sete vamos ver aqui limite de cpu limite de cpu a tá aqui ó meu limite também é a cadeira o papo meu limite de cpu a 3.000 eu tô botando aqui a troca o meu limite e também não vai deixar deixou aumentar que também cpu 6 só ficar agora beleza vou aplicar aqui pode ser que caia em alguma regra que Get pods Deixa eu Botar aqui 15 Configurou novamente Olha lá, já permitiu aumentar o número Então eu consigo limitar tanto o limite quanto o request.

**[11:29]** Mas eu também posso fazer o seguinte, eu posso limitar por quantidade de objetos. Quer ver? Eu tenho aqui 15 objetos, então ele está deixando eu rodar aqui 15 objetos. Mas se eu criar um outro resource quotaota deixa eu copiar aqui só para aproveitar a estrutura e colocar aqui o meu resource de objetos deixa eu botar aqui obj botar aqui obj e eu vou trocar esse cara aqui ao invés de colocar por recursos eu vou botar aqui ó pode vou falar eu só quero no máximo 12 pode nesse nem me fez vou aplicar e ctr oua a pai f o bj beleza pode estar funcionando porque eu acabei de fazer isso mas eu vou botar aqui ó 10 e vou aplicar apliquei aqui beleza tá matando aí os meus poses ok tem aqui 1 2 3 4 5 6, 9, 10 Agora eu vou aplicar aqui Kubectl Apply Anus F O deployment de novo

**[13:11]** Só que agora eu vou botar 15 novamente Aplico Get pods Olha lá, ele criou Só que ele só criou mais dois Vou vir aqui Kubectl get replica 7 olha lá meu design é 15 current é 12 e ready é 12 se eu pegar a descrição dele describe olha lá ele bate novamente na minha no meu resource quota. Ele diz, não posso criar mais porque excedeu o resource quota. Então assim eu consigo não só restringir a nível de pod, de container com o limit range, mas também consigo com o resource quota limitar a nível de namespace.

---

← [LimitRange](../m15-gerenciamento-de-recursos-da-sua/dp15-m15-a05-limitrange.md) · [Introdução](../m16-o-ciclo-de-vida-de-um-pod/dp15-m16-a01-introducao.md) →
