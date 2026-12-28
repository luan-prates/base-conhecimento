---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Infra de Planos"
aula: 18
titulo: "Melhorando o convert array to stdclass com casting"
duracao: "02:00"
status: transcrita
conteudo_id: 13203
video_id: "81599f42-c94d-4417-a37f-0d9adfc774bd"
temas: []
---

# Melhorando o convert array to stdclass com casting

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Infra de Planos](f340-m09-camada-de-infra-de-planos.md)

← [Validando e convertendo os items paginados em stdclass](../m09-camada-de-infra-de-planos/f340-m09-a17-validando-e-convertendo-os-items-paginados-em.md) · [Implementando e testando o total por página](../m09-camada-de-infra-de-planos/f340-m09-a19-implementando-e-testando-o-total-por-pagina.md) →

## Transcrição

**[00:00]** Vou usar uma refatoração bem simples aqui, mas que vai ser bem significativa neste carinha aqui, o nosso Convert Array de Raster Declass. Ao invés de ter que percorrer item por item aqui, o que nós poderíamos fazer? A gente pode simplesmente fazer um casting, convertendo o valor para um tipo objeto, que no final das contas é um Raster Declass. Ao invés de ter que fazer tudo isso daqui, pegar propriedade por propriedade, criar o Key, o Vari, Key, e funcionou legal, eu posso simplesmente fazer isso aqui. A gente tem o nosso item. Esse item é o próprio Model. Eu posso converter isso aqui para Array. Uma vez que eu converti isso para Array, eu posso fazer o casting dele aqui para objeto.

**[00:48]** Olha que legal! E agora, eu posso simplesmente fazer um ArrayPush e resolver isso. Essa aqui vai ser a ideia, então o que eu posso fazer? Vou remover tudo isso aqui, fazer um clean. Veja que a gente pensar aqui dá uma solução interessante. Então, return. Eu faço um ArrayMap. Depois eu passo a nossa cláusula aqui, a nossa function, e aqui eu passo os itens. Eu vou percorrer cada item. Então, fn, var function, item. Então, a gente tem cada item. E para cada item, eu faço aquele casting. Então, eu faço aqui, ao invés de retornar essa declase, eu faço um casting de objeto para o nosso item.

**[01:34]** Primeiro eu transformo ele em Array. E a partir do momento que eu transformo ele em Array, eu consigo fazer o casting para o objeto. Então, apenas isso. E você pode ver aqui o dd de novo. Mas a ideia aqui é que a gente debugue isso e continue passando. Então, veja que com a refatoração simples, a gente faz total diferença. Com a única linha, a gente conseguiu resolver este caso aqui com muita maestria. É isso aí, e bora continuar.

---

← [Validando e convertendo os items paginados em stdclass](../m09-camada-de-infra-de-planos/f340-m09-a17-validando-e-convertendo-os-items-paginados-em.md) · [Implementando e testando o total por página](../m09-camada-de-infra-de-planos/f340-m09-a19-implementando-e-testando-o-total-por-pagina.md) →
