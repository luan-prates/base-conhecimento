---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Agregado de Categoria"
aula: 15
titulo: "Refatoração - Substituindo Moq por NSubstitute"
duracao: "06:23"
status: transcrita
conteudo_id: 11401
video_id: "5c29edcb-71aa-4d3e-9a42-97cb0604822a"
temas: []
---

# Refatoração - Substituindo Moq por NSubstitute

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Agregado de Categoria](f337-m03-agregado-de-categoria.md)

← [Sobre o package Moq](../m03-agregado-de-categoria/f337-m03-a14-sobre-o-package-moq.md) · [Introdução](../m04-overview-sobre-o-elasticsearch/f337-m04-a01-introducao.md) →

## Transcrição

**[00:00]** Olá! Seja muito bem-vindo a mais uma aula aqui do nosso curso. Conforme eu expliquei para você na aula anterior, nós iremos substituir o MOC pelo NSubstitute no nosso projeto de testes unitários. Então vamos lá! Vamos abrir o Nuget Packages e aqui em Installed nós vamos selecionar o MOC e vamos dar um Uninstall. Ok! Perfeito! Desinstalado! Nós vamos agora buscar por NSubstitute. Vamos escolher a versão mais atual, mais recente. Vamos dar um Install. Vamos pressionar aqui OK. Perfeito! E agora nós já temos o nosso Package instalado. Nós vamos começar aqui alterando o Category Use Case Fixtures.

**[00:45]** Se nós darmos uma olhada aqui, nós temos que o método GetMocRepository agora tem um erro, porque nós não temos mais o MOC. Inclusive eu acho que nós já podemos fazer uma substituição em todo esse projeto. Nós vamos copiar aqui o UseMoc. Eu vou apertar Ctrl-H. Eu vou substituir aqui por NSubstitute. Eu vou selecionar aqui Current Project e vou dar um Replace All. Ok! Agora nós já substituímos todos os UseMoc por NSubstitute. E aqui nós teremos o seguinte. O NSubstitute trabalha diretamente com a própria interface. Então nós não precisamos desse Wrapper aqui. Nós não precisamos de envelopar a nossa interface dentro de um outro objeto.

**[01:33]** Nós vamos fazer o seguinte. Nós o utilizamos da seguinte forma. NSubstitute For. Ou melhor, Substitute For. E aqui nós passamos qual que é a interface que nós queremos mocar. Simplesmente isso. E vocês podem observar que esse For já retorna diretamente uma instância desse cara que está aqui como tipo genérico. Ótimo! Nós já temos agora o nosso método corrigido. Nós vamos navegar até o DeleteCategoryTest. E nós temos aqui um erro. Primeiro, porque agora o nosso repositório não tem esse método Object. Nós vamos passar ele diretamente para dentro do UseCase. E aqui nós temos que verificar de uma forma diferente. Nós fazemos o seguinte.

**[02:18]** Ao invés de termos esse Verify, nós vamos substituir toda essa parte aqui que eu estou selecionando. Eu vou colocar aqui Received. E vou colocar o parâmetro 1. Por que? Eu estou dizendo o seguinte. Olha, é preciso que o repositório tenha recebido uma chamada para o método DeleteAsync. Esse Received1 seria o mesmo do TimesOnce. Exatamente a mesma coisa. E logo em seguida, eu coloco o método que nós queremos verificar se foi chamado. Posso passar um valor aqui fixo, como por exemplo o Input.id. Ou posso também utilizar um esqueminha mais ou menos igual a esse do It. Só que ao invés de It is N, nós vamos utilizar o seguinte. ArgN. Perfeito, só isso.

**[03:07]** E agora eu posso remover esse TimesOnce aqui. Eu já não preciso mais dele. E como esse método é um método assíncrono, nós precisamos colocar um await aqui do lado de fora. Somente isso. Então, as alterações aqui são bem simples. Vamos navegar até o SaveCategoryTest. Nós temos algo semelhante. Vamos remover o ponto Object do repositório. Perfeito. Nós temos um outro Verify aqui que nós vamos substituir por Received1 também. E aqui nós podemos substituir todas as ocorrências de It is N pelo seguinte. Nós podemos colocar arg.n e substituir todas as ocorrências. Ok. Perfeito. Vamos remover o TimesOnce. E mais uma vez nós precisamos de colocar o await.

**[03:55]** Ótimo. Vamos navegar até o próximo. Vamos remover o Object. Vamos ajustar esse Verify aqui, porém aqui nós temos um ponto importante. Aqui nós queremos verificar se o método SaveAssync nunca foi chamado, nunca foi invocado. É isso que nós precisamos que aconteça, porque é uma categoria inválida. No caso de uma categoria inválida, o repositório não pode ser chamado. Excelente. Então nós temos aqui um outro método, que é o método DidNotReceive. Eu acho que se a gente colocasse o Received0 também funcionaria, mas nós temos aqui de forma mais explícita o DidNotReceive. Vamos aqui remover o TimesNever, vamos dar um await, e mais uma classe corrigida. Agora eu creio que nós temos somente mais uma, que é a SearchCategoryTest, e funciona exatamente da mesma forma.

**[04:44]** Aqui, ao invés de Setup, nós vamos chamar diretamente o método SearchAssync. E aqui nós vamos colocar um... Na verdade nós precisamos alterar, nós não temos aqui o ReturnsAssync, nós temos somente o Returns, e nós precisamos de um TaskFromResult, passando o ExpectedQueryResult. Deixa eu só ajustar aqui a indentação. Beleza, assim ficou melhor. Vamos remover esse object. Nós temos um outro Verify aqui, que nós já sabemos como é. Received1, e agora podemos remover o TimesOnce. E aqui nós temos, ao invés de It, nós vamos colocar arg, e esse Is aqui, onde nós verificamos as condições para esse parâmetro, ele permanece a mesma coisa.

**[05:38]** Vocês viram que foi possível manter o mesmo comportamento, simplesmente alterando It por arg. Então, são alterações bem simples. Precisamos colocar o await aqui sempre também. Vamos dar um Rebuild aqui para verificar se nós temos alguma outra ocorrência. Perfeito, nós temos aqui três testes, ou três projetos que foram bem sucedidos. Agora basta nós executarmos todos os testes unitários. Vamos executar. Excelente, e agora você pode ver que todos os nossos testes continuam passando. Então, reavatoração concluída com sucesso, e daqui em diante nós estaremos utilizando o NSubstitute. Espero que você tenha gostado. Vejo você na próxima aula.

---

← [Sobre o package Moq](../m03-agregado-de-categoria/f337-m03-a14-sobre-o-package-moq.md) · [Introdução](../m04-overview-sobre-o-elasticsearch/f337-m04-a01-introducao.md) →
