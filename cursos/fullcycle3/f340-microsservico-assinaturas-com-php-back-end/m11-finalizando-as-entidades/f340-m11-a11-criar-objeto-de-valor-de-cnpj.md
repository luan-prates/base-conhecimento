---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Finalizando as entidades"
aula: 11
titulo: "Criar objeto de valor de cnpj"
duracao: "03:21"
status: transcrita
conteudo_id: 13461
video_id: "f0ea5906-8a4e-469e-9b59-1ee1e7125eaf"
temas: []
---

# Criar objeto de valor de cnpj

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Finalizando as entidades](f340-m11-finalizando-as-entidades.md)

← [Testar o objeto de valor de cpf](../m11-finalizando-as-entidades/f340-m11-a10-testar-o-objeto-de-valor-de-cpf.md) · [Definir a propriedade vo de tipo na entidade de usuário](../m11-finalizando-as-entidades/f340-m11-a12-definir-a-propriedade-vo-de-tipo-na-entidade-de.md) →

## Transcrição

**[00:00]** então da mesma forma a gente fez nosso objeto de valor de cpf, agora a gente precisa do nosso objeto de valor de cnpj então vamos lá então dentro de core, feedwork, domain então vamos escrever aqui o nosso cnpj.co o copycat do nosso cpf, já que ele vai ser bem semelhante ctrl-c, ctrl-v aqui eu mudo o nome para cnpj é um warning porque no meu cheque de palavras aqui ele não conhece essa palavra cnpj validate, eu vou chamar aqui de validate cnpj beleza e o que que muda desse cara aqui? a expressão regular entre outras coisas então vou vir aqui, tem esse carinha também se você pesquisar no google sobre validação de cnpj com php em português, se você quiser depois traduzir isso aí por inglês tanto faz, a gente está encapsulado aqui e validando aqui, cnpj e perfeito, então esse cara já está criado e agora o que que eu vou fazer?

**[01:33]** vamos validar ele então a gente fez o nosso teste, então dentro de testes, unit, core, feedwork e ó, eu vou dar um ctrl-shift-s nesse cara aqui como é de cnpj beleza, should able create a new cnpj cnpj beleza então aqui eu vou gerar um novo cnpj, vou criar aqui, gerador cnpj vou dar 4 devs aqui também, vamos gerar aqui, gerou colo o nosso cnpj aqui o nome desse cara, cnpj beleza e aqui eu vou criar esse cnpj com o valor inválido então aqui eu vou passar um 1 beleza, com isso a gente tem um cnpj inválido, então teoricamente se estiver tudo certo, esse aqui já vai passar vou arrumar um teste aqui pra ver então é isso, quando eu passo um cnpj inválido ele está aceitando, e quando eu passo um cnpj inválido ele simplesmente não aceita

**[03:18]** então é isso aí, e bora continuar

---

← [Testar o objeto de valor de cpf](../m11-finalizando-as-entidades/f340-m11-a10-testar-o-objeto-de-valor-de-cpf.md) · [Definir a propriedade vo de tipo na entidade de usuário](../m11-finalizando-as-entidades/f340-m11-a12-definir-a-propriedade-vo-de-tipo-na-entidade-de.md) →
