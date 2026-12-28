---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "API Rest"
aula: 2
titulo: "Api listar categoria pelo id"
duracao: "04:11"
status: transcrita
conteudo_id: 11211
video_id: "7d60656c-1591-4579-85e0-b221e787dc67"
temas: []
---

# Api listar categoria pelo id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [API Rest](f339-m11-api-rest.md)

← [Api de categorias listar](../m11-api-rest/f339-m11-a01-api-de-categorias-listar.md) · [Interceptar handlers de exceptions](../m11-api-rest/f339-m11-a03-interceptar-handlers-de-exceptions.md) →

## Transcrição

**[00:00]** Por opção mesmo, eu acho mais interessante a dinâmica da nossa API para quando bater no nosso projeto, como ele é um projeto que não vai ter a parte visual, se a gente não trabalha evidenciamente com o nosso modelo MVC então eu posso excluir essa parte. Então para isso vamos mudar a dinâmica aqui do projeto, o menu de App, Providers, Autos as Providers, a gente já tinha dito isso antes, uma alternativa que a gente podia fazer então remova essa parte aqui ó, para não utilizar mais rotas do tipo Web e eu posso atirar esse prefixo. Esse Middleware API é importante porque ele tem uma série de validações, como por exemplo, se eu tento fazer várias regressões nos endpoints da API ele tem alguns Middlewares de segurança, ou seja, tem um mecanismo de segurança que bloqueia o mesmo IP quando faz várias regressões no mesmo endpoint beleza, aqui está ok, nosso endpoint está certo, e é isso, aqui ó eu posso ver aqui a quantidade de regressões por minuto, apenas 60 perfeito agora se eu acesso aqui o nosso postman, esse que já não vai existir mais vou dar um 404, atual, agora eu posso simplesmente tirar aqui ó, beleza, isso simplesmente vai colocar o host 81 e ele dá um responso de sucesso só para mostrar que realmente está respondendo certinho vou fazer um feat aqui e agora então a gente vai criar o nosso próximo endpoint, vamos criar o nosso endpoint aqui para listar uma categoria, única categoria a gente vai receber o id da categoria, vamos listar um de categoria, eu vou chamar de categoria id, tanto faz

**[01:41]** e vamos chamar o nosso método show vamos criar o nosso método show vou aplicar esse cara aqui, vamos usar o nosso método show, aqui eu vou receber um id que no caso a gente chamou de categoria, eu vou chamar de id, ele é do tipo string e aqui a gente injeta o nosso use case, que é o get, categoria, use case, beleza no endpoint aqui a gente não passa esse input, categoria, a gente passa agora um input, categoria eu só importei esse cara aqui de frente porque a gente vai conseguindo deixar mais simples os imports aqui não tem nada de errado, fazia do jeito que estava fazendo, mas assim fica melhor legal a gente passa um input, categoria, use case, aí os parâmetros que ele espera aqui é um id um id, a gente passa o nosso categoria no final ele me responde aqui, um objeto, o próprio objeto de saída a gente conferir aqui o que esse cara me resolve, ele envolve um objeto disso aqui então agora aqui, no retorno na collection mais, a gente faz um retorno new categoria resource, onde eu passo esse response pra lá beleza, tá feito, simples, mais simples do que impossível

**[03:21]** e vamos testar aqui, então eu vou pegar todas as categorias trouxe aqui tudo bonitinho, então eu vou pegar aqui uma categoria específica, elege ela vou brincar com a nova guia e vou listar essa categoria aqui em especifico olha só, ele funcionou com sucesso, eventualmente eu passo alguma que não existe, se eu passar mais valores aqui como esse cara aqui vem do elasticsearch, então ele consegue trazer esse mesmo mas se eventualmente eu trouxer alguma que não existe deixa eu passar aqui um valor totalmente inválido ele já trouxe um erro 500, porque foi uma exception que estourou, que depois a gente vai trabalhar nessa exception entity not found exception, mas enfim, quando eu passo um valor correto, ele já traz pra mim certamente exatamente como tem que ser, então é isso aí e bora continuar

---

← [Api de categorias listar](../m11-api-rest/f339-m11-a01-api-de-categorias-listar.md) · [Interceptar handlers de exceptions](../m11-api-rest/f339-m11-a03-interceptar-handlers-de-exceptions.md) →
