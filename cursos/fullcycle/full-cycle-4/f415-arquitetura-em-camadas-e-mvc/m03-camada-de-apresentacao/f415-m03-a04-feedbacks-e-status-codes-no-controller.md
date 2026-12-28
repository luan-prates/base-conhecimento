---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Arquitetura em camadas e MVC"
modulo: "Camada de Apresentação"
aula: 4
titulo: "Feedbacks e Status Codes no Controller"
duracao: "04:55"
status: transcrita
conteudo_id: 16017
video_id: "d4e1763c-8592-464a-85bf-ee13afa69c04"
temas: []
---

# Feedbacks e Status Codes no Controller

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Arquitetura em camadas e MVC](../f415-arquitetura-em-camadas-e-mvc.md) › [Camada de Apresentação](f415-m03-camada-de-apresentacao.md)

← [Do Caos à Organização Reescrevendo o controller](../m03-camada-de-apresentacao/f415-m03-a03-do-caos-a-organizacao-reescrevendo-o-controller.md) · [Tratando Exceções com Elegância Centralizando Erros no Controller](../m03-camada-de-apresentacao/f415-m03-a05-tratando-excecoes-com-elegancia-centralizando.md) →

## Transcrição

**[00:00]** E aí pessoal, hoje a gente vai dar continuidade na utilização aqui do nosso controller e a gente vai basicamente utilizar mais da nossa pasta shared que a gente criou no nosso último vídeo porque a gente precisa criar algo para poder compartilhar e manter uma resposta padrão para o nosso usuário não dá para a gente poder retornar um dado x para uma rota e um dado y para outra rota e não ter um padrão de resposta então é legal, por exemplo, como a gente criou no erro, a gente tem sempre um campo message para poder definir qual é a mensagem de erro. É legal a gente também ter para respostas, para respostas de sucesso e assim por diante, caso a gente queira padronizar de alguma forma. Então aqui dentro de shared a gente vai criar um outro arquivo aqui, beleza? A gente vai criar de helpers aqui por exemplo pode ser helpers pode criar algum outro nome se você preferir a gente vai criar de response success tá então response success e a gente vai criar um outro arquivinho aqui também e a gente vai chamar de response error beleza por response success a gente vai importar response como a gente já vem utilizando né então a gente vai importar aqui o response de express, que é o que a gente vem utilizando mesmo. Então aqui a gente vai criar um export function e a gente vai colocar o response server, beleza? A gente vai colocar request, que vai ser de request, beleza? A gente vai colocar a mensagem que vai ser do tipo string.

**[01:17]** A gente vai colocar um status que ele vai ter um valor default de 400 caso não for enviado. E aí a gente vai dar um return res. Status. Colocar o status que foi recebido. Na verdade aqui é res. Coloquei request. E aí aqui dentro a gente vai colocar. Aqui é response. Estou colocando tudo ao contrário de request. E a gente vai colocar aqui. Success false. Por exemplo. Caso você queira colocar um novo campo. Indicando o sucesso ou não dentro do JSON. E a gente vai colocar message, beleza? A gente vai colocar aqui a mensagem que foi recebida. Eu vou copiar isso daqui e a gente vai colocar também no sucesso, que vai ser bem parecido. Aqui vai ser response success, beleza? Aqui a gente vai colocar success true. A gente vai colocar a mensagem. E a gente vai colocar data, que a gente vai receber também, porque a gente vai ter que mandar aqui data do tipo N, beleza? Para a gente poder retornar aqui o dado que foi recebido.

**[02:09]** E aqui a mensagem. Aqui a mensagem eu vou colocar um padrão de sucesso, por exemplo, ou então você pode colocar sucesso ou ok, alguma coisa do tipo. Eu vou colocar aqui sucesso em português mesmo, como a gente colocou as mensagens em português. E o status tem que ser 200 por padrão se acaso não for enviado. Beleza, temos aqui o nosso helpers que a gente utilizou, beleza? Agora a gente vai vir aqui no nosso controller e a gente vai colocar ao invés de a gente fazer isso daqui, a gente vai colocar um return response success que a gente acabou de criar a gente vai colocar aqui dentro o res, a gente vai colocar aqui eu vou chamar esse cara de company Para ficar mais claro O que ele está querendo dizer Então o response success vai receber O response, o data, a mensagem E o status Então a gente vai colocar aqui o response O data, que no caso é o company E aqui a gente vai colocar o status 201 Aqui a gente vai colocar a mensagem Empresa criada com sucesso E a gente vai criar o status code Aqui vai ser 201 de created Já que a gente está criando E agora a gente vai trocar aqui esse cara A gente vai colocar const status E a gente vai colocar error.status Ou 500 Caso a gente não receba essa mensagem A gente vai colocar const message aqui Vai colocar const message Vai colocar error.message Ou então a gente vai colocar com os message aqui eu colocar com os message vai colocar erro.

**[03:26]** message ou então a gente vai colocar erro interno no servidor tá isso aqui eu tô colocando o erro em português aí você pode colocar em inglês também e a gente vai dar um return response né E aí aqui dentro a gente vai colocar os valores responde que a gente recebeu ali em cima, a mensagem que a gente acabou de criar e o status code aqui que a gente já pegou com a mensagem, beleza? Então aqui a gente padronizou ainda mais todas as nossas respostas de sucesso vão ter aqui o response success no nosso código também, beleza? Então é basicamente isso que a gente vai fazer aqui nesse vídeo. É basicamente padronizando mais coisas aqui dentro do nosso código. Aqui a gente está padronizando as mensagens de erro e mensagens de sucesso. Para que todos os lados do nosso código retornem a mesma coisa.

**[04:13]** E só mude o retorno em si. Porque aqui no success ele vai ter o data que vai ser um pouco diferente. E aí a gente coloca ele de uma forma padrão para o restante. Se vocês quiserem colocar também Created Edge, por exemplo, que talvez tenha aqui dentro, ou dados como Trace ID, pode ser alguma informação que você pode tirar do header e colocar aqui se você quiser. Informações de trace, informações gerais da sua empresa ou algo do tipo pode ser padronizado aqui junto, beleza? Então, essa foi a aula. A gente vai ver na próxima aula mais padrões e depois vamos criar outros controllers para terminar aqui a parte de controllers da nossa aplicação, beleza? Então, vejo vocês na próxima aula.

---

← [Do Caos à Organização Reescrevendo o controller](../m03-camada-de-apresentacao/f415-m03-a03-do-caos-a-organizacao-reescrevendo-o-controller.md) · [Tratando Exceções com Elegância Centralizando Erros no Controller](../m03-camada-de-apresentacao/f415-m03-a05-tratando-excecoes-com-elegancia-centralizando.md) →
