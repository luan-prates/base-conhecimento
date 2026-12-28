---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Client authentication job"
aula: 1
titulo: "Job de refresh client authentication"
duracao: "01:21"
status: transcrita
conteudo_id: 13445
video_id: "a70e5922-0470-49be-8a9c-1cfd52d84e40"
temas: []
---

# Job de refresh client authentication

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Client authentication job](f335-m19-client-authentication-job.md)

← [Testes e implementação do removeuserfromgroup](../m18-identity-provider-gateway/f335-m18-a05-testes-e-implementacao-do-removeuserfromgroup.md) · [Configurando o kafka connect](../m20-cdc-event-processor/f335-m20-a01-configurando-o-kafka-connect.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula e bom, vamos passar aqui agora o job que faz a autenticação desse nosso microserviço de tempos em tempos, né, pra garantir que a gente está sempre autenticado. Então eu vou criar um packagezinho aqui chamado job e a gente vai lá no catálogo, né, eu tô com ele aberto aqui, fiz um alt tab e vou copiar o client-credentials-job aqui e aí vou passar pra cá. E aí a gente só vai chamar os caras corretos, mas é isso, né, então agora a gente tem o nosso o nosso job funcional aqui também. Combinado? Vamos rodar nossa aplicação, vamos ver esse job funcionando, ó, tá rodando o modo debug. Como eu tinha removido ele, ou melhor, como não tinha portado ele, depois que passava de três minutos o nosso querido token ele se expirava e não funcionava mais nada que precisava de integração com o keycloak, né, então com o job agora tudo volta a funcionar perfeitamente. Então é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes e implementação do removeuserfromgroup](../m18-identity-provider-gateway/f335-m18-a05-testes-e-implementacao-do-removeuserfromgroup.md) · [Configurando o kafka connect](../m20-cdc-event-processor/f335-m20-a01-configurando-o-kafka-connect.md) →
