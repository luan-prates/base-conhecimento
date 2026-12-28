---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure cast-member"
aula: 16
titulo: "Injetando a implementação do gateway nos casos de uso"
duracao: "03:00"
status: transcrita
conteudo_id: 9123
video_id: "2e503205-8712-4d51-810b-c636df082baf"
temas: []
---

# Injetando a implementação do gateway nos casos de uso

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure cast-member](f330-m18-infrastructure-cast-member.md)

← [Implementando o método findall do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a15-implementando-o-metodo-findall-do-gateway-de.md) · [Testes integrados do caso de uso de criação de castmember](../m19-teste-de-integracao-usecase-castmember/f330-m19-a01-testes-integrados-do-caso-de-uso-de-criacao-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai configurar os nossos casos de uso para usarem o nosso Gateway, a implementação do nosso Gateway que a gente fez agora. Lembra que a gente está fazendo a configuração de injeção na mão? Aqui está o exemplo da categoria, então a gente vai fazer a mesma coisa para o Cast Member. Então, bora lá! useCase.config. Arroba, Configuration, Private Final Cast Member Gateway, né, porque a gente está usando esse cara para todos os casos de uso. Objects.requiresNonNude Beleza, e aqui finalzinho. Tá bom, então a gente já tem aqui a nossa injeção, agora a gente pode sair criando. Vamos aqui abrir para lembrar quais são todos os nossos casos de uso. Beleza, então, bora lá!

**[01:06]** public createCastMemberUseCase, createCastMemberUseCase, return new default createCastMemberUseCase Beleza, public deleteCastMemberUseCase, return new default deleteCastMemberUseCase Passando aqui o gateway. Beleza, public getCastMemberByIdUseCase, return new default getCastMemberByIdUseCase Bacana, public listCastMemberUseCase, return new default listCastMemberUseCase Passando o CastMemberGateway. Bacana, e por último, public updateCastMemberUseCase return new default updateCastMemberUseCase, e aqui a arroba bem bacana.

**[02:30]** Então, todos eles configurados. Vamos rodar aqui o nosso main class, o nosso método main para ver se a aplicação sobe corretamente. Bootstrapping, starting Hikari, initializing, excelente! Então a nossa aplicação subiu, levou 10 segundos, mas subiu, então os bins estão configurados corretamente. Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Implementando o método findall do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a15-implementando-o-metodo-findall-do-gateway-de.md) · [Testes integrados do caso de uso de criação de castmember](../m19-teste-de-integracao-usecase-castmember/f330-m19-a01-testes-integrados-do-caso-de-uso-de-criacao-de.md) →
