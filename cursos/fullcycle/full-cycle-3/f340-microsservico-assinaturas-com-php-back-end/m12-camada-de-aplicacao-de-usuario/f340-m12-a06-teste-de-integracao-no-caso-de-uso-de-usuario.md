---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Aplicação de Usuário"
aula: 6
titulo: "Teste de integração no caso de uso de usuário"
duracao: "11:21"
status: transcrita
conteudo_id: 13479
video_id: "f37234e5-80dd-474b-93b0-8aeddc6072af"
temas: []
---

# Teste de integração no caso de uso de usuário

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Aplicação de Usuário](f340-m12-camada-de-aplicacao-de-usuario.md)

← [Implementar repositório de usuário](../m12-camada-de-aplicacao-de-usuario/f340-m12-a05-implementar-repositorio-de-usuario.md) · [Finalizado os testes de integração no caso de uso de usuário](../m12-camada-de-aplicacao-de-usuario/f340-m12-a07-finalizado-os-testes-de-integracao-no-caso-de-uso.md) →

## Transcrição

**[00:00]** Agora a gente vai criar nossos testes. Eu posso criar o teste Unity, conforme a gente fez no plano. Eu acho que não precisa ser tão detalhista a partir de agora, nem forçar muito a questão TDD, nada do tipo. Poderia. Se você quiser seguir nessa linha, eu acho super válido, para um projeto real, super vale a pena. Quanto mais testes, melhor. Embora nem sempre é possível passar essa visão para as lideranças técnicas, eles não entendem que quando você faz mais testes, demora mais o prazo, obviamente. Mas, por outro lado também, você não deixa adepto ao técnico. Quanto mais testes, mais cobertura, melhor. Então, no mínimo, você tem que ter um teste de integração e um teste de engine muito bem feito. É o que a gente vai focar agora. Então, vamos lá.

**[00:48]** A gente vai continuar aqui. Eu tenho que criar uma Vector. Eu tenho que criar uma Vector para o endereço. Eu tenho que criar uma Vector para o User. O User, na realidade, já existe. Então, vou fatorar ela. Vamos criar aqui o nosso Vector de endereço. Feito. Errado ou não, a gente já valida. O nosso User, eu tenho que fatorar ele, porque ele não tem nada disso aqui. Então, a gente tem o Name.

**[01:33]** A gente vai botar. Tenho o LastName. Tenho o Age. Tenho o tipo. E ele persiste no e-mail. Então, o tipo e o documento. Documento, eu posso pegar aquele gerador de documento também, se eu quiser. Colocar um documento aqui. Vou pegar aqui um documento fake. Vector.cpf Aqui no 4Devs.

**[02:30]** Tem isso. Criei aqui. Coloco um documento. Vamos definir um documento como único, então está tranquilo. Se ele estivesse definido como único, aí eu teria problemas. Certo. Documento. Faltou alguma coisa? Não. Aqui é o nosso User. No modo User. Nome. LastName. Age. Type. Agers. Esse ID aqui, eu vou precisar passar ele, porque se eu não estivesse passando o ID para cá, eu teria que utilizar o ID.

**[03:19]** Tem essa creation aqui que faz isso para a gente. Mas, não é o nosso caso. Não é a nossa realidade. Vou mostrar aqui. Eu vou ter que gerar esse ID. Vou passar aqui um ID. Fake ID. Perfeito. Então, as Vectors estão criadas. Com essas Vectors agora, a gente vai conseguir testar. Vamos lá. Vou quitar isso aqui. Então, vamos criar o nosso teste.

**[04:05]** Poderia utilizar a CLI para criar o teste, mas, personalmente, prefiro criar aqui manualmente por enquanto. Então, a gente está testando o Core. Aliás, vamos testar aqui o repositório. Não vou testar o repositório. Vou testar ali o nosso User Case, que indiretamente testa o repositório. Vamos lá. E, no final, é isso.

