---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure de video"
aula: 12
titulo: "Refatorando nome da tabela de category"
duracao: "03:07"
status: transcrita
conteudo_id: 9772
video_id: "61932d26-e205-4154-8753-223f5f62d36f"
temas: []
---

# Refatorando nome da tabela de category

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure de video](f330-m24-infrastructure-de-video.md)

← [Criando as undo migrations das entidades de video](../m24-infrastructure-de-video/f330-m24-a11-criando-as-undo-migrations-das-entidades-de-video.md) · [Implementando o método create do gateway de video](../m24-infrastructure-de-video/f330-m24-a13-implementando-o-metodo-create-do-gateway-de-video.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E aproveitando que a gente está na pegada de mexer com as tabelas, vamos aproveitar e dedicar um tempinho só pra gente corrigir essa tabela aqui, que estava como Category no singular, mas está tudo no plural, então vamos também colocar ela no tudo que é Category no plural, então aqui, por exemplo, no do Genre, References, Categories, ok, aqui, por exemplo, Categories, e aqui Category, Category, ok, agora, além disso, a gente tem que mexer também lá na Category JPA Entity, que aqui está no singular, vai para o plural, perfeito, vou aproveitar e já colocar esse cara aqui também só pra manter o padrão das outras, então vamos ver aqui, Gradle Flyway Clean, vamos limpar tudo, vamos migrar de novo pra garantir que os scripts ainda estão funcionando, mesmo depois de renomear a tabela, beleza, os scripts migraram com sucesso, então tá tudo ok, vamos rodar os testes aqui agora pra gente ver que na parte de infraestrutura, que é onde tem os testes integrados, ele

**[01:43]** vai continuar passando. Perfeito. Bom, já praticamente passou, né, mas agora vão rodar os testes end-to-end, que são os que sobem o container e executam os testes em cima, então é o mais certeiro, mais garantia, aí, de Cast Member, end-to-end, opa, end-to-end aqui, só rodou de Cast Member, eu devia ter rodado só o do categoria end-to-end, né, acabassei, mas ele já vai rodar, tenho certeza.

**[02:59]** Opa, de categoria end-to-end passou com sucesso, então é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Criando as undo migrations das entidades de video](../m24-infrastructure-de-video/f330-m24-a11-criando-as-undo-migrations-das-entidades-de-video.md) · [Implementando o método create do gateway de video](../m24-infrastructure-de-video/f330-m24-a13-implementando-o-metodo-create-do-gateway-de-video.md) →
