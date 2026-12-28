---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Gateway de Membros de Elenco"
aula: 5
titulo: "Testes de Integração do DeleteCastMember"
duracao: "03:37"
status: transcrita
conteudo_id: 12701
video_id: "23f7b7ad-5771-4e45-a17c-c213e751f814"
temas: []
---

# Testes de Integração do DeleteCastMember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Gateway de Membros de Elenco](f337-m15-gateway-de-membros-de-elenco.md)

← [Implementação do SaveCastMember](../m15-gateway-de-membros-de-elenco/f337-m15-a04-implementacao-do-savecastmember.md) · [Implementação do DeleteCastMember](../m15-gateway-de-membros-de-elenco/f337-m15-a06-implementacao-do-deletecastmember.md) →

## Transcrição

**[00:00]** Olá, sejam muito bem-vindos a mais uma aula aqui do nosso curso e na aula de hoje nós iremos criar os testes de integração para o Delete Cast Member. Nós precisamos verificar se quando nós enviamos um ID de um documento que existe lá no Elasticsearch esse documento foi de fato excluído e quando nós enviamos um ID que não existe no Elasticsearch, nós precisamos de receber uma exceção. O nosso use case precisa lançar uma exceção dizendo que aquele ID não existe. Então vamos lá, vamos abrir aqui o projeto de testes de integração, nós iremos criar aqui um novo diretório na pasta Cast Member, nós teremos agora o Delete Cast Member e aqui dentro nós teremos simplesmente uma classe que será a classe de testes mesmo. Nós não precisamos de uma classe de fixture para esse cenário porque o nosso input é muito simples, ele é simplesmente o ID, então nós não precisamos gerar massa de teste nem nada do tipo. Na verdade nós precisamos gerar massa de teste para nós salvarmos o Elasticsearch, porém nós já temos isso na nossa fixture base, não precisamos de nada específico para o Delete Cast Member.

**[01:02]** E bom, a ideia é nós seguirmos aqui a mesma lógica do Delete Category, se nós dermos uma olhada nós temos exatamente os dois cenários que eu mencionei, então exclusão de uma categoria quando nós recebemos um ID existente e nesse caso nós excluímos a categoria. Aqui a única coisa que nós fazemos é, nós criamos uma lista aleatória com categorias aleatórias como um exemplo, indexamos essas categorias lá no Elasticsearch, nós criamos o input passando o ID de uma dessas categorias que foram criadas como exemplo, enviamos para o User Case utilizando o Mediator, então nós verificamos que não existe nenhum documento lá no Elasticsearch com esse ID específico. O outro cenário que nós temos é quando nós enviamos um ID que não existe, então nesse caso nós esperamos que uma exceção, melhor dizendo, seja lançada.

**[01:54]** Nós começamos aqui da mesma forma, onde nós geramos uma lista de exemplo, uma massa de teste, nós indexamos essas categorias, mas nós criamos o input com um ID aleatório que não é nenhum dos IDs gerados aqui na nossa massa de teste. Nesse caso nós esperamos que ao chamar o nosso User Case utilizando o Mediator, seja lançada uma exceção do tipo Not Found Exception com a mensagem Category, o ID da categoria e Not Found, beleza? Nós temos aqui o Dispose para garantir que sempre que um cenário é executado a gente exclua todos os documentos que foram inseridos lá no Elasticsearch. A ideia para o Delete Cast Member é exatamente a mesma, então nós vamos copiar essa implementação, nós vamos substituir aqui dentro do Delete Cast Member e vamos fazer aquela substituição de Category por Cast Member. Então todas as ocorrências de Category agora serão substituídas por Cast Member.

**[02:52]** Vamos verificar se nós temos aqui Categories no plural, não temos. Temos aqui um Categories com letra minúscula, então vamos colocar Cast Member também com letra minúscula e é isso, eu acho que nós não precisamos mais alterar nada. Vamos importar aqui os Usings que estão faltando, beleza? Aparentemente não temos nenhum erro, né? Acho que está tudo certo, acho que não precisamos alterar mais nada. E dessa forma nós finalizamos a implementação dos nossos testes, né? São muito simples, na verdade nós já criamos esse tipo de teste várias vezes e é por isso que eu não vou entrar em muitos detalhes e digitar linha a linha aqui, tá? Espero que você tenha gostado e nós nos vemos na nossa próxima aula, onde nós iremos de fato criar a implementação do nosso repositório.

---

← [Implementação do SaveCastMember](../m15-gateway-de-membros-de-elenco/f337-m15-a04-implementacao-do-savecastmember.md) · [Implementação do DeleteCastMember](../m15-gateway-de-membros-de-elenco/f337-m15-a06-implementacao-do-deletecastmember.md) →
