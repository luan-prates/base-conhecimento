---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Observabilidade com Elastic Stack"
modulo: "Visualizations e Alerting"
aula: 11
titulo: "Bônus Trial License"
duracao: "04:21"
status: transcrita
conteudo_id: 1550
video_id: "1bb361e3-240f-4400-99a4-f648990401fd"
temas: []
---

# Bônus Trial License

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Observabilidade com Elastic Stack](../dp23-observabilidade-com-elastic-stack.md) › [Visualizations e Alerting](dp23-m07-visualizations-e-alerting.md)

← [Stack Monitoring](../m07-visualizations-e-alerting/dp23-m07-a10-stack-monitoring.md)

## Transcrição

**[00:02]** Fala pessoal, bem-vindos a mais uma aula e nesta aula será a nossa aula bônus, onde nós explicaremos como a gente pode aplicar a nossa licença Free Trial aqui no nosso ECK, para que, caso nós quiséssemos explorar algumas funcionalidades que só são permitidas com assinatura, que a gente pudesse ter uma visibilidade maior sobre elas e poder testá-las aqui no nosso ambiente, tá bom? Então, vamos lá, aqui tem uma documentação que é Manage Your License em Elastic Cloud on Kubernetes, tá bom? E aqui... ele mostra exatamente como a gente pode fazer o start de uma licença trial. Então, basicamente, é um manifesto que a gente tem que aplicar no nosso ambiente, que ele vai ser aplicado a nível do operator. Então, se a gente copiar esse código aqui, então, se a gente copiar esse código aqui, a gente pode vir aqui no nosso ambiente e executá-lo.

**[00:55]** Perfeito, ele foi criado. Só para ter como referência, eu também vou adicionar esse arquivo aqui, tá bom? ECK, TrialLicense.yml e vou adicionar esse conteúdo aqui. Legal. Feito isso, olha que interessante. Se a gente voltar aqui no nosso ambiente e der um refresh aqui na nossa aba, já vamos ver várias outras opções que não tinham antes, como Logstash Pipelines apareceu aqui, Anomaly Detection, DataFrame, várias features aqui voltadas a Machine Learning, várias features voltadas a AI, tá bom? Então, se a gente for aqui nas nossas Rules, por exemplo, nossos connectors, perdão. Na qual a gente só tinha algumas opções de connector, agora a gente tem todas as opções disponíveis para uso.

**[01:51]** Então, só para deixar claro, com esse approach que aplicar na licença free trial, você é livre para explorar várias outras funcionalidades que o Elastic Stack pode te oferecer. De novo, o intuito desse curso foi mostrar todas as funcionalidades utilizando o Elastic Stack Open Source, utilizando a versão básica do ECK, que não precisa de custo algum. Porém, agora, com esse método, você pode explorar a Elastic Stack conforme você quiser. Então, a gente tem detecção utilizando Machine Learning de anomalias para aplicações de APM, então, você não precisa necessariamente ter thresholds pré-definidos. O Elastic Stack consegue criar um modelo de Machine Learning para detectar anomalias de forma automática nos seus serviços e fazer alguns alertas em cima dessas detecções automáticas.

**[02:42]** Então aqui a gente pode ter diversos conectores agora, a gente pode utilizar Machine Learning para diversas outras funcionalidades, então ela consegue identificar, por exemplo, outliers. Caso o seu host estivesse se comportando com alto uso de CPU, não necessariamente ele precisa bater o seu threshold pré-definido de 90%. Se ele saiu de um uso, às vezes, de 20% para 70%, Já pode identificar que alguma coisa pode estar errada. Então, Algumas vezes, ele já te alertaria nesse tipo de situação de forma proativa, Para que você não esperasse ter algum impacto real No seu ambiente antes de tomar uma ação. Da mesma forma, isso é válido para a questão de APM. Então, a latência está batendo... 600 milissegundos, Mas a minha aplicação normalmente tende a responder apenas em 100 milissegundos. E o meu threshold, Eu tenho um alerta definido, mas ele está com, por exemplo, Um segundo pré-definido. Então, não chegou a bater lá, Mas já teve um comportamento seis vezes maior do que o normal.

**[03:39]** Então, nesse tipo de situação, A gente poderia ter uma feature utilizando machine learning, Uma rule utilizando machine learning, para identificar esse evento. Identificar esse outlier e mandar uma notificação para você, Por exemplo, via e-mail. Então, Tem várias funcionalidades aqui que são muito úteis. Vocês podem criar aqui agents, AI agents utilizando o Elastic Stack, tá bom? AI Assistants. Então, Tem várias features que são bem interessantes e eu recomendo vocês explorarem. Tá bom, pessoal? Com esse bônus, eu encerro aqui esse curso. Espero que todos tenham aproveitado muito bem e... Desejo um forte abraço a todos. Tchau, tchau.

---

← [Stack Monitoring](../m07-visualizations-e-alerting/dp23-m07-a10-stack-monitoring.md)
