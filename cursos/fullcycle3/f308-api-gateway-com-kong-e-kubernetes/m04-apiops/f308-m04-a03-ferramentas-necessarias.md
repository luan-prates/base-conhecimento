---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "API Gateway com Kong e Kubernetes"
modulo: "APIOps"
aula: 3
titulo: "Ferramentas necessárias"
duracao: "05:38"
status: transcrita
conteudo_id: 8683
video_id: "722c0bd9-00d9-468f-a3a8-30b7f5719a56"
temas: []
---

# Ferramentas necessárias

[Full Cycle 3.0](../../00-full-cycle-3.md) › [API Gateway com Kong e Kubernetes](../f308-api-gateway-com-kong-e-kubernetes.md) › [APIOps](f308-m04-apiops.md)

← [GitOps](../m04-apiops/f308-m04-a02-gitops.md) · [Validando openapi lint](../m04-apiops/f308-m04-a04-validando-openapi-lint.md) →

## Transcrição

**[00:00]** Bom, pessoal, a gente vai olhar um pouco, né, pra gente fazer os fluxos de API Ops, usar as práticas de API Ops, a gente vai precisar de algumas ferramentas, né, lembrando que o objetivo aí é fazer automatizado, então a automatização em geral envolve ferramentas e a gente vai precisar de algumas ferramentinhas aqui para trabalhar o nosso fluxo de API Ops. Então, essas ferramentas são o GitHub Actions, o Spectrum, o Postman e o Argo CD. A gente vai falar agora brevemente e depois a gente vai entrar em mais detalhes, né. Então, a primeira ferramenta que a gente vai utilizar é o GitHub Actions, né. E por que o GitHub Actions? Qual é o propósito do GitHub Actions aqui no nosso fluxo de API, né?

**[00:45]** A ideia é que o GitHub Actions, ele é capaz de prover pra gente, né, o mecanismo, por exemplo, né, de eu olhar lá, disparar um fluxo, né, de uma orquestração em determinadas situações. Como, por exemplo, no meu caso, eu quero que dispare o fluxo somente em pull requests na branching main. Então, uma vez que pull requests acontecem na branching main, eu sou capaz de executar determinadas ações, que no meu caso envolvem a validação do contrato e o teste do contrato, né, buscar, fazer o teste desse contrato. Então, o GitHub Actions pra gente é uma ferramenta que já está integrada ali no repositório Git, né, que a gente já tem, esse cara. Então, a gente só vai usar ele, né, todo repositório Git usando GitHub tem esse mecanismo. Então, a gente já vai poder usar ele pronto descrevendo o nosso fluxo de API, né. Então, nesse caso, o GitHub Actions a gente vai usar pra descrever, né, o que a gente gostaria de fazer com o API. A segunda ferramenta é uma ferramenta chamada Spectrum.

**[01:52]** Ela é uma ferramenta da Stoplight, né, que o objetivo dessa ferramenta é validar, né, alguns determinados arquivos, como, por exemplo, o arquivo do OpenMPI que descreve o nosso contrato. Então, ela é capaz de aplicar linters, né, ou seja, ela é capaz de olhar praquele OpenMPI, identificar algumas características e eu posso colocar severidades naquelas validações. Como, por exemplo, aqui no meu caso, né, eu coloquei que se o usuário não declarar o infocontact no OpenMPI vai ser um erro. Então, essa ferramenta, na verdade, ela permite com que eu faça a validação do meu arquivo OpenMPI, eu posso escrever customizadas, eu posso usar prontas, inclusive a gente vai usar o Spectrum porque ele já tem algumas coisas prontas relacionadas, validações prontas relacionadas ao OpenMPI.

**[02:46]** Então, eu não preciso fazer, eu não preciso escrever muitosíamos, isso é bem importante pra gente, né. Então, a gente vai usar ele pra validar o nosso contrato, garantir a conformidade do padrão do nosso contrato. Outra ferramenta que a gente vai usar é o Postman, especificamente a parte de testes do Postman, né, pra fazer a validação do nosso contrato, em que tange como o contrato está escrito versus o teste que a gente gostaria de aplicar. Na verdade, a gente vai escrever um teste, um pequeno teste de contrato aqui, né. Então, a gente está aqui, depois a gente vai entrar na profundidade, eu vou descrever um contrato, eu gostaria que ele verificasse que tem font, type, application, JSON.

**[03:31]** Então, eu subo um mock, né, e com esse mock eu consigo rodar os meus testes de contrato em cima daquele OpenMPI, né. Então, isso é bem importante porque eu consigo fazer com que meus clientes não sejam quebrados, né. Uma vez que eu escrevi os testes, eu gostaria que toda vez que tivesse alguma modificação no meu repositório, eu checasse o meu contrato porque meus clientes esperam o contrato daquela maneira, né. Então, pra isso a gente vai usar o Postman, a gente vai entrar em mais detalhes depois como aplicar aquela validação e como fazer os testes, né, nos próximos vídeos, né. Outra parte importante, né, que a gente vai ter que olhar aqui é como que a gente vai aplicar, uma vez que foi mergeado, tudo está em conforme, como que a gente vai aplicar a configuração no Cong, né, da nossa API, fluxo de API Ops.

**[04:28]** A gente vai usar o Argo CD pra isso, né, então o Argo é o video ops operator, ele vai olhar pro repositório e vai sincronizar o nosso Kubernetes de acordo com aquelas configurações, né. Então, é simples, ele vai olhar, né, no nosso caso a gente vai usar de maneira bastante simplificada, mas depende do caso de uso, ele vai olhar pra um repositório, vai olhar, no nosso caso a gente vai olhar pra master, né, desculpa, pra main, pra gente só importa main, vai olhar pra main, vai aplicar o estado da main no nosso cluster, por acaso na main tem o estado das nossas APIs, então é isso que a gente vai fazer. Beleza, então, na próxima aula a gente vai navegar um pouco, né, em cada ferramenta, entender um pouco do Spectrum, entender um pouco do Postman, entender um pouco do Argo, pra gente conseguir colocar a mão na massa e fazer as configurações da maneira mais adequada e da maneira que atende os nossos requisitos.

**[05:30]** Então, no próximo vídeo, pessoal, a gente vai ver um pouco sobre GitHub Actions e Spectrum. Até o agora, pessoal.

---

← [GitOps](../m04-apiops/f308-m04-a02-gitops.md) · [Validando openapi lint](../m04-apiops/f308-m04-a04-validando-openapi-lint.md) →
