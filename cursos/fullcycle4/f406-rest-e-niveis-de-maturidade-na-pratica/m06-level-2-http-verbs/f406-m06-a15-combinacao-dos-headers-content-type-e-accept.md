---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Level 2 - HTTP Verbs"
aula: 15
titulo: "Combinação dos headers Content-Type e Accept"
duracao: "01:49"
status: transcrita
conteudo_id: 14807
video_id: "b3ab7e4b-76de-406c-abcf-0dd1842138c3"
temas: []
---

# Combinação dos headers Content-Type e Accept

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Level 2 - HTTP Verbs](f406-m06-level-2-http-verbs.md)

← [Content negotiation - Accept](../m06-level-2-http-verbs/f406-m06-a14-content-negotiation-accept.md) · [Entendendo verbo OPTIONS e o CORS](../m06-level-2-http-verbs/f406-m06-a16-entendendo-verbo-options-e-o-cors.md) →

## Transcrição

**[00:00]** Salve Deus, beleza? Continuando essa saga aqui no nosso curso de REST, eu queria reservar essa aula justamente agora que a gente sabe ali do Content Type e do Accept, que eles fazem parte da negociação de conteúdo, para poder frisar algo que talvez você não tenha percebido, que é justamente essa beleza do vocabulário do REST, porque o Accept e o Content TypePE eles não são verbos exclusivos, ou seja, eu não vou usar somente um ou outro. Eu posso usar os dois ao mesmo tempo, né? Então eu posso ter um CONTENT TYPE, que às vezes eu estou enviando um application FORMURL encoded, mas a resposta eu quero um text barra CSS.

**[00:49]** E aqui é justamente a combinação desses headers que foi pensado lá atrás na criação do protocolo HTTP para que justamente a gente tivesse essa facilidade de troca de informações, sem que a gente tenha que fazer coisas na URL ou tenha que passar um BOR informando. Os headers são flexíveis. A qualquer momento podem ser criados novos headers, nós podemos criar headers personalizados. Eu posso enviar um tipo de conteúdo e requisitar um totalmente diferente, não tem necessariamente uma regra, eu posso enviar um JSON receber um XML, enviar um XML receber um JSON enfim, conforme for da comunicação entre as duas aplicações, tá, então você já tinha parado pra pensar nisso, né, é muito legal quando você começa a enxergar e ver essas coisas funcionando, então vamos continuar nossa saga,

---

← [Content negotiation - Accept](../m06-level-2-http-verbs/f406-m06-a14-content-negotiation-accept.md) · [Entendendo verbo OPTIONS e o CORS](../m06-level-2-http-verbs/f406-m06-a16-entendendo-verbo-options-e-o-cors.md) →
