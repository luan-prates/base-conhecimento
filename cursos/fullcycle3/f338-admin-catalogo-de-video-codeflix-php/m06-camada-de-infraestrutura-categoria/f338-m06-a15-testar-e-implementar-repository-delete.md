---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Camada de infraestrutura categoria"
aula: 15
titulo: "Testar e implementar repository delete"
duracao: "04:50"
status: transcrita
conteudo_id: 7741
video_id: "f8481b64-7dc6-44ce-98ba-b8d15e68c833"
temas: []
---

# Testar e implementar repository delete

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Camada de infraestrutura categoria](f338-m06-camada-de-infraestrutura-categoria.md)

← [Criar implementação repository update](../m06-camada-de-infraestrutura-categoria/f338-m06-a14-criar-implementacao-repository-update.md) · [Teste de integração do usecase de criação](../m07-testes-integracao-usecases-categorias/f338-m07-a01-teste-de-integracao-do-usecase-de-criacao.md) →

## Transcrição

**[00:00]** Então agora o que nós vamos fazer? A gente vai criar o nosso teste de integração, lá trabalhar com o delete da categoria, que é da nossa camada de infra, e também a gente vai fazer a implementação. Acho que dá pra fazer tudo na mesma aula, já que é algo mais simples. Ok, então vamos começar pelo teste, vou abrir aqui o nosso interface, categoria repositor interface, e nós vamos implementar a Scala. Veja que a gente recebe o id da categoria que é pra deletar e retorna simplesmente um frulo falso, indicando que você deletou ou não. Nesse caso aqui eu não preciso retornar a categoria que foi deletada porque não faz sentido, ela já não existe mais no banco. Eu até poderia retornar, poderia, mas concordar que ela não existe mais no banco, então por que eu vou retornar algo que não existe? Até mesmo porque no responso depois da API, que é o próximo passo, eu vou dar um staticode de 204, not complete. Então perceba que a gente tem esses pontos. Legal, então feito esse disclaimer, bora pra próxima. Vamos lá no nosso teste, nosso teste Feature, App, categoria, teste aqui, categoria repositor, teste. Então eu vou fazer o primeiro teste com isso aqui, vou até copiar, será que é a mesma coisa? Porque é a mesma estratégia lá do nosso update. Eu posso mostrar que já recuperou a categoria que eu vou deletar, mas e se eu não tiver, por exemplo, passado um id inválido? Então é interessante a gente testar isso. E o nosso delete, eles falam exception caso não encontre a categoria que é pra deletar. Vamos filmar aqui, teste delete, id not found, aqui nós vamos chamar, eu crio uma entidade, não precisa ser uma entidade, na realidade é que eu só recebo o id, fica até mais fácil pra gente. Então eu vou chamar o método delete, e aqui eu vou passar um

**[01:42]** id fake. Então eu vou passar um id fake, que não existe. Então logo ele tem que falar um exception, que é justamente nosso not found exception. Esse branco aqui, eu poderia até verificar o tipo de mensagem que ele tornou, por exemplo. Eu vou pegar, not found, assim eu estou garantindo que minha implementação precisa instalar um exception com essa mensagem. Um disclaimer mesmo, eu não vou validar esse nível não, só instalar exception pra mim já está ok. O próximo agora. Vou realmente deletar a categoria. Então agora a gente chama aqui o nosso delete, eu responso. Tem que passar uma categoria que existe, então tem que dar uma categoria nova no DB. Pego o nosso módulo, crio uma nova categoria.

**[02:54]** Agora eu passo uma categoria que realmente existe no banco. Vou quebrar aqui mais um, então eu passo um disso. Assert true, ou seja, se o retorno for true, está ok. Realmente deletou. Se retornar falso é porque está errado alguma coisa e a pressão não é certa mesmo. Legal? O teste está pronto, bora para fazer a implementação. Implemento de app, repositor, eloquent, categoria eloquent repositor. Vamos criar aqui o nosso, já temos uma delete, eu só vou fazer este teste, ou seja, verificar se a categoria existe ou não. Se a categoria não existir, o restore é certo já, com a mensagem que eu peguei no smartphone. E aqui eu posso, já poderia dar a tela aqui em cadeia, ou seja, já chamar aqui o delete, mas eu não vou fazer isso, vou fazer aqui para ficar separadinho. Deleto esta categoria do banco e no final eu simplesmente retorno, posso retornar este aqui, já que o meu retorno foi falso. A implementação está ok, os testes estão ok, vou dar um CTRL ALT L para rodar o arquivo inteiro e passou. Então estou deletando com certeza aqui a nossa categoria do banco.

**[04:28]** Obviamente você pode fazer uma nova consulta no banco através do Asset Database e verificar que este value não existe no banco, mas se não existir, o próprio eloquent por si só, ele vai se tornar um exception, você vai retornar um falso indicando que não conseguiu deletar e logo ele se torna um exception no nosso teste. Então de certa forma está sim bem validado. Então é isso aí e bora para a próxima.

---

← [Criar implementação repository update](../m06-camada-de-infraestrutura-categoria/f338-m06-a14-criar-implementacao-repository-update.md) · [Teste de integração do usecase de criação](../m07-testes-integracao-usecases-categorias/f338-m07-a01-teste-de-integracao-do-usecase-de-criacao.md) →
