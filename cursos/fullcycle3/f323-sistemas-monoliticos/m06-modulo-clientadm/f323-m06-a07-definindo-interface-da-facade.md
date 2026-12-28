---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Módulo ClientAdm"
aula: 7
titulo: "Definindo interface da facade"
duracao: "06:28"
status: transcrita
conteudo_id: 8634
video_id: "e6d1af9a-8aec-4bc0-9b06-748608b24c31"
temas: []
---

# Definindo interface da facade

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Módulo ClientAdm](f323-m06-modulo-clientadm.md)

← [Implementando Add no ClientRepository](../m06-modulo-clientadm/f323-m06-a06-implementando-add-no-clientrepository.md) · [Implementando Add da Facade](../m06-modulo-clientadm/f323-m06-a08-implementando-add-da-facade.md) →

## Transcrição

**[00:00]** Bom pessoal, vamos então continuar o nosso vídeo, mas antes de a gente ir direto para as nossas façades, eu não esqueço, a gente tinha tido problema na hora de testar as nossas datas e na realidade o erro estava escancarado. Quando você vai trabalhar com data, você manda ele testar aqui com toStrictEqual, e então aí a parada funciona, legal? Então basicamente foram essas mudanças, deixa eu rodar um npm test aqui, para não me deixar mentir, tá passando bonitão, a minha mudança foi de toEqual para toStrictEqual, legal? Porque ele faz o parciamento das datas, mas o que ele quer é fazer a comparação da data em si, desse hash que ele gera, então tem que ser toStrictEqual, legal?

**[00:54]** Legal, seguinte agora, nosso próximo desafio aqui vai ser o que? Vai ser criar nossa façade, ou seja, a faixada onde outros sistemas vão se comunicar com a gente, legal? Então o que eu vou fazer? Eu vou criar aqui, quando eu falo outros sistemas, nesse caso são outros módulos, mas eventualmente a gente poderia receber uma requisição de um outro sistema, bater na nossa façade antes de cair no nosso caso de uso, ou qualquer coisa desse tipo, tá? Então o que eu vou fazer aqui, meu povo? Eu vou criar um arquivo que vai ser o nosso client-adm.façade.interface.test, o que esse arquivo vai fazer?

**[01:43]** Ele vai definir a nossa façade, ou seja, como que as pessoas vão se comunicar com a gente, e para isso a gente precisa de ter DTOs, agora olha só, e novamente eu quero colocar isso na sua cabeça, eu vou pegar o DTO de AddClient e vou copiar, olha só, eu vou pegar o DTO de FindClient e vou copiar, e a minha mudança aqui vai ser o nome, eu vou colocar AddClientFaçadeInputDTO, AddClientFaçadeDTO, o output eu não preciso, eu preciso do FindClientFaçadeInputDTO e o FindClientFaçadeOutputDTO.

**[03:02]** E agora vem a questão mais polêmica, Wesley, você só copiou esses caras, só mudou de nome, os campos são os mesmos Wesley, porque você ao invés de utilizar os DTOs que você já criou, que tem os mesmos campos, você está criando outros caras aqui? Pessoal, novamente, Single Responsibility Principle, SRP, as coisas elas precisam ter uma única responsabilidade, e por incrível que pareça, apesar de os DTOs terem os mesmos campos, eles têm responsabilidades diferentes, um é ser DTO da façade, outro é ser DTO do caso de uso, mas Wesley, eles são iguais, eles são iguais agora, mas e se eles mudarem?

**[03:57]** Então a primeira coisa que eu sempre quero que você lembre, na hora que a gente está falando em princípio da responsabilidade única, é o seguinte, se algo pode mudar por razão diferente, significa que eles têm responsabilidades diferentes, e se eles têm responsabilidades diferentes, eles têm que ser separados, então isso aqui para a gente parece duplicação de código, e é, mas é uma duplicação de código necessária ao ponto de gerar responsabilidades separadas para camadas diferentes da nossa aplicação. Iria funcionar se eu colocasse o DTO do use case aí?

**[04:44]** Iria, mas se um dia aumentar um campinho no DTO do use case e não aumentar na façade, aí começa aquelas gambiarras, entendeu? Então eu já prefiro fazer essa separação, deixar muito claro o que é cada coisa, legal? Então com isso agora, o que a gente vai fazer? A gente vai criar a nossa interface da nossa façade, export default interface, client ADM façade interface, e aqui a gente vai ter os dois métodos, o add e o find, o add e o find aqui para mim, e vamos ver, add client façade input DTO, e não retorna nada, e o find, ele recebe um ID e retorna o output, legal?

**[05:32]** Wesley, por que essa interface é importante? Porque eu posso ter várias fachadas, eu posso ter implementação de várias fachadas, e basta eu mudar essa implementação, eu vou fazer a consulta diferente em outro módulo, em outro lugar, em outro sistema, inclusive. Por isso que esse contrato é interessante, ele é importante, porque os outros módulos que vão chamar essa fachada precisam saber dessa interface, precisam saber que ele vai poder utilizar e contar com essa interface, legal? Então esse vídeo é curto, eu só queria marcar esse ponto aqui referente à nossa princípio da responsabilidade única e etc, no próximo vídeo a gente termina a implementação da façade com os testes, e por último a gente faz a factory e passamos a régua nesse nosso módulo de client ADM, vamos nessa!

---

← [Implementando Add no ClientRepository](../m06-modulo-clientadm/f323-m06-a06-implementando-add-no-clientrepository.md) · [Implementando Add da Facade](../m06-modulo-clientadm/f323-m06-a08-implementando-add-da-facade.md) →
