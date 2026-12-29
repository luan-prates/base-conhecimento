---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Fazendo um ambiente mais seguro"
aula: 8
titulo: "Docker Scout - Políticas"
duracao: "05:47"
status: transcrita
conteudo_id: 599
video_id: "8cec975d-12e6-4742-bb9b-2a706ece3470"
temas: []
---

# Docker Scout - Políticas

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Fazendo um ambiente mais seguro](dp05-m27-fazendo-um-ambiente-mais-seguro.md)

← [Docker Scout - Pacotes e SBOM](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a07-docker-scout-pacotes-e-sbom.md) · [Trivy - Introdução](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a09-trivy-introducao.md) →

## Conteúdo

Link com as informações sobre as Policies do Docker Scout:
 https://docs.docker.com/scout/policy/#default-policies

## Transcrição

**[00:00]** Um recurso muito legal que eu também tenho aqui no Docker Scout, que me ajuda muito na gestão dessa cadeia de entrega de software, na gestão da entrega das minhas aplicações, são as policies ou políticas. Porque não adianta só eu ter ali as vulnerabilidades corrigidas. Eu tenho certas conformidades que eu preciso obedecer para poder entregar um software lá no meu ambiente final. E aqui ele me ajuda com isso, utilizando essas políticas, utilizando essas policies. Então ele cria aqui algumas policies que eu posso utilizar como regra para fazer a entrega da minha aplicação ou não.

**[00:46]** A primeira pólice que eu tenho aqui é a Fixable Critical and High Vulnerability. Nossa, que endoes fantástico. Mas enfim, no caso aqui são vulnerabilidades críticas ou altas que possuem correção. Isso significa o quê? Se a minha imagem, ela não estiver em conformidade com essa política, significa que ela tem vulnerabilidades críticas e altas, ou altas, né? Ou uma ou outra, e que podem ser corrigidas no caso aqui é se a minha imagem ela tiver ali uma vulnerabilidade que já existe correção ele vai alertar olha essa imagem não tá em conformidade que existe correção para essa vulnerabilidade que a imagem tem e ela não foi aplicada e aí ele entra aqui como não conforme com essa política, com essa pólice.

**[01:45]** Aqui, no caso, eu tenho uma pólice de criticidade, né? Eu tenho aqui vulnerabilidade crítica na minha imagem. Ele vai falar, olha, você tem vulnerabilidade crítica, essa pólice você não está em conformidade. Eu tenho conformidade aqui também, ou melhor, eu tenho uma pólice que eu posso não estar em conformidade em relação a licenças. Ou seja, eu tenho licenças ali que podem comprometer a minha aplicação. Não na parte de execução da aplicação, mas alguma questão jurídica. Então, isso aqui é muito importante. Porque se você tem uma política de rodar aplicações que não tenham problemas com licença cara você é pode levar em consideração essa policy e se compromete essa imagem que você vai subir ela corromper essa política você não vai executar ela Aí vai verificar ali qual é o pacote, o que você está utilizando.

**[02:46]** Certo? Aqui eu tenho vulnerabilidades de nível alto. Aí segue aqui a mesma coisa do crítico. Mas aí, no caso aqui, é alto. Eu tenho a questão aqui do supply chain, que no caso aqui é se ela tem ali conformidade com a cadeia de entrega, se esse commit seu está atrelado, ou melhor, se essa imagem está vinculada a um commit num repositório, enfim, tem algumas regras ali que você pode seguir. E eu tenho também aqui o outdated base image né se a minha imagem ela tá integrada ali com o sonar cube e tem ali problema em relação a verificação de código no sonar cube essa política que ela vai vai entrar como não conforme mas para utilizar essa política aqui, essa policy, eu tenho que ter ali um Sonar Cube instalado e integrado aqui com o meu Docker Scout.

**[03:49]** Então, esse cara aqui provavelmente vai estar desabilitado para você. E aí, eu tenho como entrar aqui nas policies, certo? No caso aqui... Não, desculpa. Esse aqui eu falei besteira, esse outdated, quer dizer que a minha imagem, a minha imagem base, ela não está atualizada, ela não está atualizada, mas no caso aqui, ela está atualizada. E aqui, em policies, eu tenho aqui, ó, um quiet gate pass, que aí sim tem que estar, ó, integrado com o sonar cube. No caso aqui, eu não estou. Certo? Então, aqui eu tenho a política de copy, de copyleft license, que são as licenças.

**[04:36]** Eu tenho de vulnerabilidade crítica. Eu tenho de vulnerabilidades críticas ou altas que tem correção. E aí é legal, novamente, aqui não significa que essa vulnerabilidades críticas ou altas que têm correção e aí é legal novamente é aqui é não significa que essa vulnerabilidade crítica tem correção aqui no caso ela tem aqui a mesma coisa na alta que pode ou não ter correção aqui o out-dated base image é como eu confundi aí o o Outdated Base Image é em relação à atualização da minha imagem base. O Supply Chain é a cadeia de entrega, verificaria as regras de entrega da imagem, se está vinculado a um commit e tudo mais. E aqui é o Quality Gate, que é vinculado ao Sonar Cube. E aí você pode desabilitar as políticas, caso seja necessário, ou você pode editar elas aqui você pode desabilitar ou você pode também criar uma cópia e editar aqui criando custom policies certo é bem interessante ajuda bastante para você criar aí uma entrega muito mais confiável que é obedecendo essas políticas então cara eu recomendo que você siga

---

← [Docker Scout - Pacotes e SBOM](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a07-docker-scout-pacotes-e-sbom.md) · [Trivy - Introdução](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a09-trivy-introducao.md) →
