---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infraestrutura e categoria"
aula: 14
titulo: "Implementando o método findbyid do gateway de categoria"
duracao: "02:58"
status: transcrita
conteudo_id: 8429
video_id: "75a99f59-4246-460b-bdb1-838e9740bb68"
temas: []
---

# Implementando o método findbyid do gateway de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infraestrutura e categoria](f330-m06-infraestrutura-e-categoria.md)

← [Testes integrados do método findbyid do gateway de categoria](../m06-infraestrutura-e-categoria/f330-m06-a13-testes-integrados-do-metodo-findbyid-do-gateway.md) · [Testes integrados do método findall do gateway de categoria](../m06-infraestrutura-e-categoria/f330-m06-a15-testes-integrados-do-metodo-findall-do-gateway-de.md) →

## Transcrição

**[00:00]** Olá! Dando continuidade aqui então, na aula passada a gente fez o teste aqui do FindByEdge e ele falhou porque a gente ainda não tem implementado esse cara. Então a gente vai implementar. Vamos entrar no nosso CategoryMySQLGateway. Eu entrei aqui apertando o Command Option B, ele vem pra implementação. E hoje ele tá sempre retornando um Optional de Int. Então a gente vai retornar agora a chamada de fato. E aí a gente vai utilizar aqui o Map, um mapezinho que é passar o ToAggregate.

**[00:48]** Então o que é isso aqui? A gente vai até o banco de dados e esse cara vai me retornar um Optional, porque essa informação pode não existir no banco. Se não existir, ele não vai entrar aqui no Map. Se existir, ele vai entrar aqui no Map e converter o que tava no banco para o agregado de categoria. Vamos executar o teste pra garantir que passou. Opa, alguma coisa aqui... Ah tá, é porque o UpdatedJet agora ele vai ser exatamente a mesma coisa, porque a gente não fez uma atualização. Vamos executar novamente. Garantir que é igual. E agora sim ele passou. Bacana.

**[01:35]** A gente pode aproveitar e fazer um outro teste aqui, que é o passando o Empty. Então vamos supor que a gente não cadastrou nada aqui. No banco tem zero, isso aqui também a gente não salvou nada. A gente vai passar um Category de vazio, Empty. E agora a gente não pode chamar mais o Get.

**[02:27]** A gente vai receber o Optional aqui e a gente não precisa mais desse cara, a gente só vai acertar de que ponto isEmpty é True. Agora sim, vamos rodar o nosso teste. A gente está garantindo que se a gente passar um Id qualquer, ele não vai retornar nenhuma excepção e sim um Optional de Empty. Combinado? Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Testes integrados do método findbyid do gateway de categoria](../m06-infraestrutura-e-categoria/f330-m06-a13-testes-integrados-do-metodo-findbyid-do-gateway.md) · [Testes integrados do método findall do gateway de categoria](../m06-infraestrutura-e-categoria/f330-m06-a15-testes-integrados-do-metodo-findall-do-gateway-de.md) →
