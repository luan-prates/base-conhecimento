---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Finalizando as entidades"
aula: 3
titulo: "Validar a entidade de usuário"
duracao: "11:19"
status: transcrita
conteudo_id: 13453
video_id: "53fd040e-88aa-4ecd-8a86-ec092e73d3d2"
temas: []
---

# Validar a entidade de usuário

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Finalizando as entidades](f340-m11-finalizando-as-entidades.md)

← [Modelar a entidade de usuários](../m11-finalizando-as-entidades/f340-m11-a02-modelar-a-entidade-de-usuarios.md) · [Testar a entidade de usuário](../m11-finalizando-as-entidades/f340-m11-a04-testar-a-entidade-de-usuario.md) →

## Transcrição

**[00:00]** Continuando, o que a gente vai fazer agora? Vamos validar essa entidade e vamos validar também esse carinha também, o nosso Domain Validator, com esse novo teste que a gente fez. Essa entidade aqui, ela é entidade porque ela não é anêmica, ela tem comportamento, ou seja, ela tem validação, ela tem o update, onde a gente muda o estado dela, enfim, ela tá bem... é rica, isso é importante. Ela é sua entidade mesmo. Certo? Então vamos lá nos nossos testes, por aqui fica mais fácil também, a entidade de testes. A gente tem os nossos units, tem o nosso core, temos aqui o nosso plano, tá aqui ó, a mesma estrutura. Eu vou criar algo semelhante a isso. Então aqui dentro de unit, core, a gente vai criar um novo teste, entidade, user, então por que eu to falando da user, ou users, como você quiser chamar, tanto faz. Aqui, Domain, Entities, aqui o nosso UserTest, não esqueça o sufixo teste. Beleza? Posso fechar esse cara aqui, posso fechar esse aqui, vou deixar pra não esquecer de validar ele. Agora eu pego o nosso PlanTest, eu vou copiar tudo aqui e depois a gente vai movendo. Como a gente já fez isso muito bem explicado, agora a gente pode reduzir o que foi feito. Eu vou colocar user, eu vou fazer um A1, eu podia dar um replace em todos, mas vou fazer um A1 só pra gente ir validando aqui ó. Então new user, a gente passa o name, o last name, certo? Passa aqui o name John, bem padrão

**[01:49]** esse John Doe, ou posso passar o nome mesmo, Carlos Ferreira, e age aqui, perfeito? Vou colocar um A1 aqui, vou testar por enquanto apenas isso, pra gente ir validando um A1, quando tiver plano aqui, vou dar um replace, vai ter como fugir não, deixa eu ver aqui ó. E... Quando tiver plano, eu coloco Plan, quando tiver plano, eu coloco User, vou dar um contraste aqui e vou diferenciar maiúsculas com minúsculas.

**[02:46]** Quando tiver plano, eu coloco isso, quando tiver plano, eu coloco assim. Tá feito? Vamos lá. Deixa eu só remover esses outros Description aqui, que esses aí estão me incomodando bastante. E... Enfim, por enquanto deixei eles aqui, embora estão me incomodando, vou focar nesse aqui ó. Vou focar nesse primeiro, então passa aí os valores que a gente precisa passar pro User, pra cá o novo User, que é a nossa EntityUser, aí passa no nome, aí eu vou pegar o last name, pra verificar se esses valores não modificaram.

**[03:48]** E aqui por último, eu vou validar também a Age, pra verificar se tá ok, então a Age precisa ser 31. Beleza, o Age não pode ser NULL, o Age tem que ser String, o Name tem que ser String, o LastName tem que ser String, e o Age tem que ser Int. Vamos agora ver se é Int ou Integer. Integer. Certo, então vamos validar isso daqui. Pra rodar o teste, a gente vai usar um ComposerCheck, a gente criou esse Check aqui, que ele faz o Check pra rodar o Pint, e rodar todos os nossos testes, é como a gente setou aquele cara como ONU, vai rodar apenas ele.

