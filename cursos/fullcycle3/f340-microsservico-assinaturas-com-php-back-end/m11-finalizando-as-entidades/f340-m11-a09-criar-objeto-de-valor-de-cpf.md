---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Finalizando as entidades"
aula: 9
titulo: "Criar objeto de valor de cpf"
duracao: "04:16"
status: transcrita
conteudo_id: 13459
video_id: "26b46ca4-fddf-4ce6-ab58-f22678fe3fb5"
temas: []
---

# Criar objeto de valor de cpf

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Finalizando as entidades](f340-m11-finalizando-as-entidades.md)

← [Usar e validar o objeto de valor de endereço](../m11-finalizando-as-entidades/f340-m11-a08-usar-e-validar-o-objeto-de-valor-de-endereco.md) · [Testar o objeto de valor de cpf](../m11-finalizando-as-entidades/f340-m11-a10-testar-o-objeto-de-valor-de-cpf.md) →

## Transcrição

**[00:00]** Bom, agora o que nós vamos fazer? Justamente um objeto de valor para o CPF. Então, vamos vir aqui na implementação mesmo, no seedworks, como eu vou reutilizar ele. Eu já expliquei os motivos na aula passada, por que eu vou criar um objeto de valor para CPF e outro para CNPJ. Vou criar aqui um CPF, e eu vou deixá-lo aqui justamente para ser genérico. Uma taxa de CPF VO. Isso é descritivo. Deixa eu copiar aqui esse seedworks. Comprar até a nomenclatura aqui. E vamos lá. Então, invalid.key CPF VO Eu vou receber aqui um string value, que é o valor do CPF.

**[00:52]** Aqui eu vou chamar o nosso EntriesValid, ou Validate. Vou chamar até de Validate, para ficar diferente aqui, para mostrar que não tem um nome escrito em pedra, o jeito tem que ser. Depois a gente trabalha nossa validação. Beleza. Aqui eu podia chamar então um ToString, para quando eu chamar esse cara, ele retornar o próprio objeto. Certo? O que a gente fez aqui, ó. Nosso UID. No UID, a gente tem um ToString que retorna o próprio value. Posso fazer isso. Aqui. Vamos ver esse método. O que a gente vai validar?

**[01:39]** Para fazer essa validação, tem essa validaçãozinha aqui, ó, bem famosa. Bem simples. Você simplesmente faz algumas verificações. Não convém explicar aqui agora, vou simplesmente dar um CTRL-C. Olha, ela funciona muito bem, muito utilizada esse cara. Aqui eu vou criar uma Function. Private, Validate, CPF. Esse é meu string CPF. E aqui no final, veja que a gente retorna um Boolean. Veja um TRUE ou FALSE. E, vou só dar pra cá. É... Vou remover aqui, pegar apenas o content do nosso Function. Aqui. Certo.

**[02:42]** Está bem documentado na realidade, né? E aqui agora, eu simplesmente chamo o nosso método. IsValidateCPF. Aqui eu passo o nosso valor. Aqui podemos chamar de IsValidCPF. Faz mais sentido. Então, IsValidCPF. Então, se não IsValidCPF, vai estar na exceção. Vai falar que o valor não é válido. E aqui eu passo o VALUE. Passo assim, ó. E aqui eu passo o VALUE.

**[03:31]** Beleza, pra falar que esse valor não é válido. Então, nosso objeto de valor, teoricamente, está criado. Beleza, validado. E agora a gente pode criar um teste, pra verificar se ele está ok ou não. Então... Vamos... fazer essa brincadeira. Vou fazer isso na próxima aula, pra isso aqui não ficar tão longo. Pra gente ter um dia de implementação do objeto de valor. Valido ele. Confirme que deu tudo certo. Chamo nosso ValidateCPF. E, beleza. O importante do objeto de valor é que ele esteja válido. Então, é isso aí. E, bora continuar.

---

← [Usar e validar o objeto de valor de endereço](../m11-finalizando-as-entidades/f340-m11-a08-usar-e-validar-o-objeto-de-valor-de-endereco.md) · [Testar o objeto de valor de cpf](../m11-finalizando-as-entidades/f340-m11-a10-testar-o-objeto-de-valor-de-cpf.md) →
