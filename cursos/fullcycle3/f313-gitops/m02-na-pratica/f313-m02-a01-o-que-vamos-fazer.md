---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "GitOps"
modulo: "Na prática"
aula: 1
titulo: "O que vamos fazer"
duracao: "01:47"
status: transcrita
conteudo_id: 9191
video_id: "b4d05dfc-9171-4ee7-92aa-89611986c5cc"
temas: []
---

# O que vamos fazer

[Full Cycle 3.0](../../00-full-cycle-3.md) › [GitOps](../f313-gitops.md) › [Na prática](f313-m02-na-pratica.md)

← [Como GitOps funciona](../m01-conceitos-basicos/f313-m01-a03-como-gitops-funciona.md) · [Criando webserver](../m02-na-pratica/f313-m02-a02-criando-webserver.md) →

## Transcrição

**[00:00]** Bom pessoal, agora aqui vamos na tela do meu computador e a gente vai fazer algo extremamente simples. A gente vai criar um web server como hello world e a nossa ideia vai ser a seguinte, todas as vezes que a gente fizer um processo de cd, a gente quer que o nosso kubernetes verifique que tem uma mudança do nosso repositório git e a gente aplique as modificações. E para a gente começar com toda essa história, a gente vai precisar de algumas coisas aqui. A primeira coisa que nós vamos precisar, nós vamos precisar do programa. A segunda coisa que nós vamos precisar é do fluxo, do workflow do nosso processo do GitHub Actions que a gente vai utilizar. Terceira coisa que nós vamos precisar utilizar, um cluster kubernetes. Eu vou rodar um cluster kubernetes na minha máquina e está tudo bem também. E a quarta coisa, vai ser um agente. Esse agente é o cara que vai ficar comparando o que está rodando o kubernetes com o que está no nosso repositório git. O camarada que a gente vai utilizar é um cara bem famoso nesse meio de GitOps, que é chamado de ArgoCD.

**[01:24]** Tem várias empresas utilizando esse cara, inclusive dentro de casa, aqui na Full Cycle, a gente utiliza ele e a gente está bem feliz com tudo que ele está trazendo aí pra gente. Maravilha? Então vamos começar agora, logo no nosso próximo vídeo, a colocar a mão na massa para a gente trabalhar.

---

← [Como GitOps funciona](../m01-conceitos-basicos/f313-m01-a03-como-gitops-funciona.md) · [Criando webserver](../m02-na-pratica/f313-m02-a02-criando-webserver.md) →