**[04:37]** Veja que ele acolheu várias coisas que são importantes aqui pra gente, e o nosso teste passou. Então veja aqui, eu vou rodar apenas esse. Perfeito, é isso que a gente precisa. E ele inclusive passou o Pint ali. Vamos pro próximo aqui. É... Passar o ID, então tá aqui o ID, então a gente tá passando o ID dessa vez. Então passo o nome. NomeAge. Beleza, aí a gente valida o ID. Vou remover esse Only daqui. E passo ele pra cá. Roda aqui.

**[05:27]** Vai usar o Pint novamente, e nosso teste tá passando. Perfeito, então já tá ok. Ele tem que instalar um exception quando o nosso nome tiver menos de dois caracteres. Vou passar apenas esse daqui. Eu vou colocar um... Um, pra rodar apenas aqui. Certo? Vamos ver de novo. Não tá instalando exception, como tem que instalar? Como manda o figurino. O próximo aqui, no caso ele tá aparecendo pra desenhar. O próximo aqui, no caso ele tá aparecendo pra descrição.

**[06:14]** Ah tá, quando o nome tiver mais de 2,5 caracteres, perfeito. Aí eu podia testar pro nome, pro last name, por aí vai. Beleza. Então aqui se eu faço um Only novamente. Novamente deve passar. Passou. Muito bom. O próximo aqui, quando a description, no nosso caso vai ser o last name. Last name. Então a quantidade de minimo de caracteres é 3, se não me engano. 2. 2 caracteres. Perfeito. Passo nossos valores.

**[07:02]** Description tem que ter pelo menos... 2 caracteres. Eu passo um On. Vou conferir aqui a quantidade mínima. Que a gente não passou o valor de quantidade mínima. Se der Max Length, Min Length tem que ser 3. 3 caracteres. Então o texto aqui vai ser 3. Tem que ter pelo menos 3 caracteres. Então o erro, a mensagem em si vai estar diferente. Eu deixei com apenas 2, então vai dar erro. Vamos ver. Está passando. Muito bom. Vamos para o nosso próximo.

**[07:51]** Quando a description, no caso o nosso last name. E o nosso last name aqui. Eu vou passar aquele. Last name. Vai ter muitos caracteres para esclarecer essa exception aqui. Last name. Muito bom. A mensagem aqui eu não lembro de cabeça agora se vai passar ou não. Mas vamos ver se está aqui. Se eu colocar um On aqui. Um On aqui. Vamos ver. Talvez a mensagem vai estar diferente. A mensagem é 255.

**[08:38]** É o valor de full. Já está ótimo. Perfeito. Nossa entidade está redondinha. Está validando tudo. Tem que validar. Agora vamos ver o nosso update. Então a gente cria a nossa entidade. Nossa entidade aqui é bonitinha. Beleza? No update eu passo o nome para ser CarlosUpdate. Eu passo o nosso last name para ser FerreiraUpdate. Certo? E depois eu valido a questão da age.

**[09:23]** E pode validar a age. Então o name tem que ser agora CarlosUpdate. Aqui no caso é o last name. Tem que ser isso. No segundo caso eu vou atualizar apenas a idade também. Certo? Colocando aqui os valores originais novamente. Passar a idade para 32 anos. Beleza? Então aqui o nome agora tem que ser Carlos. Já atualizei outra vez. O last name tem que ser Ferreira.

**[10:17]** E a age tem que ser 32. Tem que ter sido atualizado. E aqui ainda vou validar também se não atualizou a age. Para ver se permaneceu a mesma age. Tem que ser 31. Vamos ver? Acabou no fim que eu não coloquei o ON. Aí rodou todos os testes. Então aqui eu coloco um ON. Vamos lá. CarlosUpdate. Aqui tem que ler updated. Botou um updated. Agora sim. Acho que vai passar a todos. Passou 7.

**[11:03]** Muito bonitinho. Então o nosso update ali funcionou. Maravilha. E essa aula aqui está ficando muito longa. Eu vou pausar ela aqui. E a gente continua na nossa próxima aula. Então é isso aí. E bora continuar.

---

← [Modelar a entidade de usuários](../m11-finalizando-as-entidades/f340-m11-a02-modelar-a-entidade-de-usuarios.md) · [Testar a entidade de usuário](../m11-finalizando-as-entidades/f340-m11-a04-testar-a-entidade-de-usuario.md) →
