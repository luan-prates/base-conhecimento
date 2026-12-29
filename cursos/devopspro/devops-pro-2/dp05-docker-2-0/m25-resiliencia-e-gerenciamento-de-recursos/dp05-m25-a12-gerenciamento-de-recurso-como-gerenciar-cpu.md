---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Resiliência e Gerenciamento de Recursos"
aula: 12
titulo: "Gerenciamento de Recurso - Como gerenciar CPU"
duracao: "07:22"
status: transcrita
conteudo_id: 587
video_id: "d78d30be-1660-4304-af73-6182bef9c5c3"
temas: []
---

# Gerenciamento de Recurso - Como gerenciar CPU

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Resiliência e Gerenciamento de Recursos](dp05-m25-resiliencia-e-gerenciamento-de-recursos.md)

← [Gerenciamento de Recurso - Introdução](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a11-gerenciamento-de-recurso-introducao.md) · [Gerenciamento de Recurso - Gerenciamento de CPU na Prática](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a13-gerenciamento-de-recurso-gerenciamento-de-cpu-na.md) →

## Transcrição

**[00:00]** Vamos começar aqui por CPU. Por padrão, se eu executar um container ou vários containers no meu ambiente, ele vai ter acesso a todas as CPUs da minha máquina, do meu ambiente. Ou seja, se eu criar vários containers, vai acessar ali todo o recurso de processamento do meu notebook, do meu servidor, do meu desktop, enfim. Então a gente tem que começar pensando em como limitar a CPU para cada container. Mas antes, você tem que entender como funciona a distribuição de CPU em processos. Isso é um conceito que a gente vê lá quando a gente estuda sistemas operacionais, aquele livro maravilhoso do Tannenbaum e tal. Então, eu vou revisar aqui um pouquinho com você esse conceito, porque é muito importante, se você desenvolve software se você cuida de sistemas e não sabe como funciona essa distribuição de cpu entre os processos cara isso pode fazer toda a diferença para você se diferenciar como profissional que sabe utilizar os recursos corretamente de um software. Então, vamos compartilhar aqui.

**[01:06]** E eu tenho um componente dentro do meu sistema operacional que é responsável por pegar um processo e permitir que ele utilize recursos de CPU, recurso computacional. E esse cara é o scheduler. Ele é um processo do sistema operacional que vai fazer esse gerenciamento certo mas antes eu vou levar aqui em consideração o seguinte eu vou pensar aqui primeiro no ambiente que eu só tenho uma CPU só tem uma máquina melhor só tem um processador aqui ele só tem um core e é isso que eu tenho tá eu não tenho aí é múltiplos cores nada disso eu tenho só uma CPU aqui no meu ambiente tá nada mais que isso e eu ao mesmo tempo eu tenho vários processos né eu tenho aqui processo eu vou botar aqui proc 1, e aí eu tenho aqui também PROC 2, e por aí vai.

**[02:07]** Esses caras, eles vão ficar aqui numa fila, para utilizarem recursos de CPU e processar as instruções de código que eles têm para processar, né? Porque, afinal, cada um deles tem ali as suas instruções para serem processadas e eles precisam de CPU para isso. E quem vai fazer esse gerenciamento, de quem vai utilizar o recurso de CPU naquele momento, é o cara chamado aqui Scheduler, certo? E esse carinha, se não me engano é um L só, mas esse carinha, se não me engano é um L só, mas esse carinha ele vai pegar o processo e vai colocar ali para ele momentaneamente utilizar que a gente chama de Quantum. Esse período, um quantum é o tempo em que um processo utiliza o recurso de CPU. E aí, cara, a gente tem diversos algoritmos, diversas formas de distribuir esse processo aqui na CPU, certo?

**[03:25]** Hoje, o Linux utiliza um algoritmo que é chamado de Computele Fair Scheduler, certo? O que é esse cara? Aqui, traduzindo, é Scheduler completamente justo, agendamento completamente justo. Então, o que ele faz aqui nesse algoritmo? Ele tenta equilibrar de uma maneira justa o uso de CPU para cada processo. E aí, o que vai acontecer aqui? Baseado no peso daquele processo na importância que ele processo tempo sistema e também a quantidade de tempo que ele precisa para executar a instrução o esquerdula ele vai eleger aí quem vai consumir aqui a cpu e é claro cada um vai ter ali um tempoado, um quanto de tempo, para poder utilizar esse recurso de CPU.

**[04:28]** Ah, mas aqui, por exemplo, o processo 1, ele precisa de, sei lá, dois ciclos para resolver a instrução. E ele só tem direito a um ciclo nesse momento. O que vai acontecer? Ele vai utilizar um ciclo, vai processar a informação. Quando terminar esse período, ele vai processar a informação, quando terminar esse período ele vai voltar para a memória, vai guardar o ponto de parada dele de processamento e aí o processamento, o recurso de CPU, ele vai para o processo seguinte. Se você reparar, esse processo aqui né essa troca de processos que vão utilizar o recurso de cpu elas não acontecem paralelamente elas vão acontecendo sequencialmente então o consumo de cpu é feito de forma concorrente eu tenho concorrência na hora de utilizar o meu recurso aqui de CPU. Faltou aqui até o acento.

**[05:29]** Mas esse processo, essa troca de processo de recursos computacionais que cada processo vai utilizar naquele momento acontece tão rápido que parece pra gente que tudo está acontecendo ao mesmo tempo, que está tudo acontecendo de forma paralela. E só vai realmente, de fato, acontecer de forma paralela quando eu tenho mais de uma CPU ou mais de um core. Então, por isso que há máquinas que possuem um número maior de núcleos, de cores, ele consegue ter um desempenho maior às vezes até com menos poder de processamento em cada cor porque tem consegue paralelizar ele consegue pegar aqui dois processos ao invés de um e colocar ali para utilizar o recurso computacional e processar aqui as informações certo então o peso ea prioridade é aqui de cada processo conta na hora de eleger o processo que vai utilizar o recurso de cpu e eu tenho também o período de cada ciclo que no caso vai ser aqui o quanto e no doc a gente consegue gerenciar tanto o peso a quantidade de tempo que cada processo vai ter ali pra utilizar um processador o ciclo e aí com isso eu consigo limitar recursos de cpu de cada container e isso é claro é feito por debaixo dos panos pelos e grupos que, que é o que a gente viu lá atrás, quando a gente começou a entender esse lance de container, namespace, cgroups,

**[07:10]** tudo isso por debaixo dos panos acontece no cgroups. Mas é claro que o Docker cria uma camada de abstração e facilita a configuração. E a gente vai ver como fazer isso agora.

---

← [Gerenciamento de Recurso - Introdução](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a11-gerenciamento-de-recurso-introducao.md) · [Gerenciamento de Recurso - Gerenciamento de CPU na Prática](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a13-gerenciamento-de-recurso-gerenciamento-de-cpu-na.md) →
