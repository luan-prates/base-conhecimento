---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure cast-member"
aula: 7
titulo: "Implementando o método create do gateway de castmember"
duracao: "03:25"
status: transcrita
conteudo_id: 9114
video_id: "e4e51702-c834-4725-946d-b97ca5e85030"
temas: []
---

# Implementando o método create do gateway de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure cast-member](f330-m18-infrastructure-cast-member.md)

← [Testes integrados do método create do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a06-testes-integrados-do-metodo-create-do-gateway-de.md) · [Testes integrados do método update do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a08-testes-integrados-do-metodo-update-do-gateway-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai implementar o save de fato, porque a gente fez o testezinho aqui e ele tá quebrando. Então a gente vai terminar agora o save. Vamos fazer o TDD, a implementação. Então, aqui a gente tem dois métodos, o create e o update. Eles, no fim, acabam convergindo, funilando pro mesmo método que é o save do próprio repository. Então eu vou fazer o seguinte, eu vou implementar aqui e vou extrair pro método que vai ser reutilizado lá no update quando o momento chegar. Igual fizemos pros outros gates também. Então, qual que é a implementação desse cara, né? DiscastMemberRepositorySave. A gente vai mandar salvar. Com quem? CastMember, JPA Entity from a CastMember. E depois, porque esse cara retorna um JPA Entity, a gente vai chamar o toAggregate. Beleza? Só que esse cara vai ser a mesma implementação pro update.

**[01:15]** Então a gente vai extrair pra um método. Eu tô apertando aqui option comand M pra method e aí a gente vai chamar aqui o save. Esse cara é um final. Beleza, eu vou mover ele aqui pra baixo. Então, o create tá chamando o save que tá lá embaixo. Você pode estar se perguntando, né? E o arroba transactional? Abrir um escopo transacional? Bom, a gente pode abrir um escopo transacional aqui no create. É sempre em métodos públicos porque o escopo transacional é aberto dentro de um proxy A ou P, lembre-se disso. Então se eu colocar aqui, o arroba transactional não vai funcionar. Só que o próprio save, a implementação do save aqui, ele já tem o transactional. E como eu não tenho nenhuma outra transação que eu quero que vá junto, então eu não preciso colocar nada. O transactional já vem aqui por padrão. Beleza, então vamos executar aqui os nossos testes de novo. Eu vou executar todos os testes da nossa classe e eu espero que agora esse nosso método passe corretamente. Show de bola. Então os dois passaram corretamente aqui. Você pode estar se perguntando também, né? Por que a gente não cria um cenário infeliz onde não passa um type? Porque basicamente não vai ser o repositório que a gente vai estar testando, mas sim o nosso Cast Member Type aqui porque ele já valida se a gente passar um nome inválido ou um tipo inválido. Lembra? Dentro aqui do nosso Cast Member a gente chama o Self Validate que ele chama o Cast Member Validate e a gente valida o nome e valida o type. Então já

**[03:01]** meio que garante aí. Mas é claro, a gente poderia também fazer um teste específico direto para a classe do repositório, né? Fazendo algum teste. Mas como a gente já valida aqui, então a gente já garante que no domínio ele está validado. Beleza. Então é isso. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Testes integrados do método create do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a06-testes-integrados-do-metodo-create-do-gateway-de.md) · [Testes integrados do método update do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a08-testes-integrados-do-metodo-update-do-gateway-de.md) →
