---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure de video"
aula: 16
titulo: "Implementando o método findbyid do gateway de video"
duracao: "01:38"
status: transcrita
conteudo_id: 9776
video_id: "9a1c2fa5-2064-4603-9ea3-16878bcb5d1d"
temas: []
---

# Implementando o método findbyid do gateway de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure de video](f330-m24-infrastructure-de-video.md)

← [Implementando o método update do gateway de video](../m24-infrastructure-de-video/f330-m24-a15-implementando-o-metodo-update-do-gateway-de-video.md) · [Implementando o metodo findall do gateway de video](../m24-infrastructure-de-video/f330-m24-a17-implementando-o-metodo-findall-do-gateway-de-video.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula, e na aula de hoje a gente vai fazer o método findById aqui do nosso querido gateway, né, então bora lá, vamos abrir aqui o navegador, abrir o gateway aqui e a gente tem aqui esse cara, né, então dis.videorepository.findById e aí a gente se encontrar, ele vai cair no map, que é usando toAggregate, excelente, simples assim é importante esse cara também ter o arroba transactional aqui, né, apesar de que, se eu não me engano a grande maioria das relações aqui tá como eager, né, isso, eager, mas é importante ele tá com transactional aqui caso alguma seja como lazy, e sempre quando está mapeado como um lazy, né, como um relacionamento tá como lazy do outro, ele precisa de mais uma query pra buscar esse cara e ele precisa tá dentro do escopo transacional senão ele não vai conseguir ir do banco e vai dar um problema muito comum, que é lazy initialization aqui do hibernation, né, então é importante ter esse cara aqui, e é importante a gente marcar como region ele também, né, porque é um cara que não faz nenhuma alteração, né, ele só consulta informações do banco e informar isso pro Spring, que vai informar pro Hibernate, é interessante, tem um post bem interessante do Vlad falando sobre isso, espero que vocês tenham gostado, vejo vocês na próxima aula

---

← [Implementando o método update do gateway de video](../m24-infrastructure-de-video/f330-m24-a15-implementando-o-metodo-update-do-gateway-de-video.md) · [Implementando o metodo findall do gateway de video](../m24-infrastructure-de-video/f330-m24-a17-implementando-o-metodo-findall-do-gateway-de-video.md) →
