---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Notification Pattern"
aula: 10
titulo: "Definindo padrões de validação de forma desacoplada"
duracao: "05:58"
status: transcrita
conteudo_id: 8365
video_id: "41de792e-2f68-4c04-adc9-544af0e49579"
temas: []
---

# Definindo padrões de validação de forma desacoplada

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Notification Pattern](f338-m21-notification-pattern.md)

← [Acoplamento no domínio](../m21-notification-pattern/f338-m21-a09-acoplamento-no-dominio.md) · [Criando factory de validação de entidade](../m21-notification-pattern/f338-m21-a11-criando-factory-de-validacao-de-entidade.md) →

## Transcrição

**[00:00]** Então agora a gente vai trabalhar com a nossa validação mais avançada. Então a primeira coisa que a gente tem que fazer é pensar justamente em trabalhar com abstração, não com implementação. Então quando eu digo isso, a gente tem uma interface e sempre eu vou utilizar essa interface. E a grande estratégia é justamente isso, eu crio esse desacoplamento onde eu posso a qualquer momento trocar minha validação, seja validação do Largo, utilizo outra solução de validação, outro package e continua funcionando da mesma forma. E outro ponto interessante também, por isso que eu já mostrei o Notification Pattern nas aulas anteriores, que a gente vai utilizar justamente esse padrão e trabalhar com a notificação utilizando, ou seja, trabalhar com a validação utilizando o Notification Pattern. Então a primeira coisa que a gente tem que fazer, vamos vir aqui dentro do nosso projeto, dentro de Source, dentro de Core, aqui eu vou simplesmente por enquanto definir a estrutura como vai ficar, vamos ficar dentro de Domain, aqui dentro de Domain a gente já tem o nosso Validation, que por enquanto é apenas o nosso Domain Validation, eu vou criar uma nova classe chamada, por exemplo, Validator Interface, então eu sempre vou trabalhar com essa interface, eu vou definir o nome especial, e o que a gente vai ter nessa interface aqui, eu vou definir que quem implementar essa interface precisa ter um método público, public, public,

**[01:41]** function, validate, e neste validate a gente vai ter a solução para a validação, a validação real, a validação final que vai ter, definir também que o retorno é void, e o que eu vou receber para me validar, ou seja, eu preciso receber os dados que eu tenho que validar, então o que eu vou validar? A minha entidade. Então, eu poderia passar aqui um vídeo, que é justamente a nossa entidade, mas perceba que está errado, lembra aquela estratégia que eu já fiz, que a gente fez aqui, onde eles têm de uma entidade, uma entidade genérica, aqui está o grande segredo, ao invés de injetar um vídeo específico, já que eu vou utilizar esse mesmo recurso para vários outros, ou seja, posso utilizar para validação de vídeo, para categoria, etc, logo eu passo algo que é genérico, que é a nossa entidade, Entity, agora sim.

**[02:35]** Então com isso eu também obrigo toda classe que for utilizar o nosso validation, dessa forma como nós estamos trabalhando aqui, utilizando o expression path, etc, sempre estenda do nosso Entity. Então pronto, a assinatura da nossa interface está feita. Não sei por que está errado. Coloquei class interface, interface, agora sim. A interface está criada, e agora a gente pode fazer a nossa implementação real. Então para a implementação real, vem aqui e cria um novo arquivo, que vai ser a validação em si, aí aqui você pode colocar o nome de, por exemplo, validation, ou melhor, você coloca o nome do recurso, ou seja, qual o recurso que eu vou validar agora, agora a validação real, você tem que ser bem nítido, bem claro, esta é a validação de vídeo, então vou validar o vídeo, aqui agora a gente coloca o recurso que eu estou utilizando, por exemplo, se eu estivesse utilizando o package, validator, valid, qsp.to, eu coloco o nome do recurso, você pode ser bem nítido para indicar o recurso que você está utilizando, no final coloca aqui o validation, pronto e pega a pé.

**[03:51]** No caso aqui, como é uma validação do próprio larval, eu vou colocar video larval validation, indicar aqui as validações do larval. Beleza? Vou fazer a implementação deste caso. Name space to key, atlas agora vai ser video larval validation, vou pegar o nome do arquivo para testar este aqui, e ele vai implementar, implement a interface que é justamente a validation interface. Eu preciso implementar o método, e aqui dentro eu passo a validação utilizando os próprios recursos do larval.

**[04:37]** E eu não sei se você já conseguiu pegar a ideia aqui, basicamente agora a gente tem tudo o que precisa para fazer a validação manual, ou seja, fazer a nossa validação mais complexa. Então agora aqui, neste cara aqui, eu posso utilizar sim, recursos do larval, package ou o que eu quiser, então eu posso utilizar aqui agora, e eu já tenho minha entidade, então eu vou receber através deste validate, a minha própria entidade. Então como eu tenho minha entidade, então se você olhar aqui como a gente está na entidade, então se eu fizer entity, a gente tem aqui o notification, lembra que lá na entidade em si, lá no construtor dela, ela tem este notification, então se eu fizer entity notification, eu já tenho o nosso notification partner aqui, para a gente conseguir trabalhar com ele.

**[05:22]** Então toda a mágica já está aqui, eu passo o notification, add errors, e aqui eu incremento todos os erros. E no final das contas, eu já tenho lá o nosso notification dessa entidade, ou seja, todos os erros que a gente já validou aqui. Então eu não estouro um exception, este é um ponto bem importante também, eu não vou estourar exception neste momento, eu simplesmente vou pegar todos os erros de validação, que é a nossa validação que quer pegar, e encadei-los aqui no nosso add errors. Só isso e nada mais. Então a nossa mágica aqui para fazer as validações já está pronta. Conferei aqui os nomes, está tudo certinho, e está bem encaminhado.

---

← [Acoplamento no domínio](../m21-notification-pattern/f338-m21-a09-acoplamento-no-dominio.md) · [Criando factory de validação de entidade](../m21-notification-pattern/f338-m21-a11-criando-factory-de-validacao-de-entidade.md) →
