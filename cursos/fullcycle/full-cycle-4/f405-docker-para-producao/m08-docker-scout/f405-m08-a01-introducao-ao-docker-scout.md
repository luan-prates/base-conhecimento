---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Docker Scout"
aula: 1
titulo: "Introdução ao Docker Scout"
duracao: "03:05"
status: transcrita
conteudo_id: 16700
video_id: "a2bb6ed0-584b-4f89-b330-63b35d9cd450"
temas: []
---

# Introdução ao Docker Scout

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Docker Scout](f405-m08-docker-scout.md)

← [Praticando com Cosign](../m07-sbom-attestation-e-assinatura-de-imagens/f405-m07-a07-praticando-com-cosign.md) · [Como o Docker Scout funciona](../m08-docker-scout/f405-m08-a02-como-o-docker-scout-funciona.md) →

## Transcrição

**[00:00]** Nesta aula, que iniciamos um novo capítulo, o assunto será dedicado à ferramenta mantida pela própria Docker, chamada de Docker Scout. Inclusive, nós já usamos essa ferramenta no capítulo anterior, quando nós fomos lidar com as attestations e também com sbonds. Ele foi capaz até de gerar um sbond de uma imagem que não tinha. Essa palavra scout remete a um olheiro ou um vigia, e vai ser exatamente isso que essa ferramenta vai fazer com as imagens que são produzidas. Ela vai ser capaz de identificar as vulnerabilidades dessa imagem, uma vez que ela consegue lidar com o S-Bone. Então, exatamente isso é muito importante.

**[00:46]** Ela está conectada com um banco de dados de vulnerabilidades que está conectado com outros bancos de dados que são os principais que expõem as vulnerabilidades de frameworks e bibliotecas pelo mundo afora. Nós vamos entender isso com mais detalhes nas próximas aulas. Mas então nós podemos escanear a nossa imagem e ter o relatório completo das vulnerabilidades, dos componentes, das dependências, dos frameworks e outros detalhes até dentro de uma imagem. Então a ideia do Docker Scout é ser essa ferramenta que melhora a nossa experiência do supply chain, dessa cadeia de suprimentos que é usada para a produção do software.

**[01:33]** ela pode ser usada em toda a cadeia de desenvolvimento, porque nós podemos, em desenvolvimento mesmo, escanear a imagem e já ir vendo o que está acontecendo com ela, quais as vulnerabilidades e já fazer as soluções. Mas também no CI podemos determinar regras para que se a imagem tiver certo nível de vulnerabilidade, porque muitas vezes Você pode conviver com certas vulnerabilidades, não significa que elas vão afetar o software, mas com essas configurações você impede que a imagem vá para a produção se ela tiver um determinado risco. E até mesmo já em produção, podemos ser alertados assim que uma nova vulnerabilidade é gerada, porque a qualquer momento, de um pacote, uma dependência qualquer, pode ser publicada uma nova vulnerabilidade no mundo, então nós podemos ser notificados em tempo real que isso já aconteceu, então bora para poder fazer a solução ou avaliar o que está acontecendo. Portanto, a ideia desse capítulo é conhecer essa ferramenta conhecer os seus fundamentos, praticar bastante, entender o que é uma vulnerabilidade, como ela é registrada, como corrigir esses problemas para que nós tenhamos uma imagem mais segura. Então, esse capítulo acaba sendo uma extensão do capítulo de segurança.

---

← [Praticando com Cosign](../m07-sbom-attestation-e-assinatura-de-imagens/f405-m07-a07-praticando-com-cosign.md) · [Como o Docker Scout funciona](../m08-docker-scout/f405-m08-a02-como-o-docker-scout-funciona.md) →