**[04:59]** Maravilha. Então, vamos testar. Teste. Vou dar um desconto para ele. Sub. Create. View User. Vamos pegar o nosso User Case. Primeiramente. User Case. Recebe new. Create. View User. User Case. O que a gente passa? Eu passaria o nosso repositório, mas eu posso utilizar aqui. Vou dar um teste de integração.

**[05:45]** Vou usar o app. Ele já cria esse cara para mim. E já passa o bind. O bind tem o nosso User Case. User Case. O que eu tenho que chamar aqui? O método execute. O que o nosso método execute eu tenho que passar? O método execute eu tenho que passar. Eu tenho que passar o nosso createUserCaseGTO. View. CreateUserCaseGTO. Então. Eu tenho que passar. Name. LastName. Age.

**[06:31]** Endereço. E um tipo. O endereço agora que é um. New. Address. A gente passa o city. City. Passei. Certo. E aqui no tipo eu vou passar um cpf. New. Cpf. Cpf é válido. O meu cpf que eu criei. Vou colocar aqui só para não ter erro. Se eu passar um cpf inválido ele vai luspir ali para mim. Com certeza que eu estou passando um cpf inválido. Cpf é válido. Pega aqui o nosso response.

**[07:21]** Depois eu valido esse response. Mas por hora eu posso aquele. Eu vou fazer aqui um. Verificar se ele tornou o nosso output true. Beleza. Praticamente eu prefiro fazer assim. Posição. Vou fazer melhor esse teste aqui. Vou explorar mais aqui. Expect. Espero que esse response. Seja uma interface. Ou seja. Seja uma implementação de output user. E por último. Assert. Database. Pass. Tem um usuário cujo name. Parte com esse nome aqui. Poderia verificar a informação?

**[08:07]** Poderia. Verificação foi esse daqui. Eu posso inclusive. Vou passar esse teste aqui. Verificar. Se existe na tabela de endereço. Para verificar também se inseriu o endereço. Endereços. O endereço cuja cidade. Essa daqui que eu acabei de escrever. Será que vai passar de primeira? Realmente é muito difícil de passar de primeira. Vou rodar apenas esse teste ali. PHP. Test. Feature. For. User.

**[08:53]** Application. Passar de primeira é realmente um baita feito. Retornou um erro aqui. Flanquei esse cara. AdwNotFished. Cortei aqui certinho. E. Vamos ver onde deu esse erro aqui. Está falando na verdade. Except do próprio endereço. O valor informado. Está errado. Vamos aqui. A gente tem que revisar. O que eu passei aqui que ele não aceitou. Talvez o zip code. Que não passou ali no nosso. Não passou aqui no zip code correto.

**[09:41]** 7570000. Isso é isso. Agora. Deu um erro no momento de inserir. Está inserindo meu usuário. NamelessName. Vamos ver aqui. ID. NamelessName. Legal. Deu um erro de data type. Data type. Está ali que tem alguma coisa errada. Nesse insert. Talvez o tipo que eu coloquei em alguma coluna. Enfim. Vamos ver aqui o nosso. Users. Nosso tipo. Cpfcmpj. AgeIntentSyntager.

**[10:27]** NamelessName. Está aqui o erro. É do tipo o ID. Com o nome de ID. Eu defini ele como Index. É o nosso primary key. Automaticamente ele vai ser index. php artisan. Migrate to responsive fresh. E roda o nosso cache novo. Agora já está dando um outro erro. É o momento de retornar algum valor que eu tentei pegar. Alguma propriedade. Foi lá no nosso createUseCaseTest. Enfim. Retornou NULL. Enfim.

**[11:13]** Vamos validar isso depois. Por hora já está ok. Já testamos bastante coisa. E já está encaminhando. É isso aí. Bora continuar.

---

← [Implementar repositório de usuário](../m12-camada-de-aplicacao-de-usuario/f340-m12-a05-implementar-repositorio-de-usuario.md) · [Finalizado os testes de integração no caso de uso de usuário](../m12-camada-de-aplicacao-de-usuario/f340-m12-a07-finalizado-os-testes-de-integracao-no-caso-de-uso.md) →
