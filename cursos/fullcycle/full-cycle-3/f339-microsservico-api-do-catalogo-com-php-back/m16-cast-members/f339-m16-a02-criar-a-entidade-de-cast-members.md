---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Cast members"
aula: 2
titulo: "Criar a entidade de cast members"
duracao: "08:01"
status: transcrita
conteudo_id: 11441
video_id: "1fc0f84a-948c-44b5-a906-279175a40a0f"
temas: []
---

# Criar a entidade de cast members

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Cast members](f339-m16-cast-members.md)

← [Criar os tests unit entidade de cast members](../m16-cast-members/f339-m16-a01-criar-os-tests-unit-entidade-de-cast-members.md) · [Criar e testar o use case de listar um cast member](../m16-cast-members/f339-m16-a03-criar-e-testar-o-use-case-de-listar-um-cast-member.md) →

## Transcrição

**[00:00]** Então agora a gente quer a nossa entidade de Cast Member, então vamos lá. A gente já definiu como está a estrutura dela, quais são as propriedades que precisa ter e agora é trabalhar esse carinha aqui. A gente já tem aqui o namespace, onde ela vai ficar e vamos começar a brincadeira. Aqui dentro de Source, a gente tem aqui o nosso direto de Cast Member. Então aqui dentro eu vou criar, dentro de Cast Member, um novo direto chamado domain, para todo o nome do Cast Member. Aqui dentro nós temos as entidades de Cast Member, a gente deixou com o namespace Entities. E a nossa entidade vai se chamar Cast Member. Beleza? Eu vou copiar esse cara aqui, do de categoria, só para facilitar para a gente. Deixa eu ver se eu coloquei no lugar certo.

**[00:49]** Certo. Vou copiar aqui, no domain. Vou copiar o conteúdo desse cara, no ctrl-c e venho aqui no ctrl-v. Ficou mais fácil e vamos trabalhar nesse cara. Então primeira coisa, eu mudo aqui onde tiver categoria, no ctrl-h, marco aqui para diferenciar maiúsculos e minúsculos e coloco Cast Member. Beleza? Quais são as propriedades que eu preciso ter aqui? Tem o nome do membro do elenco, vai ter o id, não tem description, não tem executive. E ele tem uma outra propriedade obrigatória também, vou deixá-lo como protegida, que é justamente aquele nosso enum. Que esse enum a gente definiu aqui.

**[01:34]** Com o nome type, que é desse tipo aqui. Desse tipo com o nome de type. Então id, create at, beleza. Aqui está ok. Fez a validação, a gente não tem esse executive, esse disable. O update, posso até deixar. O update recebe apenas o name. Fez o update, eu valido. E vai estar praticamente pronto. Agora basicamente, definir aqui o nosso enum. Esse enum a gente já definiu o namespace dele aqui. Vem aqui e passa o namespace. Esse cara ainda não existe, então vamos criar ele. Dentro aqui do namespace a gente definiu. O name de domain. Nós temos nossos enums e o nosso enum de tipo.

**[02:26]** E esse enum aqui. Basicamente ele é um enum, com este nome, o tipo int. E as propriedades dele é, ou seja, as opções desse enum. Vamos ter aqui um case. A gente já está definindo o nosso próprio teste. Um actor. Faz um director. É do tipo 1. E nós temos um actor. É do tipo 2. Beleza. Então o nosso enum está definido aqui. Vamos ver por que está dando erro. Ah, está porque eu não defini o namespace desses caras.

**[03:15]** Deixa eu ver ele aqui. Provavelmente precisa definir o namespace. Então, namespace. Coloca o namespace dele. É. Nós temos que copiar aqui onde que a gente... Pegar do próprio teste. Fala aqui, se o teste for errado, tudo vai estar errado e tem que estar errado mesmo. Perfeito. Aqui está tudo certo. Veja que a nossa entidade já parou de acusar erros. Já está tudo certo. Já está validada. Já está fazendo a opção de update. Já permitiu essa update também. Recebeu o tipo. Eu poderia também mudar o tipo, se eu quisesse. Poderia. Virar a opção. Beleza. Vamos rodar esse teste aqui em específico. Ó. Esse já passou. Então o nosso do construtor já está ok.

**[04:01]** Agora vamos fazer mais testes. Esse aqui, as propriedades do construtor, a gente já testou. Esse aqui a gente está testando o id. Pegando o id. Não pode ser... Ou seja, a reposição string não pode ser nulo. Tem que ser do tipo id, que é o nosso objeto de valor. Beleza. Aqui, eu estou criando uma segunda... ...versão, onde eu passo o id. Ou seja, nesse caso, ele gerou o id para mim. Nesse segundo caso, ele está pegando o pronto. Pegando o type. A gente pega o nosso class... ...member type. Escolhe qualquer opção. No caso, nós temos a opção aqui ó. Director e actor. Actor e actor. Perfeito. É isso. Eu rodo esse daqui.

**[04:50]** Passou também. Vamos para o próximo. Nesse caso aqui, ele tem que instalar um exception. Exception should throw exception if name is invalid in charters. Então, está criando aqui de novo. Faltou passar novamente o nosso type. Beleza. Eu rodo esse aqui. E passou. Vamos para o próximo. Segundo caso também. Vou passar aqui o nosso type. Beleza. Esse cara aqui também. A gente tira essa description. Nada disso. Gostaria de tirar aquele speaker ali de cima? Acho que nem vou utilizar ele. Por enquanto vou tirar ele. Deixa ele ali, porque talvez eu vou utilizar ele mais para baixo.

**[05:36]** Enfim. Agita ok. Escrita ok. Próximo erro. Executivo não tem. E a gente passa apenas o nosso type. Não tem essa opção de ativar. Nem de desabilitar. E a gente passa a nossa opção de update. O update aqui é mais simples. Apenas um parâmetro. Não precisa nem passar parâmetros nomeados. Beleza. Vamos ver. Teste description. Não precisa description. No caso a gente está passando o valor em válido.

**[06:24]** No caso é. Deixa eu ver o que é que vai aparecer aqui. Escreve deve atualizar o castmember. Perfeito. Então a gente está testando a validação. Lembrando que tudo isso foi muito bem falado no nosso módulo de categoria. E é bem intuitivo aqui os testes também. Especialmente utilizando o fórmula de testpaste. Então a gente vai utilizar o fórmula de testpaste. Vamos ver. Vamos passar aqui o type. Que é o que está faltando. Beleza. Aqui a gente passa o type. E aqui eu passo o type de novo. Criou um novo castmember. E aqui eu estou tentando criar ele com o valor em válido. Date. E aqui eu estou usando o valor em válido. Date.

**[07:14]** Ou seja, eu estou tentando atualizar ele com o valor em válido. Beleza. Vamos rodar todos os testes aqui agora. Os testes do arquivo. Esse aqui. Description is invalid. Porque isso nem precisa mais. Cadê esse description? E cadê esse aqui? Nem precisa. Rodo de novo. Rodo agora todos os testes. Acredito que agora vai passar tudo. Então é isso aí. Nosso domínio está criado. E especialmente o teste. Para esse domínio. Para nossa entidade castmember também está ok. É uma entidade extremamente simples. Extremamente simples mesmo.

**[07:59]** Então é isso aí. E bora continuar.

---

← [Criar os tests unit entidade de cast members](../m16-cast-members/f339-m16-a01-criar-os-tests-unit-entidade-de-cast-members.md) · [Criar e testar o use case de listar um cast member](../m16-cast-members/f339-m16-a03-criar-e-testar-o-use-case-de-listar-um-cast-member.md) →
