---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Testes integração usecases categorias"
aula: 2
titulo: "Teste de integração do usecase de deletar"
duracao: "05:23"
status: transcrita
conteudo_id: 7743
video_id: "37de5777-6c4f-4379-a73e-e76ef4bd5ba2"
temas: []
---

# Teste de integração do usecase de deletar

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Testes integração usecases categorias](f338-m07-testes-integracao-usecases-categorias.md)

← [Teste de integração do usecase de criação](../m07-testes-integracao-usecases-categorias/f338-m07-a01-teste-de-integracao-do-usecase-de-criacao.md) · [Teste de integração do usecase de listagem das categorias](../m07-testes-integracao-usecases-categorias/f338-m07-a03-teste-de-integracao-do-usecase-de-listagem-das.md) →

## Transcrição

**[00:00]** Continuando nossos testes de integração, o próximo que a gente vai fazer agora é justamente um teste de integração para validar aqui o nosso release de categoria use case. Vamos trabalhar neste cara aqui agora. Ele é mais simples, mas tem que fazer esse teste de integração para validar que o nosso doamento está funcionando certinho, que o repositório está certinho, por a gente validar essas três camadas, como que é a integração entre elas. Vamos criar um novo teste para este cara, ele vai ficar nesse MSPACE, lembrando, com ctrl j, entre meu bash, vou colocar para cima aqui que já tem um pronto, o que a gente vai ver por último é o que eu vou chamar este aqui de DELETE, virou certinho, e está aqui.

**[00:54]** Um teste DELETE. Aqui a gente poderia até, por exemplo, tem mais opções que a gente pode fazer, seria por exemplo, se eu passo um id inválido, será que ele vai estourar mais rápido? Embora lá no nosso teste de integração do próprio repositor, a gente validou isso, ficaria redundante passar isso de novo. Se eu não tivesse feito um teste de integração do repositor, aí sim, seria interessante fazer aqui também. Ou seja, quando eu passo um id fake, coisa do tipo. Então, considerando isso, está ok. O que nós vamos fazer? Para pegar isso aqui como base, só para adiantar aquilo, a gente cria o nosso repositor, ou seja, cria a instância repositor, clicar aqui, lembrando que a gente poderia criar por exemplo aqui um teste genérico, ele teria essa implementação aqui, a gente não precisaria repetir, eu simplesmente estenderia o nosso teste genérico, e tudo que eu pudesse reaproveitar entre eles, eu jogaria nele.

**[01:52]** Vou copiar essa parte, ou seja, o que eu poderia ter falado, o que eu já falei, que a gente podia criar um teste genérico aqui e estenderia dele, e ele se estenderia de teste case. Vamos importar isso, importar o nosso categor, o nosso módulo, agora aqui vamos importar o nosso delete, e o que o delete espera? Vamos abrir o execute dele, ele espera um categor input de to, eu passo um new categor input de to, e nesse input de to, ele tem um id, aqui eu vou passar um id válido, não vou testar passando um id válido, então para passar um id válido, eu vou criar um novo id aqui, então para isso eu pego o módulo, vector, vou criar um novo registro no banco, wait, ok, a partir desse momento então o registro vai no banco, agora eu passo aqui um id do registro que eu tenho no banco, perfeito, então ele tem que deletar, e esse cara aqui eu não vou testar o tipo de data que ele retorna, ou seja, para verificar se ele está retornando um bit ou de saída, não precisa, porque a gente já fez Snow e no teste unidade, a gente já testou o vetor lá, mas agora eu vou verificar se esse cara não existe no

**[03:33]** banco, ou seja, ele realmente tem removido isso, não necessariamente que esteja removido, porque, vocês viram uma coisa interessante, vale ressaltar isso, é que a gente trabalha com o software delete, então quando ele deleta, esse registro não é efetivamente deletado, ele simplesmente preenche aquela coluna delete data, mas esse registro de certa forma ele é invisível para mim aqui, então se eu verificar se ele existe no banco, ele realmente vai existir, mas ele não vai aparecer devido aos filtros do larval, estou olhando para onde ele aplica aí, onde ele tem os filtros globais, por default, e ele não vai trazer os registros que foram deletados, ou seja, deletados via software, então o larval tem um teste para isso também, para verificar se um registro foi software delete, foi deletado a nível de software, eu só quero mostrar aqui na própria documentação, que tem um teste para isso, eu deixei aqui aberto, ele tem esse cara, assetsoftdelete, então basicamente, um exemplo bem claro, criou um usuário, o que a gente fez, depois a gente deleta ele, e eu verifico se esse cara não existe mais, na realidade é esse, assetsoftdelete, então vamos utilizar esse cara, tem outro missing também, que a gente pode verificar se ele está no banco, mas não é o caso aqui para a gente, já que ele foi deletado a nível de software, ou seja, uma deletação lógica, aqui eu passo o nosso categório de B, deixa isso mesmo, ok, então vamos rodar esse teste, nosso response que eu não preciso porque não estou verificando o que ele retornou, nem nada, o teste de unidade verifica isso,

**[05:19]** ctrl alt r, e voilá, passou também, então é isso aí, e bora para o próximo teste.

---

← [Teste de integração do usecase de criação](../m07-testes-integracao-usecases-categorias/f338-m07-a01-teste-de-integracao-do-usecase-de-criacao.md) · [Teste de integração do usecase de listagem das categorias](../m07-testes-integracao-usecases-categorias/f338-m07-a03-teste-de-integracao-do-usecase-de-listagem-das.md) →
