---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Agregado de Vídeo"
aula: 6
titulo: "Finalizando a camada de domínio"
duracao: "04:15"
status: transcrita
conteudo_id: 12723
video_id: "44f336eb-7e41-42c0-a527-b54f8e358d0c"
temas: []
---

# Finalizando a camada de domínio

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Agregado de Vídeo](f337-m18-agregado-de-video.md)

← [Validações adicionais](../m18-agregado-de-video/f337-m18-a05-validacoes-adicionais.md) · [Criação da fixture base para os use cases de Video](../m18-agregado-de-video/f337-m18-a07-criacao-da-fixture-base-para-os-use-cases-de-video.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso. A intenção da aula de hoje é nós terminarmos a camada de domínio. Então, nós precisamos criar um repositório de vídeo e precisamos adicionar também um novo método lá no nosso Gateway. Vamos lá, vamos abrir aqui o projeto de Domain. Nós teremos aqui dentro de Repositories uma nova interface. E essa interface será a interface iVideoRepository. Bom, nós precisamos de três métodos para vídeo. Um método que nos permite salvar um vídeo, outro que nos permite excluir e um outro que nos permite fazer uma busca. E nós temos para isso aqui uma interface padrão com esses três métodos, porque são os três métodos que nós temos utilizado em todos os nossos repositórios.

**[00:45]** É muito simples, basta nós aqui na nossa interface implementarmos a iRepository de vídeo. Nós já temos aqui o nosso repositório definido dessa forma. E para finalizar, nós teremos aqui também um novo método no nosso Admin Catalog Gateway. Lembrando, nós não temos todas as informações de vídeo em um único evento de alteração de vídeo. Então, quando nós alterarmos a tabela de vídeo lá no Admin Catalog de Vídeos, nós receberemos o evento dessa alteração, porém nesse evento teremos somente as informações da tabela de vídeos. Não teremos as informações, por exemplo, dos relacionamentos de vídeo com categorias, com gêneros, com Cast Members. Então, nós precisamos de fazer uma chamada lá na API do Admin Catalog de Vídeos para obter a informação completa do nosso agregado.

**[01:34]** Então, vamos lá. Nós teremos, portanto, um método que vai nos retornar aqui um vídeo. Será o método GetVideoAsync quando nós enviarmos um ID e um Concebation Token. Certo? Então, já temos aqui o nosso Gateway, já temos o nosso domínio já finalizado. Se nós alterarmos aqui, será simplesmente para corrigir alguma coisa, para modificar aqui, para atender ao contrato que nós teremos lá no FrontEnd. Mas a ideia do domínio é essa, tá? Como nós vimos aqui, como eu já expliquei algumas vezes, esse é um domínio muito mais simples do que o que nós tivemos lá no Admin Catalog de Vídeos. A intenção aqui deste microserviço é simplesmente expor os dados que já foram salvos, que já foram validados para o Catálogo de Vídeos. Beleza?

**[02:24]** Bom, só para nós não termos aqui erros de compilação, eu irei criar a implementação padrão aqui do Admin Catalog Client, tá? Para que a gente não tenha esse erro. Então, nós teremos aqui o GetVideoAsync, que por enquanto retorna um NotImplementedException, né? Que lança essa exceção. Nós teremos também aqui a implementação de um novo método no nosso Fake, tá? Nós temos um Fake para a execução dos nossos testes de integração. Então, eu vou implementar aqui essa interface para o nosso Admin Catalog Gateway Fake. E assim como nós temos para o GetGenryAsync, onde nós simplesmente retornamos um gênero válido aleatório, porém formando o ID, nós teremos também a mesma coisa, o mesmo comportamento para o vídeo, tá?

**[03:10]** Então, eu vou até replicar aqui, eu vou alterar o nome desse DataGenerator para GenryDataGenerator, porque esse cara aqui é para o Genry, e agora eu vou definir aqui uma nova propriedade ReadOnly do tipo VideoDataGenerator, beleza? E nós utilizaremos esse cara aqui dentro, VideoDataGenerator, porém agora nós queremos um vídeo válido. Este método, ele não aceita um ID como argumento, é por isso que nós já vamos alterar para deixar já o nosso Fake pronto, tá? Então, nós teremos aqui um Guide, um GuideMulable, tá? E ele será um argumento opcional. Caso nós não tenhamos nenhuma informação aqui nesse ID, caso não seja formado esse ID, nós vamos gerar um novo ID, um novo Guide, beleza?

**[03:56]** Então, agora eu acho que nós já não temos mais nenhum erro, nós podemos compilar aqui o nosso projeto, a nossa Solution. Nenhum erro foi encontrado, o projeto aqui foi compilado com sucesso, e agora na próxima aula nós começaremos a trabalhar na camada de aplicação. Eu espero que vocês estejam gostando, e nós nos vemos lá.

---

← [Validações adicionais](../m18-agregado-de-video/f337-m18-a05-validacoes-adicionais.md) · [Criação da fixture base para os use cases de Video](../m18-agregado-de-video/f337-m18-a07-criacao-da-fixture-base-para-os-use-cases-de-video.md) →
