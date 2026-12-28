---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Deploy nas Cloud Providers - Codeflix"
modulo: "Deploy no GKE"
aula: 1
titulo: "Introdução"
duracao: "02:40"
status: transcrita
conteudo_id: 15001
video_id: "14fab891-fdc4-456c-9fa2-4074392ab2e5"
temas: []
---

# Introdução

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Deploy nas Cloud Providers - Codeflix](../f314-deploy-nas-cloud-providers-codeflix.md) › [Deploy no GKE](f314-m08-deploy-no-gke.md)

← [Criação da VM](../m07-gcp/f314-m07-a03-criacao-da-vm.md) · [Overview sobre o GKE](../m08-deploy-no-gke/f314-m08-a02-overview-sobre-o-gke.md) →

## Transcrição

**[00:00]** Bom pessoal, agora nós iremos partir para a parte prática. E para essa parte nós iremos utilizar o GKE, que é o serviço de Kubernetes gerenciado do GCP, tá bom? É um serviço bem interessante, nós iremos falar um pouquinho sobre ele. Mas antes, nessa introdução aqui da nossa nova sessão, eu gostaria simplesmente de explicar a dinâmica, tá bom? Na primeira parte, onde nós falamos sobre AWS, tá lá no comecinho do nosso curso, no comecinho desse módulo, nós fizemos toda a parte prática, né? Montando ali todos os manifestos do Kubernetes, um por um, explicando sobre o Design Pattern Operator, tá? O Operator Pattern, muito conhecido quando nós trabalhamos com Kubernetes. Então, nós tivemos ali muitas aulas mesmo, aulas bem extensas falando sobre isso, tá? Nós tivemos, evidentemente, algumas aulas mais específicas da AWS, porém, a maioria daquelas aulas também se aplicam para qualquer Cloud Provider, porque a criação dos manifestos em si não faz muita diferença.

**[00:58]** O que vai fazer a diferença ali é na parte da criação do nosso Storage Class, da customização de um Storage Class. Nós teremos a diferença também quando nós falamos ingress, tá? São diferenças mínimas, onde geralmente nós alteramos simplesmente ali o class name do nosso ingress, mas tem essas diferenças pequenas. Quanto aos outros manifestos, é exatamente a mesma coisa. Por isso, nessa sessão, nós iremos simplesmente pegar os manifestos que nós já criamos na parte de AWS, iremos ajustar aqueles que precisam ser ajustados e iremos aplicá-los. Então, nós iremos fazer de uma forma bem objetiva, não perderemos tempo mais falando sobre esses manifestos. trabalhar com esses manifestos, como que nós criamos os manifestos, como que nós utilizamos o operator ali, por exemplo, do WrappedMQ ou o operator do QCLOCK, eu recomendo que você volte lá na parte da AWS e assista as aulas, especificamente essas aulas mesmo de criação de manifestos.

**[01:58]** Beleza? Com certeza você vai aprender bastante, vai ter alguma coisa ali que vai agregar. Entãogar então nosso foco aqui é simplesmente fazer os ajustes necessários e fazer o deploy depois nós iremos também ajustar o nosso projeto terraforme iremos também evidentemente ajustar o nosso workflow lá do GitHub Actions porém sempre focando nisso já que nós temos um template de outros Cloud Providers, nós iremos simplesmente pegar ali o do AWS ou então do Azure mesmo, e iremos alterar, iremos ajustar para agora funcionar para o GCP, mais especificamente para esse serviço aqui, GKE. Beleza? Então, vejo você na nossa próxima aula.

---

← [Criação da VM](../m07-gcp/f314-m07-a03-criacao-da-vm.md) · [Overview sobre o GKE](../m08-deploy-no-gke/f314-m08-a02-overview-sobre-o-gke.md) →
