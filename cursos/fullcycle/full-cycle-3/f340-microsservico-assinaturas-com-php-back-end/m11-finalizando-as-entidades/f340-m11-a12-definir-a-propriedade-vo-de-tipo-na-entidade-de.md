---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Finalizando as entidades"
aula: 12
titulo: "Definir a propriedade vo de tipo na entidade de usuário"
duracao: "08:37"
status: transcrita
conteudo_id: 13462
video_id: "423ff632-4a77-42ef-9254-dc87ee9685c7"
temas: []
---

# Definir a propriedade vo de tipo na entidade de usuário

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Finalizando as entidades](f340-m11-finalizando-as-entidades.md)

← [Criar objeto de valor de cnpj](../m11-finalizando-as-entidades/f340-m11-a11-criar-objeto-de-valor-de-cnpj.md) · [Modelar a entidade plan cost](../m11-finalizando-as-entidades/f340-m11-a13-modelar-a-entidade-plan-cost.md) →

## Transcrição

**[00:00]** então agora vem a nossa última propriedade que falta na nossa entidade então o que que tá faltando na nossa entidade? a gente ter o documento conforme tá aqui na documentação dos requisitos, então a gente tem que ir ao nosso a gente já tem o nosso LastName, o FullName que é o nosso VirtualField o endereço, o objeto de valor, a idade, o integer e o tipo Beleza, então vamos passar aqui o tipo, vamos lá no nosso User, nossa entidade User e aqui logo depois do endereço eu vou definir o nosso CPF, então vou pegar CPF, PO, marca de Type só que esse tipo ele pode ser CPF ou algo que o PHP me permite, felizmente, ele pode ser também um tipo cnpj, então pra mim tanto faz se é CPF ou cnpj, vou só adicionar essa palavra aqui pra adicionar pro meu usuário, vai deparar de dar esse warning perfeito, isso aqui já vai quebrar algumas coisas, vamos andar os testes aqui vai quebrar e tem que quebrar mesmo porque agora eu preciso passar seja um CPF ou cnpj, quebrou, nossa entidade User, os testes dela então vamos lá e fazer elas, então UserTest, vejo que eu estou com um erro aqui eu vou criar aqui no hook também, esse carinha, que é o nosso objeto de valor de cnpj CPF ou cnpj, aí tanto faz, eu posso trabalhar com CPF ou cnpj, aí fica a postura do freguês

**[01:46]** eu vou criar também um Dis, vou chamar de Type, já que é o nome da propriedade ali aí o tipo pode ser, aí eu posso criar tanto faz, seja com CPF ou cnpj, vou criar aqui um CPF importo aqui, e aqui no CPF, vou gerar um CPF válido aqui gerador CPF vou gerar um CPF válido aqui, como gera um CPF válido vai dar erro e onde tiver isso aqui, vou dar um CTRL D, aqui a gente adiciona um Type embaixo, e nesse tipo eu faço um Dis, e aqui no Dis, eu passo o nosso Type, o nosso objeto de valor maravilha vamos olhar aqui para ver se vai passar agora, teoricamente vai passar, vamos ver perfeito, o que que eu vou fazer também, deixa eu só dar um CTRL Z, e aqui eu vou fazer um Type passo aqui CPF, perfeito, aqui em cima eu só vou ter que chamar esse cara de Type CPF não dá erro, só vou dar aqui e vai continuar passando, assim tem que ser, porque eu vou criar também um Type cnpj

**[03:32]** cnpj, e eu dou um News cnpj, vou gerar aqui também, cnpj o gerador de cnpj, girei aqui, maravilha, faço um cnpj válido, para ele não dar nenhum tipo de exceção em alguns casos eu vou poder criar um usuário com cnpj, caso eu queira o que que eu quero fazer também aqui, deixa eu ver se meus testes passaram, passaram, não dá nada eu vou testar também se eu tento acessar o nosso objeto de valor, vou até criar aqui um novo teste nesse caso, vou utilizar o init em todos, tanto faz, vou criar aqui, vou deixar o comando para baixo vou tentar acessar todos os nossos propriedades do objeto de valor beleza, aqui eu já testei ele em cima, o que eu quero testar mesmo é o objeto de valor vou deixar aqui e removo isso daqui, então agora eu quero acessar, por exemplo, o address e do address eu quero acessar o street, e qual que tem que ser o street, tem que ser esse mesmo que a gente definiu aqui street, avenida, blá blá blá, então tem que ser esse valor aqui vou remover aqui e testar um a um

**[05:23]** beleza, só para ver se eu consigo acessar a parte da minha entidade, o objeto de valor e a propriedade do objeto de valor eu vou enfiar um only aqui e vamos ver passou bonitinho ok, aí eu poderia testar propriedade por propriedade, embora a gente já testou o próprio objeto de valor em si eu já tenho essa garantia lá, mas eu poderia testar aqui ok, eu vou testar agora também o nosso cpf, que é o nosso tipo ali agora eu pego o nosso type dentro do type a gente tem um value, ok? então qual que é o value do type? é este daqui se eu rodar, vai passar, assim que eu espero, tem que passar opa, não passou, vamos ver por que ah tá, porque o nosso cpf ali, ele é uma propriedade protegida, tá certo, tá certinho então eu não consigo acessar o próprio value como a gente fez aqui de restring, então pode ser que o nosso type, ele é o próprio objeto de valor, então pode ser que acho que assim já passa, vamos ver aqui vamos ver se eu vou precisar do casting ou não beleza, então vamos usar aqui o casting então se eu faço o casting, chama o true string lá do nosso objeto de valor, e com isso eu tenho o valor no formato string, agora vai passar

**[07:05]** passou, maravilha, as duas acessões maravilha e para finalizar esses testes aqui eu vou criar um outro aqui de forma aleatória, por exemplo deixa eu ver qual que eu posso vou criar um outro teste aqui aqui embaixo mesmo, chamamos de user.pj e agora eu passo o nosso type cnpj eu vou fazer um novo expect agora o nosso tipo tem que ser do tipo do cnpj, para ver se quando eu utilizo outro objeto de valor, eu também estou conseguindo acessar certinho é o nosso user.pj vamos ver passando, e perfeito, todos passaram, já tem 396 acessões, então tem bastante coisa então com isso a gente validou também os objetos de valores, então perceba que eu posso criar um usuário do tipo dele, o próprio objeto de valor determina se é uma pfiz ou uma pj e ambos estão validados pelo próprio user.pj ele encapsulou toda essa lógica de validação é isso aí e bora continuar

---

← [Criar objeto de valor de cnpj](../m11-finalizando-as-entidades/f340-m11-a11-criar-objeto-de-valor-de-cnpj.md) · [Modelar a entidade plan cost](../m11-finalizando-as-entidades/f340-m11-a13-modelar-a-entidade-plan-cost.md) →
