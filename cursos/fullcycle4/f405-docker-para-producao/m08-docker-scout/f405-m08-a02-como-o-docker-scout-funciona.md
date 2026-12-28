---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Docker Scout"
aula: 2
titulo: "Como o Docker Scout funciona"
duracao: "02:49"
status: transcrita
conteudo_id: 16701
video_id: "9fa1e67d-cee9-4785-a19a-34b8029712e0"
temas: []
---

# Como o Docker Scout funciona

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Docker Scout](f405-m08-docker-scout.md)

← [Introdução ao Docker Scout](../m08-docker-scout/f405-m08-a01-introducao-ao-docker-scout.md) · [Instalação e formas de usar o Docker Scout](../m08-docker-scout/f405-m08-a03-instalacao-e-formas-de-usar-o-docker-scout.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos entender como o Docker Scout funciona. Uma vez com uma imagem que se quer analisar as vulnerabilidades, o Docker Scout vai entrar em ação. Ele pode entrar em ação de várias formas. Você pode rodar um comando no seu terminal, usar o Docker Desktop, ou até mesmo usá-lo como serviço na própria infraestrutura da Docker. Então, ele vai analisar essa imagem e vai produzir um relatório sobre isso. Ele vai listar as vulnerabilidades encontradas em tudo que ele conseguir escanear. E ele vai escanear cada layer dessa imagem, vai ver as dependências, Então, ele acaba gerando ali um S-Bone para conseguir identificar os componentes, dependências, frameworks e etc. E também analisa metadados. Uma vez encontrada essas vulnerabilidades, nós temos a lista com a identificação global dela e várias informações relevantes. Mas não somente isso.

**[01:12]** Temos scores, que não significa que uma vulnerabilidade foi encontrada que ai meu Deus eu tenho que corrigi-la agora. Pode ser que essa vulnerabilidade nunca seja explorada no seu software ou é tão difícil que nem vale a pena corrigir. Então, ele vai dar uma série de outras informações para que a gente entenda as probabilidades que essa vulnerabilidade possa ser explorada nos últimos 30 dias. Qual é o nível de criticidade dessa vulnerabilidade? Ela é muito alta, ela é muito baixa, dependendo do impacto que ela tem dentro da imagem. Nós vamos ter uma série de informações de suporte para que nós possamos tomar a melhor decisão de escolher as vulnerabilidades que vão ser corrigidas ou que temos que ficar de olho, porque muitas vezes O padrão é aceitar certos níveis de vulnerabilidade ou dar prioridade para corrigir as que são mais críticas ou que são mais exploráveis. Fique ligado nisso. Também temos recomendações.

**[02:29]** A ferramenta vai mostrar algumas recomendações de como você pode fazer algumas correções dessas vulnerabilidades que são encontradas. Então, funciona sempre assim. Você tem esse relatório e vai lidando com ele em todo o processo de construção do seu software.

---

← [Introdução ao Docker Scout](../m08-docker-scout/f405-m08-a01-introducao-ao-docker-scout.md) · [Instalação e formas de usar o Docker Scout](../m08-docker-scout/f405-m08-a03-instalacao-e-formas-de-usar-o-docker-scout.md) →
