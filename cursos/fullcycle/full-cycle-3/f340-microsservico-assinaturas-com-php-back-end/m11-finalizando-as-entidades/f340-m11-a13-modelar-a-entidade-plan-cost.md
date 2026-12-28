---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Finalizando as entidades"
aula: 13
titulo: "Modelar a entidade plan cost"
duracao: "05:16"
status: transcrita
conteudo_id: 13463
video_id: "3a48ef55-7b9e-4c88-aa14-0494a8d94ba5"
temas: []
---

# Modelar a entidade plan cost

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Finalizando as entidades](f340-m11-finalizando-as-entidades.md)

← [Definir a propriedade vo de tipo na entidade de usuário](../m11-finalizando-as-entidades/f340-m11-a12-definir-a-propriedade-vo-de-tipo-na-entidade-de.md) · [Validar a entidade plan cost](../m11-finalizando-as-entidades/f340-m11-a14-validar-a-entidade-plan-cost.md) →

## Transcrição

**[00:00]** Então vamos agora modelar a nossa próxima entidade que é justamente essa de Plaincloth. Lembrando que agora vou ser mais rápido, cada vez mais rápido exatamente, especialmente porque essa aqui ela é muito simples então não tem que amassar tanto barro conforme a gente já fez nas outras. Vamos lá. E... Como a gente vê em DendCore, eu podia começar pelo teste? Poderia sim, erra algum. Em DendCore, a gente cria um novo módulo, que é para plano, de plano a gente tem um Domain, dentro de Domain a gente tem todas as entidades que estão aqui dentro. Entity. E a gente tem o nosso Plaincloth. Beleza? Eu vou copiar aqui do nosso plano, porque ele é bem simples, então do model plano.

**[00:52]** A gente daqui. Aqui eu renomeio para Plaincloth. Beleza? O resto está ok. O que a gente tem aqui nessa entidade? Só para revisar aqui. A gente tem o preço e tem o NUM. O NUM é só desse cara, então a gente vai ver aqui dentro. Aqui eu vou criar um NUM double. O float. O price. Beleza? Recebe um valor ponto flutuante. E aqui a gente vai ter um NUM. Ele tem que ter um id, normal, toda entidade tem um id.

**[01:40]** Ele precisa desse identificador único. Certo? É... E aqui então a gente tem o nosso NUM. Então, vamos criar esse NUM. Vou conferir aqui o que eu posso mudar nesse cara. Vou mudar apenas o price. Antes de fazer o nosso NUM, a gente faz só isso aqui. Então, recebo o nosso float price. Beleza? And void. A gente atualiza o price. Novamente você chama a validação. Isso é importante, não pode esquecer de fazer a validação. E daqui a pouco a gente faz essa validação. A gente pode validar o formato do preço, enfim.

**[02:27]** Por enquanto eu estou fazendo apenas o NOT NULL. De verificar se o valor é NULL ou não. Mas percebe que ele recebe apenas um string, então no nosso caso aqui não vai atender por enquanto. O nosso validation por enquanto vai deixar assim. Sem nenhuma implementação. Certo? Deu pra não ter nenhum erro. E agora a gente pode criar o NUM. O NUM é daqui, dentro desse domínio. Então aqui dentro do domínio, eu vou criar aqui o nosso NUM. E a gente vai ter um NUM chamado Recurrence. Vou criar essa class aqui, que é o nosso NUM. Posso até colocar aqui um sufixo NUM. E aqui a gente define o Namespace.

**[03:17]** Qual que é o Namespace desse caso? Base. Core. Coast. Domain Entities. Aí no caso aqui é Domain. Enums. E temos aqui o nosso enum. Recurrence Periods. E aqui as recorrências é anualmente. E eu poderia até fazer aqui um tipo de string, pra ter uma description. Percebe que é alguma coisa. E aqui já me sugeriu o próximo. East. Perfeito. Pode ter outros tipos de recorrência, mas apenas aquela já tá ok. Maravilha.

**[04:04]** Então a gente definiu o nosso enum. E aqui, em vez desse aqui ser do tipo String, um tipo primitivo, a gente tem o nosso tipo Recurrence Period Enum. Aqui no caso o nome é Recurrence Period. Perfeito. Então tem apenas o preço e a recorrência. Bem simples. E a recorrência a gente aceita apenas 2. Então a nossa entidade tá criada. Vou dar um Composer Check pra dar um Larval Pinch.

**[04:49]** Pra dar uma verificada corrigida. E tá ok. Então o que a gente precisa fazer na próxima aula é simplesmente validar essa entidade. Essa sem dúvidas é a entidade mais simples que a gente tem. Talvez a de plano era mais simples ainda. Porque ela só tinha tipos primitivos virando o próprio ID. Mas que também não deixa de ter. Embora tenha um enum que é um recurso que eu apenas no PHP 8 que trouxe. Então é isso aí e bora continuar.

---

← [Definir a propriedade vo de tipo na entidade de usuário](../m11-finalizando-as-entidades/f340-m11-a12-definir-a-propriedade-vo-de-tipo-na-entidade-de.md) · [Validar a entidade plan cost](../m11-finalizando-as-entidades/f340-m11-a14-validar-a-entidade-plan-cost.md) →
