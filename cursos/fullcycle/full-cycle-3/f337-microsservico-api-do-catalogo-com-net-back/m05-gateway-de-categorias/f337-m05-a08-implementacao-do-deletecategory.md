---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Gateway de categorias"
aula: 8
titulo: "Implementação do DeleteCategory"
duracao: "05:06"
status: transcrita
conteudo_id: 11705
video_id: "c619ac92-b47d-47e7-b71f-c93271786f79"
temas: []
---

# Implementação do DeleteCategory

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Gateway de categorias](f337-m05-gateway-de-categorias.md)

← [Testes de Integração do DeleteCategory](../m05-gateway-de-categorias/f337-m05-a07-testes-de-integracao-do-deletecategory.md) · [Testes de integração do SearchCategory - Testando o filtro](../m05-gateway-de-categorias/f337-m05-a09-testes-de-integracao-do-searchcategory-testando-o.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso, e na aula de hoje nós iremos trabalhar no repositório de categoria, nós vamos implementar o método DeleteCategory, então vamos até lá. Vou abrir a Solution Explorer, vou navegar até o projeto infra.data.es, vou abrir o repositório que nós já criamos, e aqui está o método que nós vamos implementar, o método DeleteAsync. Nós teremos uma chamada assíncrona ao client, inclusive o Visual Studio nos dá uma sugestão de implementação aqui que eu vou aceitar, é justamente o método que nós queremos, o método DeleteAsync, nós passamos o ID do documento e passamos também o Cancellation Token que nós estamos recebendo, sempre importante nós propagarmos esse Cancellation Token. Nós temos aqui um erro, né, porque é esperado que a gente passe também qual é o índice, né, o client precisa saber qual é o índice de onde ele vai excluir esse documento com esse ID específico, para que ele saiba, nós podemos passar o nosso Category Model aqui dentro como um tipo genérico, e ele vai saber mais uma vez porque nós definimos aqui um mapeamento padrão, sempre que nós estivermos trabalhando com Category Model, nós estamos falando do índice Categories, que nós definimos dentro dessa constante aqui. Beleza, vamos voltar aqui, e bom, nós sabemos que para o caso de um documento não existir, nós queremos que o nosso repositório lance uma exceção do tipo Not Found, que inclusive nós especificamos no nosso teste na aula anterior. O problema é que esse DeleteAsync ele não retorna uma exceção para o caso em que não exista nenhum documento com esse ID. Então, como nós sabemos se o documento foi encontrado ou não? Simples, nós podemos aqui atribuir o

**[01:41]** resultado a uma variável chamada Response, e aqui nós vamos verificar o seguinte, se o response result é igual a result not found, opa, escolher aqui novamente, not found, nós vamos lançar nossa exceção, nós vamos lançar um Not Found Exception, deixa eu só ajustar aqui, beleza, vamos copiar a mensagem de erro que nós definimos, eu vou até o DeleteCategoryTeste, e a mensagem de erro é exatamente essa daqui ó, eu vou copiar da mesma forma, e eu só vou substituir esse input.id por id. Ótimo, nós precisamos dessa verificação porque mesmo que nós tenhamos definido aqui no nosso Service Registration que todas as vezes que acontecer um problema é para lançar uma exceção, para o caso do Not Found não é lançada uma exceção, então nós precisamos sempre verificar o result not found. Agora nós precisamos de ter uma implementação também desse Not Found Exception, eu creio que o melhor lugar para isso é no domínio né, uma vez que essa exceção ela pode ser capturada lá pela camada de aplicação e esse projeto de infraestrutura ele não tem acesso à camada de aplicação, senão nós poderíamos colocar lá, mas eu acho que faz sentido nós colocarmos esse Not Found Exception dentro do nosso projeto de domínio, então deixa eu definir aqui dentro, Not Found Exception, até porque essa exceção está relacionada a não encontrarmos um item do nosso domínio lá no nosso repositório e o repositório e uma raiz de agregação são todos componentes de dentro do nosso domínio.

**[03:26]** Vamos colocar essa classe aqui como pública, nós vamos ter aqui essa classe ela estende o comportamento da classe Exception, e aqui nós vamos ter simplesmente um override, nós vamos simplesmente passar uma mensagem customizada para a nossa exceção, eu digo override aqui do construtor tá, então nós vamos remover os usings, beleza, e agora nós podemos importar esse cara aqui dentro. Ótimo, nós podemos também lá no nosso projeto de testes, no delete categoria teste, nós podemos também importar o Not Found Exception, que nós estamos utilizando no nosso Assert, perfeito, lembrando que nós temos que ter o container, o container do Elasticsearch rodando na nossa máquina, perfeito, já está rodando e agora eu consigo fazer o teste, deixa eu só fazer um build aqui, da solução inteira, vamos verificar se nós não temos nenhum problema de compilação, perfeito, todos os projetos compilados, nós já temos aqui um delete categoria que eu já havia testado anteriormente num teste que eu fiz, deixa eu dar um clean, para que a gente não tenha mais esse status de sucesso aqui, beleza, agora sim, agora eu posso executar e vamos verificar se está tudo correto, vamos aguardar aí a finalização da compilação, e beleza, todos os dois testes passaram, o que significa que todo o comportamento do Use Case Delete Category corresponde ao que nós esperamos, espero que você tenha gostado, vejo você na nossa próxima aula.

---

← [Testes de Integração do DeleteCategory](../m05-gateway-de-categorias/f337-m05-a07-testes-de-integracao-do-deletecategory.md) · [Testes de integração do SearchCategory - Testando o filtro](../m05-gateway-de-categorias/f337-m05-a09-testes-de-integracao-do-searchcategory-testando-o.md) →
