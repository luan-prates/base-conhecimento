---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Clean Architecture"
modulo: "Iniciando com Use cases"
aula: 9
titulo: "Implementando testes de criar customer quando temos dados inválidos"
duracao: "03:40"
status: transcrita
conteudo_id: 7975
video_id: "0ca895dd-d761-4de5-a8dd-e39bd00473a8"
temas: []
---

# Implementando testes de criar customer quando temos dados inválidos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Clean Architecture](../f322-clean-architecture.md) › [Iniciando com Use cases](f322-m03-iniciando-com-use-cases.md)

← [Criando UseCase para criar customer](../m03-iniciando-com-use-cases/f322-m03-a08-criando-usecase-para-criar-customer.md) · [Criando UseCase para alterar Customer](../m03-iniciando-com-use-cases/f322-m03-a10-criando-usecase-para-alterar-customer.md) →

## Transcrição revisada pela plataforma

No nosso vídeo anterior criamos um cliente, passamos o teste de unidade e agora vamos fazer esse teste de unidade gritar. Basicamente, vamos fazer acontecer o seguinte: quando nós tivermos qualquer item faltando ou qualquer coisa que possa acontecer, vamos verificar se essa validação está sendo feita. Como podemos fazer isso? Eu vou dar um exemplo para vocês. Eu não vou criar de todos, mas acho que já vai dar para termos uma noção de como fortalecer a nossa regra de negócio, ela é importante. Então, olha só que interessante, eu vou fazer o seguinte: vou colocar um it should throw an error when name is missing, ou seja, quando o nome está faltando, eu quero que ele dê um erro aqui para a gente, ok? Esse que vai ser o nosso teste. O que eu vou fazer? Eu vou mockear o meu repositório, vou copiar esse teste inteiro aqui, só para ficar um pouco fácil. Então, tem o mock no meu repositório, mas o que eu vou fazer nesse nosso caso? Antes de executar, eu vou fazer o seguinte: vou colocar aqui o nosso input.name = em branco, certo? E quando isso acontecer, o que eu vou fazer? Irei fazer o seguinte: olha só que interessante, eu vou dar um await, vou dar um expect, CustomerCreateUseCase, onde ele recebe o input, ai ele vai dar um rejects to throw e esse throw vai retornar para a gente name is required, certo?

 

Logo, quando eu rodar isso, teremos que receber essa mensagem. Se a gente não receber essa mensagem é porque o nosso domínio tem algum furo ou o nosso Use Case está dando ruim. Vamos lá, vou dar um run aqui. E passou o nosso teste! Portanto, quer dizer que se eu mandar o nome faltando, olha só o que vai acontecer, eu posso fazer a mesma coisa aqui em relação ao nosso endereço. Olha só, it should throw error when address is missing. Eu posso colocar onde? Address não, when street is missing, então, posso colocar input.address.street = em branco e aqui vai acontecer a mesma coisa, mas ele vai aparecer para a gente, street is required, vamos rodar. Então, conseguimos garantir nos dois níveis que a gente pode ter um problema. Show de bola, rodar todos os testes novamente aqui nessa parte, somente para garantir que os três testes estão passando. Maravilha, estou feliz e contente. Assim, essa parte agora está funcionando, terminamos esse teste. Temos que ir para o nosso próximo caso de uso, que é a parte, inclusive, de update de customer, então vamos nessa.

## Transcrição

**[00:00]** Bom, persona, no nosso vídeo anterior a gente criou um cliente, passamos o teste de unidade e agora a gente vai fazer o seguinte, a gente vai fazer esse teste de unidade gritar, basicamente a gente vai fazer esse cara acontecer o seguinte, quando nós tivermos qualquer item faltando ou qualquer coisa que possa acontecer, a gente vai verificar se essa validação está sendo feita no final das contas. Como que a gente pode fazer isso? Eu vou dar um exemplo aqui para vocês, eu não vou criar de todos, mas eu acho que já vai dar para a gente ter uma noção de como fortalecer a nossa regra de negócio, ela é importante. Então olha só que interessante, eu vou fazer o seguinte, eu vou colocar um it should throw an error when name is missing, ou seja, quando o nome está faltando, eu quero que ele dê um erro aqui para a gente. Então esse que vai ser o nosso teste. Então o que eu vou fazer?

**[01:10]** Eu vou moquear o meu repositório, vou copiar esse teste inteiro aqui galera, só para ficar um pouco fácil. Então eu tenho o moque do meu repositório, tudo certinho, mas o que eu vou fazer aqui nesse nosso caso? Antes de eu executar aqui, eu vou fazer o seguinte, eu vou colocar aqui o nosso input.name é igual em branco. E quando isso acontecer, o que eu vou fazer? Eu vou fazer o seguinte, eu vou colocar assim, eu acho que vai ficar mais fácil. Olha só que interessante galera, eu vou dar um await, vou dar um expect, customer create use case, onde ele recebe o input, ainda vai dar um reject to throw, e esse throw ele vai retornar para a gente name is required. Então show de bola galera, então quando eu rodar isso aqui, a gente vai ter que receber essa mensagem. Se a gente não receber essa mensagem, é porque o nosso domínio tem algum furo ou o nosso use case está dando ruim.

**[02:23]** Então vamos lá, vou dar um run aqui, e passou o nosso teste. Então quer dizer que se eu mandar um nome faltando, olha só o que vai acontecer. E eu posso fazer a mesma coisa aqui em relação ao nosso endereço, olha só que muito louco, when street is missing. Então posso colocar name input.address.street é igual em branco, legal. E aqui vai acontecer a mesma coisa, mas ele vai aparecer aqui para gente. Street is required. Vamos rodar, então a gente consegue garantir nos dois níveis que a gente pode ter um problema. Show de bola galera, rodar todos os testes novamente aqui nessa parte, somente para garantir que os três testes estão passando. Maravilha, estou feliz e contente, então essa parte agora está funcionando galera. Show de bola? Terminamos esse teste, a gente tem que ir para o nosso próximo caso de uso, que é a parte também inclusive de update de Customer.

**[03:38]** Então vamos nessa.

---

← [Criando UseCase para criar customer](../m03-iniciando-com-use-cases/f322-m03-a08-criando-usecase-para-criar-customer.md) · [Criando UseCase para alterar Customer](../m03-iniciando-com-use-cases/f322-m03-a10-criando-usecase-para-alterar-customer.md) →
