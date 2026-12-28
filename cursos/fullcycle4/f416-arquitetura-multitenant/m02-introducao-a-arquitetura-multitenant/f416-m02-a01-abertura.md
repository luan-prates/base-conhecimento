---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Arquitetura Multitenant"
modulo: "Introdução à arquitetura multitenant"
aula: 1
titulo: "Abertura"
duracao: "01:50"
status: transcrita
conteudo_id: 16302
video_id: "0b672036-eb8f-459a-8ef4-196abb238383"
temas: []
---

# Abertura

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Arquitetura Multitenant](../f416-arquitetura-multitenant.md) › [Introdução à arquitetura multitenant](f416-m02-introducao-a-arquitetura-multitenant.md)

← [Código-fonte](../m01-codigo-fonte/f416-m01-a01-codigo-fonte.md) · [Introdução sobre multitenant](../m02-introducao-a-arquitetura-multitenant/f416-m02-a02-introducao-sobre-multitenant.md) →

## Transcrição

**[00:00]** Olá pessoal, aqui é o Dantas. Seja muito bem-vindo à nossa arquitetura de Multitenancy. Nessa primeira aula, a gente vai entender o que é de fato uma arquitetura multitenant e por que ela é tão importante, principalmente em sistemas assais, que atendem múltiplos clientes ao mesmo tempo. Antes de tudo, o que é um tenant? Um tenant, basicamente, é um cliente da sua aplicação. Um tenant basicamente é um cliente da sua aplicação, mas aquele cliente não significa uma pessoa física, e sim uma empresa, uma unidade de negócio ou até um time dentro de sua organização. Imagine o seguinte, você criou um sistema de gestão de escolas. Cada escola que usa o seu sistema é um tenant. Cada um deles tem os seus próprios dados, professores, alunos e nenhuma pode acessar o dado da outra. A arquitetura multi-tenant permite que você atenda vários desses clientes na mesma aplicação, de forma isolada e segura, sem precisar criar várias cópias do sistema. Isso reduz o custo de infraestrutura, facilita atualizações e te ajuda a escalar o negócio muito mais rápido.

**[01:10]** Mas claro, também traz desafios. Como separar os dados de cada tenant? Como garantir que um tenant não acesse os dados do outro? Como manter uma performance boa, mesmo com milhares de clientes? É aí que entra a escolha do modelo multi-tenancy certo para o seu cenário. E é isso que vamos explorar ao longo das próximas aulas. Então, se você está desenvolvendo ou mantendo um sistema que atende mais de um cliente, ou está criando um novo produto SaaS, esse curso vai te ajudar a tomar as decisões certas desde o início. E aí, vamos nessa? Até a próxima aula.

---

← [Código-fonte](../m01-codigo-fonte/f416-m01-a01-codigo-fonte.md) · [Introdução sobre multitenant](../m02-introducao-a-arquitetura-multitenant/f416-m02-a02-introducao-sobre-multitenant.md) →
