---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infraestrutura e categoria"
aula: 13
titulo: "Testes integrados do método findbyid do gateway de categoria"
duracao: "01:52"
status: transcrita
conteudo_id: 8428
video_id: "878f4540-fb44-49e7-b537-51fbb1f6459b"
temas: []
---

# Testes integrados do método findbyid do gateway de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infraestrutura e categoria](f330-m06-infraestrutura-e-categoria.md)

← [Implementando o método deletebyid do gateway de categoria](../m06-infraestrutura-e-categoria/f330-m06-a12-implementando-o-metodo-deletebyid-do-gateway-de.md) · [Implementando o método findbyid do gateway de categoria](../m06-infraestrutura-e-categoria/f330-m06-a14-implementando-o-metodo-findbyid-do-gateway-de.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula e na aula de hoje a gente vai implementar o TDD do FindById, perfeito? Então vamos lá, eu já tô aqui no meu CategoryMySQL GatewayTest, né, eu vou copiar esse cara aqui do Update porque a gente vai utilizar algumas partes dele. Então, given a, deixa eu copiar aqui, a valid prepersisted in validCategoryId, when calls findById should return category. Ok, então a gente tem aqui o expectedNameDescription, esses caras a gente pode utilizar aqui, não tem problema.

**[00:51]** E o executive, a gente vai garantir que não tem nenhuma informação no banco, a gente vai criar e garantir que agora só tem uma, que é essa que a gente acabou de criar. E esse cara aqui a gente não precisa, nem esse Update, a gente vai chamar o findById, passando a category.getId.get, né, então actualCategory, a gente vai continuar fazendo o assert que no banco só tem um ainda, afinal a gente tá entendendo que é um find, não um create. E aí a gente vai fazer um assert do que voltou, né, esse cara aqui a gente não precisa mais, a gente só precisa deste dito cujo aqui. Então vamos executar o nosso teste, ele vai passar, ele vai falhar, né, porque a gente não tem a implementação do findById ainda, que é a implementação que a gente vai fazer na aula seguinte.

**[01:47]** Então, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Implementando o método deletebyid do gateway de categoria](../m06-infraestrutura-e-categoria/f330-m06-a12-implementando-o-metodo-deletebyid-do-gateway-de.md) · [Implementando o método findbyid do gateway de categoria](../m06-infraestrutura-e-categoria/f330-m06-a14-implementando-o-metodo-findbyid-do-gateway-de.md) →
