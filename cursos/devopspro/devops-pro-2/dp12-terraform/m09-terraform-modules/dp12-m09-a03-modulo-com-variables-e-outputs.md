---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Terraform Modules"
aula: 3
titulo: "Módulo com variables e outputs"
duracao: "06:06"
status: transcrita
conteudo_id: 272
video_id: "58dc2051-c94c-417b-b3a7-31a0d3b88b0e"
temas: []
---

# Módulo com variables e outputs

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Terraform Modules](dp12-m09-terraform-modules.md)

← [Criando um módulo](../m09-terraform-modules/dp12-m09-a02-criando-um-modulo.md) · [Módulo com depends_on](../m09-terraform-modules/dp12-m09-a04-modulo-com-depends-on.md) →

## Transcrição

**[00:00]** Mas eu posso fazer também aqui com variáveis. Eu posso, por exemplo, vir aqui e criar uma variável de prefixo do arquivo. E aí eu venho aqui, variables.tf, e aí eu crio aqui, variables.prefixo.underscore.arquivo. E aí, o que eu vou fazer? prefixo underscore arquivo. Certo? E aí, o que eu vou fazer? Aqui no main, eu vou usar essa variável para definir um prefixo. Vem aqui, ó. var.prefixo do arquivo. Espera aí. Aqui tem o autocomplete. Beleza. Opa. Aqui, ok. Mesma coisa aqui nesse e eu posso executar novamente só que agora eu vou passar aqui ó o prefixo arquivo eu vou colocar aqui um valor, vou botar teste de arquivo, vou botar simples assim e agora eu aplico aqui novamente, vamos ver, apply, yes, ele vai gerar de novo, só que agora ele bota um prefixo ali que é o inicial, recriou aqui o arquivo seguindo a maneira que eu defini aqui no meu módulo.

**[01:28]** Então, agora aqui, eu fico dependendo também de passar a variável. Você tem que criar um readme.md, colocar lá e documentar isso no seu módulo. Eu posso também definir um output, porque eu quero exibir o resultado de algo que está ali no meu módulo. Dessa forma aqui, eu não consigo. Então, todo módulo que quer também exibir um resultado, que quer expor o resultado de algum elemento da infraestrutura que é criado no módulo, tem que ter ali também o output. Então, eu vou colocar aqui outputs.tf e eu vou criar aqui também o output. Eu vou colocar aqui o nome underscore 01, o nome lá do meu patch. Eu vou definir aqui o value. O value eu vou utilizar o random pet 1 e aqui eu vou fazer a mesma coisa para o 2, vou colocar aqui 2, 2 e aqui a gente vai saber exatamente o valor Se eu executar agora, vamos ver. Apply.

**[02:46]** Ih, Fabrício, mas espera aí. Você mostrou aí, mas, cara, cadê o resultado? Cadê o output? O que acontece aqui? Eu coloquei para expor o resultado dos valores do módulo, do módulo filho. O módulo filho, o pets aqui, esse projeto aqui, ele vai pegar esse valor e vai exibir. Só que o que acontece? Eu aqui estou utilizando para expor o módulo, mas eu não estou expondo ele no módulo raiz. Eu só estou expondo para o módulo filho. Estou falando que eu posso expor esse valor, mas eu não estou expondo lá no meu módulo raiz, eu só estou expondo para o módulo fim, eu estou falando que eu posso expor esse valor, mas eu não estou expondo lá no meu módulo raiz então eu tenho que alterar aqui o raiz também eu vou criar outro output aqui output .tf está aqui e aí eu vou definir o output, que vai ser o nome, descor pet 01, e aqui também vai ter o 02, mas deixa eu primeiro determinar.

**[03:54]** Só que aí, qual é o pulo do gato? Eu estou trabalhando aqui com o módulo pets. Aqui eu estou declarando o uso desse módulo pets. Então, o meu output está dentro do módulo. Então, eu tenho que buscar lá dentro do módulo. Modules pets. Igual eu faço com o resource, só que utilizando o módulo. E aí, aqui dentro, eu vou pegar o valor do output, não do recurso que eu estou utilizando dentro do módulo. Isso está encapsulado. Então, sempre que eu quero expor um resultado de um módulo, eu tenho que criar o output no módulo filho e também referenciar no módulo raiz. Isso tem que ficar bem claro, porque eu vejo muitas vezes quem está começando com terraform entendendo o módulo, achando que é ir direto lá.

**[04:45]** Por isso que é importante documentar o módulo. Falar, cara, eu posso expor aqui, eu tenho esses outputs que significam esses valores aqui, desse recurso, deixar tudo muito bem claro e documentado para que fique fácil criar aqui a solução da maneira correta, utilizando o output, setando as variáveis corretamente. Então, eu venho aqui, dois também, coloquei e colei. E agora, se eu aplicar aqui, dá um apply, yes, ele mostra para mim aqui o valor. Coloquei até errado aqui, na verdade. Eu tenho que colocar no output aqui o ponto id, faz certo dá certo, se não eu estou pegando ali e escondo o recurso inteiro, no caso eu vou pegar só o id, eu quero mostrar só aqui o id, não quero mostrar esses outros dados não, vem aqui, aplico, yes, agora sim ele me dá o valor todo certinho.

**[05:46]** Que é exatamente o que eu estou fazendo aqui. Eu estou pegando o ID que foi gerado e botando aqui no output. Se eu não coloco o ID, ele vai botar como output os dados do recurso inteiro. Eu não quero, eu só quero o ID. E assim eu consigo criar o output e mostrar o resultado de um módulo.

---

← [Criando um módulo](../m09-terraform-modules/dp12-m09-a02-criando-um-modulo.md) · [Módulo com depends_on](../m09-terraform-modules/dp12-m09-a04-modulo-com-depends-on.md) →
