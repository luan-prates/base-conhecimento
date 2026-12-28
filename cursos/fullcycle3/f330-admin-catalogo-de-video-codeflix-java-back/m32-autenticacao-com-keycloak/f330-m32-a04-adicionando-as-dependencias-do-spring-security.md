---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Autenticação com KeyCloak"
aula: 4
titulo: "Adicionando as dependências do spring security"
duracao: "03:30"
status: transcrita
conteudo_id: 10407
video_id: "a2be8ab6-7df3-4546-9838-5d0ea364f5c8"
temas: []
---

# Adicionando as dependências do spring security

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Autenticação com KeyCloak](f330-m32-autenticacao-com-keycloak.md)

← [Configurando os recursos do keycloak](../m32-autenticacao-com-keycloak/f330-m32-a03-configurando-os-recursos-do-keycloak.md) · [Configurando o keycloak no microservico](../m32-autenticacao-com-keycloak/f330-m32-a05-configurando-o-keycloak-no-microservico.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai incluir as dependências que a gente precisa aqui no nosso módulo de Infrastructure, para que a gente possa começar a brincar com a autenticação e autorização com o Key Cloak. E vocês vão ver que é uma mão com o açúcar. Primeiro vamos lá buscar as dependências que a gente precisa. Então vamos abrir aqui uma nova aba. A gente vai precisar do Spring Security Starter. Então vamos aqui no Gradle. Não é Gradle, né? Perdão, é Maven. Spring Security Starter. Vamos copiar só essa parte aqui. Só essa partezinha aqui. E o resto a gente já sabe, né?

**[00:51]** No InfrastructureBuild.Gradle, lá em cima a gente tem... Cadê? Aqui ó, a parte dos Starters. Vou CTRL-D para duplicar e a gente vai substituir aqui. Perfeito. Agora vamos voltar lá. A gente vai precisar de outro cara que é Spring Boot Starter OAuth 2.0. E Resource Server. Vamos precisar desse cara, porque esse cara vai facilitar a gente trabalhar com JWT, né? Muito a gente vê por aí a galera fazendo na mão todas as verificações, a verificação de JWT, mas é totalmente desnecessário, porque aqui esse Resource Server ele valida pra gente seguir as melhores práticas e tudo mais.

**[01:46]** A forma manual de fazer, implementando Authentication Entry Point, Authentication Success, Failure, esse tipo de coisa, ele acaba que virou a forma mais antiga, né? Hoje em dia já não faz mais muito sentido. E por último a gente vai precisar do Security Test, que vai nos ajudar, né? A fazer ali a parte do teste, né? Então tem vários métodos úteis aqui que vai nos ajudar. Então deixa eu colocar aqui. E a gente vai girar a versão porque ele já é autogerenciado, a gente não precisa. Então vamos dar um refresh aqui. Vamos ver se vai importar tudo certinho. Vamos aqui abrir a parte do Build, deve estar baixando as dependências.

**[02:40]** Beleza! Running Gradle on WSL Ficou de bola, hein? Ficou de bola. Então foi bonitinho, né? Ele já incluiu aqui as dependências. Nessa aula é isso e aí na próxima aula a gente passa a vir a fazer a configuração de fato da segurança do nosso projeto, do nosso microservice e a integração com o Kikuki. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Configurando os recursos do keycloak](../m32-autenticacao-com-keycloak/f330-m32-a03-configurando-os-recursos-do-keycloak.md) · [Configurando o keycloak no microservico](../m32-autenticacao-com-keycloak/f330-m32-a05-configurando-o-keycloak-no-microservico.md) →
