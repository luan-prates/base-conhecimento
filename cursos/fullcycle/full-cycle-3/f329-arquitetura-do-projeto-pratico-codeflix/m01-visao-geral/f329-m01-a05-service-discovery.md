---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura do projeto prático - Codeflix"
modulo: "Visão geral"
aula: 5
titulo: "Service discovery"
duracao: "01:48"
status: transcrita
conteudo_id: 7609
video_id: "e2b89988-5cb8-43b9-8014-edc56352a445"
temas: []
---

# Service discovery

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura do projeto prático - Codeflix](../f329-arquitetura-do-projeto-pratico-codeflix.md) › [Visão geral](f329-m01-visao-geral.md)

← [Escalabilidade](../m01-visao-geral/f329-m01-a04-escalabilidade.md) · [Consistência eventual](../m01-visao-geral/f329-m01-a06-consistencia-eventual.md) →

## Transcrição

**[00:00]** Bom pessoal, o seguinte, uma das coisas que você deve ter percebido é que quando a gente acabou falando sobre escalabilidade, a gente falou em aumentar a quantidade de containers, a gente falou em aumentar a quantidade de pods que vão rodar ali no nosso Kubernetes. E eventualmente, eu não sei ainda se você está manjando ou não de Kubernetes, talvez você possa ter pensado, poxa vida, mas como que eu vou trabalhar com o Service Discovery? Ou seja, como que eu vou fazer para registrar todos os serviços que estão rodando e quando alguém acessar aquele serviço, eu saber apontar para qual pod, para qual container que está rodando naquele momento.

**[00:46]** Qual sistema de Service Discovery a gente vai utilizar? A gente vai utilizar o console ou qualquer coisa desse tipo? Então esse é o grande ponto. A gente não vai ter a necessidade de trabalhar com um sistema de Service Discovery, como o console. E o porquê que eu estou dizendo isso? Porque o nosso projeto, por padrão, ele vai ser deployado totalmente no Kubernetes. E o Kubernetes, ele já tem o seu próprio mecanismo para trabalhar com o Service Discovery. Então toda vez que você subir um monte de serviços, um monte de pods, um monte de coisa, o Kubernetes já vai tratar disso para você automaticamente. Então é menos uma dor de cabeça para você ter que lidar no dia a dia simplesmente porque o Kubernetes, ele já vai te ajudar.

**[01:36]** Maravilha? Então é isso aí que eu queria apenas adicionar esse detalhe falando sobre Service Discovery para você. Vamos lá para o nosso próximo ponto que é referente à consistência eventual.

---

← [Escalabilidade](../m01-visao-geral/f329-m01-a04-escalabilidade.md) · [Consistência eventual](../m01-visao-geral/f329-m01-a06-consistencia-eventual.md) →
