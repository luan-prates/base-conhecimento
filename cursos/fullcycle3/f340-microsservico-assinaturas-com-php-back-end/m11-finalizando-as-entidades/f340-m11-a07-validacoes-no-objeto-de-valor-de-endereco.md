---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Finalizando as entidades"
aula: 7
titulo: "Validações no objeto de valor de endereço"
duracao: "03:12"
status: transcrita
conteudo_id: 13457
video_id: "0dba4a18-eb18-4b6d-ac20-389d45afac78"
temas: []
---

# Validações no objeto de valor de endereço

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Finalizando as entidades](f340-m11-finalizando-as-entidades.md)

← [Criar objeto de valor de endereço](../m11-finalizando-as-entidades/f340-m11-a06-criar-objeto-de-valor-de-endereco.md) · [Usar e validar o objeto de valor de endereço](../m11-finalizando-as-entidades/f340-m11-a08-usar-e-validar-o-objeto-de-valor-de-endereco.md) →

## Transcrição

**[00:00]** vamos terminar nosso objeto de valor aqui, as validações dele em especial então vamos lá, esse zip code aqui, vou criar um método separado private function isValidZipCode então que eu recebo um string zip code e retorno um true ou falso, beleza, então eu faço um private match mas minha expressão regular, tem ela que não vale transferências aqui e o zip code, ok é isso, vamos verificar que tem 5 caracteres antes, um trocinho e 3 caracteres depois e o formato correto vai ser esse aqui, 75 por exemplo então esse é o formato correto, beleza, a gente está certo aqui então aqui ao invés de passar simplesmente zip code, agora a gente faz um this isValidZipCode, aqui a gente passa nosso zip code só vai entrar aqui se for igual a falso, ou eu negaria esse cara ou não é válido fazer assim, tanto faz, aqui retorna um boolean vamos dar aqui para verificar se quebrou alguma coisa

**[01:43]** beleza, e o que a gente pode fazer? vamos validar agora nosso zip code um true ou exception quando o craner é inválido de zip code aqui eu vou passar um formato errado, assim, por exemplo, assim então ele tem que sobrar a exceção aqui eu vou passar o count correto e vamos ver, passando como formato inválido, ele tem que falar esse valor beleza, então não está estourando a exceção, então se eu passo o valor correto ele aceita criar o nosso endereço, mas se eu eventualmente passar um valor inválido, ele não aceita aí a gente poderia também criar uma validação por número, por exemplo onde eu validasse por uma quantidade máxima de caracteres poderia?

**[02:47]** e se eu estou validando apenas a quantidade mínima, eu poderia validar também a quantidade máxima aí fica até o critério, colocar em uma validação um paramex criar um método só para validar campo por campo, se o valor passa do máximo enfim, de forma geral, o nosso objeto de valor está funcionando e é isso que a gente precisa, agora a gente pode utilizar ele é isso aí, e bora continuar

---

← [Criar objeto de valor de endereço](../m11-finalizando-as-entidades/f340-m11-a06-criar-objeto-de-valor-de-endereco.md) · [Usar e validar o objeto de valor de endereço](../m11-finalizando-as-entidades/f340-m11-a08-usar-e-validar-o-objeto-de-valor-de-endereco.md) →
