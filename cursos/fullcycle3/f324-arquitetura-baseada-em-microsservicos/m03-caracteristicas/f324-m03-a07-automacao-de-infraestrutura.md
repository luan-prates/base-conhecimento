---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Características"
aula: 7
titulo: "Automação de infraestrutura"
duracao: "03:23"
status: transcrita
conteudo_id: 9027
video_id: "176296ca-e5dc-4849-857f-952be1ff2691"
temas: []
---

# Automação de infraestrutura

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Características](f324-m03-caracteristicas.md)

← [Dados descentralizados](../m03-caracteristicas/f324-m03-a06-dados-descentralizados.md) · [Desenhado para falhar](../m03-caracteristicas/f324-m03-a08-desenhado-para-falhar.md) →

## Transcrição

**[00:00]** Bom pessoal, o seguinte, a gente já falou bastante sobre isso aqui, mas de uma forma ou de outra, o seguinte, nós temos que ter um processo de automação de infraestrutura. Quando você tem um sistema monolítico, a gente só fica realmente preocupado com o nosso, vamos dizer assim, com uma esteira de CI, com um processo de teste, a gente está acostumado com aquilo. Às vezes você faz uma configuração dessa e está tudo ok, mas quando você está trabalhando com microserviços, direto você tem que criar novos microserviços, todos esses microserviços precisam passar por testes, todos os microserviços tem que ter procedimentos de segurança, todos os microserviços precisam ter o processo de deploy, tem que verificar o quanto de recurso computacional esses caras têm que ter.

**[00:54]** Então se você não tiver uma automação de infraestrutura para cuidar desses processos, a sua empresa não vai estar madura o suficiente para trabalhar com microserviços. Então você precisa pensar no final das contas como você vai trabalhar com microserviços, como você vai automatizar essa infraestrutura. Pode ser com Docker, pode ser com Kubernetes, pode ser com VM, pode subir a sua infraestrutura com Terraform, pode ser com Ansible, não interessa, pode estar em qualquer cloud provider. O grande ponto aqui é, você tem um processo consistente para que você consiga rodar esse camarada.

**[01:42]** Aqui ele dá um exemplo muito claro, ele fala sobre Continuous Delivery, entrega e Continuous Integration, compila, faz teste de aceitação, teste de integração, aceitação, teste de performance e depois vai para a parte de produção. Então ele está dando diversos exemplos aqui que a gente vai cair sempre numa esteira. O grande ponto é que dá um trabalho danado se você não tem um processo de automação para fazer esses deploys, para fazer esses testes e para conseguir trabalhar. Hoje em dia a gente tem diversas ferramentas que ajudam pra caramba. A gente tem GitHub Actions, a gente tem as ferramentas CodeBuild, a gente tem o CloudBuild, a gente tem o GitLab, que são obviamente também, a gente não pode esquecer do Jenkins, que vai nos ajudar nesse processo.

**[02:32]** Mas a gente não pode esquecer em qual infraestrutura a gente vai rodar. Eu vou trabalhar com Container, eu vou trabalhar com VM, eu vou trabalhar com Kubernetes, eu vou trabalhar só com Docker, como que eu vou provisionar, como que funciona o outscaling dessas máquinas, quanto de recurso computacional, como que eu consigo garantir para fazer health check se tudo isso aí está funcionando, está tudo certinho para eu conseguir botar esses caras no ar. Então não tem jeito galera, se você não tiver uma infraestrutura pronta para conseguir lidar com múltiplos deploys o dia inteiro, sem que isso seja um fardo dentro da sua empresa, pode parar, arruma a casa primeiro, para depois sair pensando em microserviços.

**[03:19]** Maravilha? Um grande abraço e é isso aí!

---

← [Dados descentralizados](../m03-caracteristicas/f324-m03-a06-dados-descentralizados.md) · [Desenhado para falhar](../m03-caracteristicas/f324-m03-a08-desenhado-para-falhar.md) →
