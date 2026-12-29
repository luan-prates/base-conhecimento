---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker Compose"
aula: 12
titulo: "Múltiplos composes"
duracao: "01:30"
status: transcrita
conteudo_id: 562
video_id: "952e7708-be9a-493e-9669-62542dafa5e0"
temas: []
---

# Múltiplos composes

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker Compose](dp05-m22-docker-compose.md)

← [Como Parametrizar o Compose com Variáveis de Ambiente](../m22-docker-compose/dp05-m22-a11-como-parametrizar-o-compose-com-variaveis-de.md) · [Extends](../m22-docker-compose/dp05-m22-a13-extends.md) →

## Conteúdo

Link da documentação sobre múltiplos composes
 https://docs.docker.com/compose/multiple-compose-files/

## Transcrição

**[00:00]** Muito bom, né? Esse recurso aqui de parametrização, utilizando variáveis de ambiente, ajuda muito na hora de você reaproveitar o código. Mas, vamos lá. Aqui eu tive um nível de reaproveitamento onde eu utilizei variáveis aqui, consigo alterar valores na hora de construir a imagem que está aqui no meu Compose, declarado no meu Compose, executar aqui os meus containers. Mas eu tenho como evoluir isso aqui. Tenho como ficar muito melhor. Tenho como ficar muito mais virado aqui a reaproveitação, ou reaproveitação, não. O reaproveitamento das nossas estruturas aqui com o Compose. Eu posso, no Docker Compose, estruturas aqui com o Compose. Eu posso, no Docker Compose, utilizar a combinação de múltiplos arquivos de Compose.

**[01:07]** Eu posso pegar aqui um arquivo Compose onde eu tenho o kubenews declarado ou o postg declarado e combinar com outros Composes, arquivos com pouso de montando uma solução muito mais completa complexa mas tendo muito mais simplicidade porque eu tô quebrando em vários arquivos de com pouso e aí fica muito mais fácil a estrutura eu tenho como fazer isso de formas diferentes eu posso utilizar abordagem aqui de com pose onde eu tenho a extensão, o merge e o include. E eu quero mostrar para você exatamente esses três aqui.

---

← [Como Parametrizar o Compose com Variáveis de Ambiente](../m22-docker-compose/dp05-m22-a11-como-parametrizar-o-compose-com-variaveis-de.md) · [Extends](../m22-docker-compose/dp05-m22-a13-extends.md) →
