---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Camada de infraestrutura categoria"
aula: 10
titulo: "Testar repository pagination"
duracao: "04:36"
status: transcrita
conteudo_id: 7736
video_id: "e84b0577-9fa5-4aa2-a656-becac15c8078"
temas: []
---

# Testar repository pagination

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Camada de infraestrutura categoria](f338-m06-camada-de-infraestrutura-categoria.md)

← [Testar e implementar repository findall](../m06-camada-de-infraestrutura-categoria/f338-m06-a09-testar-e-implementar-repository-findall.md) · [Implementar repository pagination e presenter](../m06-camada-de-infraestrutura-categoria/f338-m06-a11-implementar-repository-pagination-e-presenter.md) →

## Transcrição

**[00:00]** Agora então nós vamos fazer a nossa implementação para paginação, e esse caso aqui é um pouco mais delicado. A questão do teste é relativamente simples, mas a implementação em si tem vários detalhes que a gente tem que se atentar aqui, justamente para respeitar os limites arquiteturais. Então, primeira coisa, fazer o nosso teste, vamos abrir a nossa interface, vamos testar o nosso paginate, e vamos testar esse caso, vamos dentro de testes, features, vamos aqui no nosso teste paginate, então eu vou criar aqui, teste paginate, o nome que eu coloquei para o teste é paginate, então o nome de teste é paginate.

**[00:50]** Então, o nosso teste vai ser relativamente simples, eu vou inserir alguns registros aqui, por exemplo, vou inserir agora 100 registros, eu não vou testar, por exemplo, se está retornando 15, 20, eu gosto de testar página por página, mas isso faz mais sentido a gente testar esse tipo, ou seja, esse nível, testar filtros, etc, no teste de end-to-end, faz mais sentido. O ideal mesmo é a gente testar a integração, para ver se está certinho. Se o tipo de data está retornando, está retornando certinho. Esse aqui, por exemplo, pode ser verificado se está retornando no array, a gente sabe que está. Eu até fiz o count aqui, mas é só para testar o tipo mesmo. Então, o próximo teste, eu vou inserir as categorias, vou pegar o nosso imóvel, vector, vou inserir aqui, por exemplo, 20 registros.

**[01:48]** A partir desse momento eu tenho 20 registros no banco, e agora eu pego o nosso repositor, o nosso paginate, o response, então observe que eu especifico aqui que eu tenho que retornar exatamente um tipo paginate interface, então eu vou verificar isso, se realmente retorna esse paginate interface. Então, a certa instância esperada é do tipo paginate interface, e como é do tipo paginate interface, a gente tem todos os dados aqui, por exemplo, o nosso paginate interface, a gente tem o total, ou seja, o total de itens, eu posso verificar esses valores também.

**[02:42]** Eu tenho os próprios itens, ou seja, os itens paginados, por exemplo, se a paginação for por 15, nós teremos os primeiros 15 registros, depois mais 15, assim por diante, o total geral, a última página, a primeira página, a página atual, o total pay, o to, o from, enfim, tem tudo isso. O que mais eu posso testar? Option, this, asset count, miss asset count aqui, veja o primeiro esperado, a quantidade esperada, por exemplo, vai ser 15, vou deixar a quantidade full, como eu tenho 20 registros, então vai passar, se eu deixo as primeiras 4 registros, aí só tem uma página, aí você pode testar tudo isso.

**[03:33]** Mas, especificamente, a gente tem que testar isso no teste end-to-end. Tem que fazer um total de 15, se eu pegar o nosso response, itens, aqui, fez o mesmo, um método itens, isso. Perfeito. Eu também poderia utilizar o total, para ver se o total realmente é 20, porque esse total a gente está passando aqui, mas está ok. Não vou utilizar essa variável, deixo assim. O próprio paginação em si é bem delicado, então não vou fazer nessa aula, vou deixar isso para a próxima aula, que eu acho que vai ficar mais interessante para a gente fazer esse teste lá, porque ele tem bastante detalhezinhos que são bem cruciais, se não se der erro nele, é gigantesca, tem que ter um ponto de atenção muito grande, embora a gente esteja verificando aqui, ou seja, o teste está segurando muita coisa, a implementação agora que realmente conta muito.

---

← [Testar e implementar repository findall](../m06-camada-de-infraestrutura-categoria/f338-m06-a09-testar-e-implementar-repository-findall.md) · [Implementar repository pagination e presenter](../m06-camada-de-infraestrutura-categoria/f338-m06-a11-implementar-repository-pagination-e-presenter.md) →
