---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Testes de Integração dos Casos de Uso"
aula: 6
titulo: "Teste de integração no caso de uso de editar plano"
duracao: "06:23"
status: transcrita
conteudo_id: 13263
video_id: "5fa10fb1-01f1-484e-aa2a-026959f5aeda"
temas: []
---

# Teste de integração no caso de uso de editar plano

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Testes de Integração dos Casos de Uso](f340-m10-testes-de-integracao-dos-casos-de-uso.md)

← [Teste de integração no caso de uso de deletar um plano validar o not found exception](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a05-teste-de-integracao-no-caso-de-uso-de-deletar-um.md) · [Teste de integração no caso de uso de editar plano corrigir os testes](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a07-teste-de-integracao-no-caso-de-uso-de-editar.md) →

## Transcrição

**[00:00]** Continuando, então agora vamos para o próximo User Case que a gente tem que testar vamos aqui no planos, nossos Application, User Case vamos para o Edit beleza temos nosso Edit vou criar ele aqui manual novamente, fica mais fácil na minha opinião porque como tem muitas pastinhas, uma estrutura bem complexa é melhor só não esqueça o teste no final beleza a gente faz o nosso teste e vamos começar a brincadeira então primeiramente a gente tem que criar o nosso plan chama de Plan Factor Misc o Factor ficou legal, estamos aqui aí o Model aqui é o nosso plano eu vou renomear para Model beleza então o próximo passo agora é criar o nosso User Case New User Case Web New Edit Plan User Case eu vou fazer o nosso App Plan e posto a interface tem padrãozinho e agora a gente faz a nossa Action faço o Response e recebe User Case User Case Execute e aqui a gente passa o nosso New Edit Plan

**[01:42]** no plano a gente tem que passar aqui o ID então passo o nosso Factor ID eu tenho que passar o nome que eu vou editar passamos o nome para o teste e eu posso opcionalmente passar a nossa Description maravilha eu já faço a nossa primeira acertação Expect pego o nosso próprio Response e verifico se o valor é retornado então To Be Instance Of do tipo, no caso aqui ele tem que retornar um Output Plan de To eu vou enriquecer isso mesmo Output Plan de To, perfeito tem uma série de verificações que a gente tem que fazer aqui o Find By ID ele vai retornar a Exception, caso não encontre e é isso beleza tá tudo ok tudo ok vou usar o desse cara aqui pra ver e no teste que eu posto, aí você pesca o caminho então Testes, Feature aqui a gente tem um Core, um Plano Application, Use Case e aqui a gente tem o nosso Edit apenas este teste ele falhou por conta das validações o valor precisa ter plano de 5 caracteres beleza, então Test Name Test Description porque senão não vai passar nas validações

**[03:24]** perfeito, passou tá rodando bonitinho e é isso que a gente precisa nesse primeiro caso então, próxima exceção, eu vou verificar valor por valor verificar se eu tenho os meus valores certinho aqui eu pego o nosso Response ID vou verificar se esse valor bate com o ID que realmente foi editado vou pegar o nosso Plan Factor aqui e passo o ID aqui de novo, usando um por um testei o ID, agora vou testar o Name e vou testar também a Description opa a Description aqui tem um erro eu esperava um Test Name, mas recebi um Load importante a gente verificar isso pra ver se tem um erro de implementação ou um erro no teste provavelmente um erro de implementação esse erro agora pode estar em nenhum dos locais, agora a gente tem que validar isso antes de validar esse cara aqui, deixa eu só comentar aí depois a gente faz um var var ele pra entender o que aconteceu vou fazer aqui um Assert Database Pass verificar se está na tabela de planos vou pegar esse ID e verificar se o Name foi atualizado para o Test Name e depois eu valido também a Description eu passo o segundo passo espero que esse cara passe, não passou não passou

**[05:04]** no meu Name também está zoado por hora eu vou deixar esse cara aqui vamos verificar se atualizou no Banco veja que no Banco está certinho o que está pegando é o Retorno o Retorno ali está meio zoado então por isso que o teste no Use Case a gente tem que fazer, pode ver que ali a gente fez a implementação certinho no repositório, tudo indica que sim mas no Use Case algo errado não ficou certo vou validar a Description também foi atualizado veja que em questão de Banco está perfeito o que está pegando é esse Retorno veja que o Retorno aqui ele não retornou o valor correto certo?

**[05:59]** seja aqui ou seja, ou esse valor está errado ou esse aqui está errado acaba a gente validar quem está errado pode ser até mesmo que o repositório foi errado ou seja, retornou uma entidade com valor antigo não com um novo valor atualizado enfim, essa questão a gente vai validar na nossa próxima aula veja que a gente acabou de pegar um possível Bug

---

← [Teste de integração no caso de uso de deletar um plano validar o not found exception](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a05-teste-de-integracao-no-caso-de-uso-de-deletar-um.md) · [Teste de integração no caso de uso de editar plano corrigir os testes](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a07-teste-de-integracao-no-caso-de-uso-de-editar.md) →
